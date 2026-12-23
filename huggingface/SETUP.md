# Sync Design Thinking to Hugging Face

One-way export from [GitHub](https://github.com/Double-FW/Design_Thinking) to [the Hugging Face dataset](https://huggingface.co/datasets/GarethFW/Design_Thinking). This setup is owner-requested separately from the earlier draft-development phase. It permits a draft review export only; it does not approve production knowledge, source migration or deployment. Existing draft and evidence qualifications remain.

## 1. Create the token

Open [Hugging Face tokens](https://huggingface.co/settings/tokens). Create a fine-grained token named `design-thinking-github-sync`. Select `GarethFW/Design_Thinking` and allow read and write access to that repository's contents. Create and copy the token. Never put it in chat, commits or files.

**Expected:** a dataset-scoped token ready to save in GitHub.

## 2. Add the secret and variable

At [GitHub Actions secrets](https://github.com/Double-FW/Design_Thinking/settings/secrets/actions), add `HF_TOKEN` with the token value.

At [GitHub Actions variables](https://github.com/Double-FW/Design_Thinking/settings/variables/actions), add `HF_DATASET_ID` with exactly `GarethFW/Design_Thinking`.

**Expected:** the secret name and variable are listed; the token stays hidden.

## 3. Add the files to main

The six files are supplied on the `manual-huggingface-sync-files` branch. Open each, select **Copy raw file**, return to main and select **Add file → Create new file**. Enter the exact path, paste the content and commit. Add the workflow last:

- `scripts/sync_huggingface.py`
- `tests/test_sync_huggingface.py`
- `huggingface/export-config.json`
- `huggingface/requirements.txt`
- `huggingface/SETUP.md`
- `.github/workflows/huggingface-sync.yml`

Alternatively, create one pull request from that branch, review and merge it yourself.

**Expected:** all six files are on main. No publication occurs merely by adding the files.

## 4. Run the sync

Open [the workflow](https://github.com/Double-FW/Design_Thinking/actions/workflows/huggingface-sync.yml), select **Run workflow → main → Run workflow**, then open the new run. It installs dependencies, validates and tests the existing knowledge tooling and publisher, builds from the committed snapshot, then publishes.

**Expected:** all steps are green. The source commit and document/section counts appear in the build log.

## 5. Verify Hugging Face

Open [Files and versions](https://huggingface.co/datasets/GarethFW/Design_Thinking/tree/main). Check `README.md`, `LICENSE`, `NOTICE.md`, `documents.jsonl`, `knowledge_chunks.jsonl`, `provenance.json`, `record_schema.json` and `export_manifest.json`. Compare `source_commit` in provenance with the build log.

**Expected:** 34 draft guide documents and their review sections, preserving existing IDs and metadata. Default production eligibility remains zero. Select `review_documents` or `review_sections`; both use the `review` split. The two views overlap. Viewer processing may take time and needs first-run verification.

## Weekly operation and safeguards

Runs are Mondays at **07:23 UTC**, 07:23 GMT or 08:23 BST; GitHub may delay them. Edit on GitHub. New guide IDs need explicit allowlist review. Historical articles, planning and evaluation records are excluded from the exported corpus. The existing tooling reads local committed dependencies to validate the review scope; external pages are not fetched.

The publisher fixes the target, checks public source visibility and the MIT notice, preserves attribution and unrelated destination files, refuses unrecognised managed content and guards concurrent writes. An unchanged source produces no new dataset commit. A source change that introduces production eligibility stops for review.

If publication returns 401/403, check the token's selected dataset and write permissions and update `HF_TOKEN`; do not paste it into a log or issue. If the card or provenance needs review, inspect destination history before replacing anything. No local check proves live token access or an actual upload. Downloads, external indexes and models do not update automatically.
