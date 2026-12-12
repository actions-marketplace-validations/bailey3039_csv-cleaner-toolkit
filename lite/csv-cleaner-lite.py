#!/usr/bin/env python3
"""CSV Cleaner Toolkit - local, no dependencies (Python 3.10+).
Trims whitespace, drops empty rows, dedupes (case-insensitive on request),
normalizes emails to lowercase, and writes a validation report."""
import argparse, csv, json, sys
def clean(rows, dedupe=True, lower_email=True):
    report={"rows_in":len(rows),"empty_dropped":0,"dupes_dropped":0,"cells_trimmed":0,"emails_lowered":0}
    out=[]; seen=set()
    for r in rows:
        nr={}
        for k,v in r.items():
            if v is None: v=""
            t=v.strip()
            if t!=v: report["cells_trimmed"]+=1
            if lower_email and k and "email" in k.lower() and t!=t.lower():
                t=t.lower(); report["emails_lowered"]+=1
            nr[k]=t
        if not any(nr.values()):
            report["empty_dropped"]+=1; continue
        key=tuple((k,(v.lower() if isinstance(v,str) else v)) for k,v in nr.items())
        if dedupe and key in seen:
            report["dupes_dropped"]+=1; continue
        seen.add(key); out.append(nr)
    report["rows_out"]=len(out)
    return out,report
def main():
    ap=argparse.ArgumentParser(description="Clean a messy CSV locally")
    ap.add_argument("input"); ap.add_argument("-o","--output",default="cleaned.csv")
    ap.add_argument("--report",default="clean_report.json")
    ap.add_argument("--keep-dupes",action="store_true")
    a=ap.parse_args()
    with open(a.input,newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); fields=reader.fieldnames or []
        rows=list(reader)
    out,report=clean(rows,dedupe=not a.keep_dupes)
    with open(a.output,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(out)
    json.dump(report,open(a.report,"w"),indent=2)
    print(json.dumps(report,indent=2))
    print(f"wrote {a.output} and {a.report}")
    return 0
if __name__=="__main__": sys.exit(main())
