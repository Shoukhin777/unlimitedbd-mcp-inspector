# Created and owned by Shoukhin.
"""Canonical bounded tool metadata inspection."""
import json,hashlib
def fingerprint(schema):
    if schema is None:return None
    if not isinstance(schema,dict):raise ValueError("schema must be an object")
    raw=json.dumps(schema,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("ascii")
    if len(raw)>262144:raise ValueError("schema exceeds limit")
    return hashlib.sha256(raw).hexdigest()
def summarize(items):
    if not isinstance(items,list) or len(items)>1000:raise ValueError("tool limit")
    seen=set();out=[]
    for t in items:
        if not isinstance(t,dict):raise ValueError("invalid tool record")
        name=t.get("name")
        if not isinstance(name,str) or not name.strip() or len(name)>256 or name in seen:raise ValueError("invalid or duplicate name")
        seen.add(name);a=t.get("annotations") or {}
        if not isinstance(a,dict):raise ValueError("invalid annotations")
        read=a.get("readOnlyHint");destruct=a.get("destructiveHint")
        if any(x is not None and type(x) is not bool for x in (read,destruct)):raise ValueError("invalid hints")
        if not isinstance(t.get("inputSchema"),dict):raise ValueError("input schema required")
        out.append({"name":name,"input_sha256":fingerprint(t["inputSchema"]),"output_sha256":fingerprint(t.get("outputSchema")),"declared_read_only":read,"declared_destructive":destruct})
    return {"tool_count":len(out),"tools":sorted(out,key=lambda t:t["name"])}
