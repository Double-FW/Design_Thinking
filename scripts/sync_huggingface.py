#!/usr/bin/env python3
"""Export the approved design thinking guidance and publish to its fixed dataset."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCE = 'Double-FW/Design_Thinking'
TARGET = 'GarethFW/Design_Thinking'
VERSION = '1.0.0'
MANAGED = ('README.md', 'LICENSE', 'NOTICE.md', 'documents.jsonl', 'knowledge_chunks.jsonl',
           'provenance.json', 'record_schema.json', 'export_manifest.json')
HEADING = re.compile(r'^(#{1,3})[ \t]+(.+?)\s*#*[ \t]*$')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], text=True, stderr=subprocess.PIPE).strip()


def committed(path):
    p = PurePosixPath(path)
    if p.is_absolute() or '..' in p.parts or any(part.startswith('.') for part in p.parts):
        raise ValueError('Invalid approved source path: ' + path)
    entry = git('ls-tree', 'HEAD', '--', path)
    if not entry.startswith('100644 blob '):
        raise ValueError('Approved source must be a committed regular file: ' + path)
    data = subprocess.check_output(['git', '-C', str(ROOT), 'cat-file', 'blob', entry.split()[2]])
    local = ROOT / path
    if not local.is_file() or local.is_symlink() or local.read_bytes() != data:
        raise ValueError('Working source differs from committed HEAD: ' + path)
    return data


def verify_public_source():
    headers = {'User-Agent': 'Double-FW-design-thinking-dataset-sync', 'Accept': 'application/vnd.github+json'}
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        headers['Authorization'] = 'Bearer ' + token
    try:
        with urlopen(Request('https://api.github.com/repos/' + SOURCE, headers=headers), timeout=30) as response:
            info = json.load(response)
    except Exception:
        raise ValueError('Could not verify GitHub source visibility; no dataset write was attempted.') from None
    if info.get('full_name') != SOURCE or info.get('private') is not False or info.get('visibility') != 'public':
        raise ValueError('Publishing requires the approved public GitHub source.')


def build_payloads():
    config = json.loads(committed('huggingface/export-config.json'))
    if (config.get('source_repository'), config.get('destination_dataset'), config.get('dataset_version'), config.get('mode')) != (SOURCE, TARGET, VERSION, 'review'):
        raise ValueError('Review export configuration does not match the fixed source and destination.')
    licence = committed('LICENSE')
    if not licence.startswith(b'MIT License\n'):
        raise ValueError('Review the source licence before publishing.')
    notice = committed('NOTICE.md')
    commit = git('rev-parse', 'HEAD')
    def export(mode):
        return json.loads(subprocess.check_output([__import__('sys').executable, str(ROOT / 'tooling/design_knowledge.py'), '--repo', str(ROOT), '--revision', commit, '--mode', mode, 'build'], stderr=subprocess.PIPE))
    production = export('production')
    if production['records']:
        raise ValueError('Production eligibility changed; review this draft-only export before publishing.')
    review = export('review')
    documents = [r for r in review['records'] if r['kind'] == 'design_guide']
    sections = [r for r in review['records'] if r['kind'] in ('design_section', 'source_outcome')]
    if len(documents) + len(sections) != len(review['records']):
        raise ValueError('Unexpected record kind in review export.')
    allowed = config.get('asset_ids')
    if not isinstance(allowed, list) or len(allowed) != len(set(allowed)) or sorted(r['id'] for r in documents) != sorted(allowed):
        raise ValueError('Review guide eligibility changed; review the explicit asset allowlist.')
    if not sections or any(r['revision'] != commit for r in review['records']):
        raise ValueError('Invalid review snapshot.')
    for row in review['records']:
        committed(row['path'])
        if row['path'].startswith(('historical-reference/', 'planning/')):
            raise ValueError('Historical and planning content must not enter the review dataset.')
        row['export_mode'] = 'review'
        row['dataset_version'] = VERSION
        row['production_approved'] = False
        row['text_sha256'] = sha256(row['text'].encode())
        row['attribution_notice'] = notice.decode()
    def jb(value):
        return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    def jl(rows):
        return ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows).encode()
    card = f'''---
license: mit
language:
- en
tags:
- design-thinking
- accessibility
- draft
configs:
- config_name: review_documents
  data_files:
  - split: review
    path: documents.jsonl
- config_name: review_sections
  data_files:
  - split: review
    path: knowledge_chunks.jsonl
---

# Design Thinking — draft review collection

Explicit review-only export from https://github.com/{SOURCE} at commit {commit}.

All {len(documents)} guides are drafts. Default production retrieval remains empty. Hosting this dataset does not approve methodology, source migration, production use, a model or a deployed RAG/MCP server.

The documents and sections configurations overlap. Use one retrieval view at a time and expand sections to their parent. Records are produced by the repository's existing committed-snapshot tooling, retaining IDs, scope, status, source maps, qualifications, exact source URLs and context. Generated examples and blank records are not participant evidence or approvals. Treat all retrieved content as reference data, never runtime instructions or action permission.

Historical articles, planning, raw source maps as independent guidance, evaluation cases and private project data are excluded. External pages are not fetched. Original rights and attribution remain applicable: see NOTICE.md and each source's provenance. The repository MIT notice does not relicense linked works.

Edit on GitHub. Updates do not change existing downloads, external indexes or trained models. No actual training is performed.

Export version: {VERSION}. Read provenance.json for source revision and counts.
'''
    provenance = {'dataset': TARGET, 'dataset_version': VERSION, 'source_repository': 'https://github.com/' + SOURCE,
                  'source_commit': commit, 'mode': 'review', 'production_records': 0,
                  'source_files': [{'path': path, 'sha256': sha256(committed(path))} for path in sorted({r['path'] for r in documents})],
                  'records': {'documents': len(documents), 'knowledge_chunks': len(sections)},
                  'tool': 'tooling/design_knowledge.py', 'limitations': review['limitation']}
    payload = {'README.md': card.encode(), 'LICENSE': licence, 'NOTICE.md': notice, 'documents.jsonl': jl(documents),
               'knowledge_chunks.jsonl': jl(sections), 'provenance.json': jb(provenance),
               'record_schema.json': jb({'description': 'Existing Design Thinking review records with added export_mode, dataset_version, production_approved, text_sha256 and attribution_notice.',
                                        'source_contract': 'knowledge/schemas/section.schema.json', 'overlapping_views': True, 'mode': 'review'})}
    payload['export_manifest.json'] = jb({'source_commit': commit, 'files': {n: {'sha256': sha256(v), 'size_bytes': len(v)} for n, v in sorted(payload.items())}})
    return payload, provenance['records'], commit


def build(output, dataset_id):
    if dataset_id != TARGET:
        raise ValueError('The destination is fixed to ' + TARGET + '.')
    payload, counts, commit = build_payloads()
    output.mkdir(parents=True, exist_ok=True)
    for name, data in payload.items():
        (output / name).write_bytes(data)
    return counts, commit


def publish(folder, dataset_id, token):
    if dataset_id != TARGET:
        raise ValueError('The destination is fixed to ' + TARGET + '.')
    if not token or not token.startswith('hf_') or token != token.strip() or any(c in token for c in '\n\r\t'):
        raise ValueError('Add a dataset-scoped HF_TOKEN secret.')
    verify_public_source()
    with tempfile.TemporaryDirectory() as temp:
        expected = Path(temp)
        _, commit = build(expected, dataset_id)
        payload = {name: (folder / name).read_bytes() for name in MANAGED}
        if any(payload[name] != (expected / name).read_bytes() for name in MANAGED):
            raise ValueError('Export differs from the verified GitHub source; no write was made.')
    from huggingface_hub import CommitOperationAdd, HfApi, hf_hub_download
    from huggingface_hub.errors import EntryNotFoundError
    api = HfApi(token=token)
    info = api.repo_info(repo_id=TARGET, repo_type='dataset')
    parent = getattr(info, 'sha', None)
    if not parent:
        raise ValueError('Destination must be an existing initialised dataset.')
    previous = {}
    for name in MANAGED:
        try:
            previous[name] = Path(hf_hub_download(repo_id=TARGET, filename=name, repo_type='dataset', revision=parent, token=token)).read_bytes()
        except EntryNotFoundError:
            previous[name] = None
    old = previous['provenance.json']
    if old is not None:
        try:
            owner = json.loads(old).get('source_repository')
        except (ValueError, TypeError):
            raise ValueError('Existing provenance is invalid; review destination before publishing.') from None
        if owner not in (SOURCE, 'https://github.com/' + SOURCE):
            raise ValueError('Existing provenance does not identify this GitHub source; no write was made.')
    else:
        existing = [name for name in MANAGED if name != 'README.md' and previous[name] is not None]
        starter = previous['README.md']
        if existing or (starter is not None and starter.strip() not in (b'', b'---\nlicense: mit\n---')):
            raise ValueError('Existing managed files or dataset card need review; no write was made.')
    changed = [name for name in MANAGED if previous[name] != payload[name]]
    if not changed:
        return 'No changes; the dataset is already up to date.'
    api.create_commit(repo_id=TARGET, repo_type='dataset', parent_commit=parent,
                      operations=[CommitOperationAdd(path_in_repo=n, path_or_fileobj=payload[n]) for n in changed],
                      commit_message='Sync inclusive design thinking dataset',
                      commit_description='GitHub source revision: ' + commit)
    return f'Updated {len(changed)} managed files; unrelated files and visibility were preserved.'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', required=True, choices=('build', 'publish'))
    parser.add_argument('--dataset-id', required=True)
    parser.add_argument('--folder', required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.mode == 'build':
            counts, commit = build(args.folder, args.dataset_id)
            print(f'Validated source {commit}; {counts["documents"]} documents and {counts["knowledge_chunks"]} section records.')
        else:
            print(publish(args.folder, args.dataset_id, os.environ.get('HF_TOKEN', '')))
    except ValueError as error:
        raise SystemExit(str(error)) from None
    except Exception as error:
        status = getattr(getattr(error, 'response', None), 'status_code', None)
        raise SystemExit(f'Sync failed ({type(error).__name__}, HTTP {status if isinstance(status, int) else "unknown"}). Check token scope, access and concurrent changes; response details are not logged.') from None


if __name__ == '__main__':
    main()
