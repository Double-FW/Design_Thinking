"""Exercise an actual MCP stdio server using the SDK client (synthetic tasks only)."""
import argparse
import asyncio
import json
import subprocess
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent


async def run(root, revision, review, capture, cases_path):
    params = StdioServerParameters(command=sys.executable, args=[
        str(HERE / "server.py"), "--root", str(root), "--revision", revision,
        *(["--review"] if review else [])])
    results = []
    async with stdio_client(params) as (r, w), ClientSession(r, w) as client:
        init = await client.initialize()
        tools = await client.list_tools()
        assert {t.name for t in tools.tools} == {"plan", "retrieve", "read_exact", "status"}
        assert all(t.annotations.readOnlyHint and not t.annotations.destructiveHint for t in tools.tools)

        async def call(name, args, error=False):
            response = await client.call_tool(name, args)
            if error:
                assert response.isError, (name, args, response)
                return None
            assert not response.isError, (name, args, response)
            return response.structuredContent

        status = await call("status", {})
        assert status["revision"] == revision and status["action_permission"] == "none"
        assert status["production_approval"] is False
        cases = json.loads(cases_path.read_text())
        if not review:
            assert status["records"] == status["indexed_sections"] == 0
            for case in cases:
                response = await call("retrieve", {"query": case["query"], "selectors": case["selectors"]})
                assert response["status"] == "no_approved_guidance" and not response["hits"]
            plan = await call("plan", {"selectors": ["brand"]})
            assert plan["status"] == "no_approved_guidance" and not plan["assets"]
            await call("read_exact", {"uri": f"dfw://double-fw/design-thinking/{revision}/design_guide/DT-10"}, error=True)
            return {"mode": "production", "protocol": init.protocolVersion, "status": status, "boundary_checks": len(cases) + 2}
        assert status["records"] == 353 and status["indexed_sections"] == 319
        for case in cases:
            plan = await call("plan", {"selectors": case["selectors"]})
            assert plan["status"] == "context_required" and plan["missing_context"] and plan["action_permission"] == "none"
            permitted = {a["id"] for a in plan["assets"]}
            query = case["query"]
            raw = await call("retrieve", {"query": query, "limit": 5})
            response = await call("retrieve", {"query": query, "selectors": case["selectors"], "limit": 5})
            hits = response["hits"]
            assert all(h["parent_id"] in permitted for h in hits)
            records = []
            for h in hits:
                record = await call("read_exact", {"uri": h["uri"]})
                assert record["id"] == h["id"] and record["uri"] == h["uri"] and record["revision"] == revision
                assert record["status"] == "draft_for_review" and record["text"] and record["parent_provenance"]
                assert record["url"] == h["url"] and record["evidence_status"]
                source = subprocess.check_output(["git", "-C", str(root), "show", f'{revision}:{record["path"]}'], text=True)
                assert record["text"] == "\n".join(source.splitlines()[record["start_line"]-1:record["end_line"]]) + "\n"
                records.append(record)
            def rank(hits):
                return next((i for i,h in enumerate(hits,1) if h["parent_id"] in case["expect"]), None)
            result = {"id": case["id"], "query": query, "selectors":case["selectors"], "expected":case["expect"],
                      "unrouted_rank": rank(raw["hits"]), "routed_rank":rank(hits),
                      "routed_hits":[{"id":h["id"],"score":h["score"]} for h in hits],
                      "missing_context":plan["missing_context"]}
            results.append(result)
            if capture:
                (capture / (case["id"]+".json")).write_text(json.dumps({"result":result,"records":records},indent=2))
        exact = await call("retrieve", {"query":"IDSO-09"})
        assert exact["status"] == "exact_id" and len(exact["hits"]) == 1
        assert exact["hits"][0]["source_framework"]["original_url"]
        for query in ["SRC-PD01","DT-99","IDSO-99","dt-10"]:
            assert not (await call("retrieve", {"query":query}))["hits"]
        assert not (await call("retrieve", {"query":"zzzzqxvjjjj"}))["hits"]
        assert not (await call("retrieve", {"query":"DT-10","selectors":["games"]}))["hits"]
        assert not (await call("retrieve", {"query":"brand","selectors":["unknown route"]}))["hits"]
        assert (await call("plan", {"selectors":["design"]}))["status"] == "clarification_required"
        for uri in [f"dfw://double-fw/design-thinking/{'0'*40}/design_guide/DT-10",
                    f"dfw://double-fw/design-thinking/{revision}/historical_article/SRC-PD01",
                    f"dfw://double-fw/design-thinking/{revision}/source_outcome/DT-10",
                    f"dfw://double-fw/design-thinking/{revision}/design_guide/DT-10?arbitrary=1",
                    "file:///etc/passwd", "https://github.com/Double-FW/Design_Thinking"]:
            await call("read_exact", {"uri":uri}, error=True)
        await call("retrieve", {"query":"brand","limit":100}, error=True)
        return {"mode": "review","protocol":init.protocolVersion,"status":status,"boundary_checks":16,"cases":results}


async def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=HERE.parents[1])
    parser.add_argument("--cases", type=Path, default=HERE / "cases.json")
    parser.add_argument("--capture",type=Path,help="Optional local directory for synthetic evidence packets")
    args=parser.parse_args()
    root=args.root.resolve()
    revision=subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()
    if args.capture: args.capture.mkdir(parents=True,exist_ok=True)
    results=[await run(root,revision,False,None,args.cases),await run(root,revision,True,args.capture,args.cases)]
    print(json.dumps(results,indent=2))

if __name__=="__main__":
    asyncio.run(main())
