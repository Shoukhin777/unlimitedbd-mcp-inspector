# Created and owned by Shoukhin.
"""Operator-invoked stdio discovery client, not an MCP execution tool."""
import argparse,asyncio,json,sys
from pathlib import Path
from mcp import Client,StdioServerParameters
import anyio
from core import summarize
async def inspect_server(script,args,timeout):
    path=Path(script).resolve(strict=True)
    if not path.is_file() or path.suffix!=".py" or len(args)>32 or any(len(a)>2048 for a in args):raise ValueError("invalid server script or arguments")
    if type(timeout) is not int or not 1<=timeout<=60:raise ValueError("invalid timeout")
    params=StdioServerParameters(command=sys.executable,args=["-B",str(path),*args],cwd=str(path.parent))
    records=[];seen=set();cursor=None
    with anyio.fail_after(timeout):
        async with Client(params,read_timeout_seconds=timeout) as c:
            for _ in range(50):
                r=await c.list_tools(cursor=cursor)
                records.extend(t.model_dump(by_alias=True,exclude_none=True,mode="json") for t in r.tools)
                if len(records)>1000:raise ValueError("tool limit")
                cursor=r.next_cursor
                if cursor is None:return summarize(records)
                if cursor in seen:raise ValueError("repeated cursor")
                seen.add(cursor)
            raise ValueError("page limit")
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--timeout",type=int,default=15);p.add_argument("script");p.add_argument("server_args",nargs=argparse.REMAINDER);a=p.parse_args()
    try:r=asyncio.run(inspect_server(a.script,a.server_args,a.timeout));print(json.dumps(r,indent=2))
    except Exception: p.error("server inspection failed; check trusted script, SDK and timeout")
if __name__=="__main__":main()
