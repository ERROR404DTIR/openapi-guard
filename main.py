#!/usr/bin/env python3
"""Find potentially breaking changes between two OpenAPI JSON documents."""
import argparse,json,sys
from pathlib import Path
METHODS={"get","put","post","delete","options","head","patch","trace"}

def operations(spec):
 out={}
 for path,item in spec.get("paths",{}).items():
  if not isinstance(item,dict): continue
  for method,op in item.items():
   if method.lower() in METHODS and isinstance(op,dict): out[(path,method.lower())]=op
 return out

def breaking_changes(old,new):
 before,after=operations(old),operations(new); issues=[]
 for key,op in before.items():
  path,method=key; label=f"{method.upper()} {path}"
  if key not in after: issues.append(f"removed operation: {label}"); continue
  newop=after[key]
  oldparams={(p.get("name"),p.get("in")):p for p in op.get("parameters",[]) if isinstance(p,dict)}
  newparams={(p.get("name"),p.get("in")):p for p in newop.get("parameters",[]) if isinstance(p,dict)}
  for ident,param in newparams.items():
   if param.get("required") and (ident not in oldparams or not oldparams[ident].get("required")):
    issues.append(f"new required parameter: {label} {ident[0]} ({ident[1]})")
  oldbody=op.get("requestBody",{}); newbody=newop.get("requestBody",{})
  if newbody.get("required") and not oldbody.get("required"): issues.append(f"request body became required: {label}")
  oldresponses=op.get("responses",{}); newresponses=newop.get("responses",{})
  for code in oldresponses:
   if code not in newresponses: issues.append(f"removed response {code}: {label}")
 return sorted(issues)

def self_test():
 old={"paths":{"/items":{"get":{"parameters":[{"name":"q","in":"query"}],"responses":{"200":{},"404":{}}}}}}
 new={"paths":{"/items":{"get":{"parameters":[{"name":"q","in":"query","required":True}],"responses":{"200":{}}}}}}
 result=breaking_changes(old,new)
 assert any("new required parameter" in x for x in result) and any("removed response 404" in x for x in result)
 assert any("removed operation" in x for x in breaking_changes({"paths":{"/x":{"post":{}}}},{"paths":{}}))
 print("OpenAPI Guard self-test: OK")

def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--self-test",action="store_true"); p.add_argument("--json",action="store_true"); p.add_argument("old",nargs="?"); p.add_argument("new",nargs="?"); x=p.parse_args()
 if x.self_test: self_test(); return 0
 if not x.old or not x.new: p.print_help(); return 2
 try:
  old=json.loads(Path(x.old).read_text(encoding="utf-8")); new=json.loads(Path(x.new).read_text(encoding="utf-8")); issues=breaking_changes(old,new)
  if x.json: print(json.dumps({"breaking":bool(issues),"changes":issues},indent=2))
  else:
   print("Potentially breaking changes:" if issues else "No breaking changes detected.")
   for issue in issues: print("- "+issue)
  return 1 if issues else 0
 except (OSError,json.JSONDecodeError,TypeError,AttributeError) as exc: print(f"error: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
