#!/usr/bin/env python3
"""Count ticket causes, flag red line >10%, estimate monthly repeat cost.
Usage: python3 run_loop.py [csv] [--minutes 8] [--hourly 15]
CSV needs a cause column. Assumed sample only in sample/.
"""
import argparse, csv, collections, pathlib, sys
p=argparse.ArgumentParser(); p.add_argument("csv",nargs="?",default=str(pathlib.Path(__file__).parent/"sample/tickets_sample.csv"))
p.add_argument("--minutes",type=float,default=8); p.add_argument("--hourly",type=float,default=15)
a=p.parse_args()
rows=list(csv.DictReader(open(a.csv,encoding="utf-8-sig")))
if not rows or "cause" not in rows[0]: sys.exit("CSV needs a cause column")
counts=collections.Counter((r["cause"] or "unknown").strip() for r in rows)
total=len(rows)
print(f"Tickets: {total}")
for cause,n in counts.most_common():
    pct=n/total*100; monthly=n*(a.minutes/60)*a.hourly*4.33
    flag=" RED LINE >10%: escalate to product owner" if pct>10 else ""
    print(f"{cause}: {n} ({pct:.1f}%) est. monthly repeat cost {monthly:,.0f}{flag}")
top,tn=counts.most_common(1)[0]
print(f"Top cause: {top} ({tn}). One cause, one owner, one date. Measure again in 14 days.")
print("Silence alert: if a cause drops suddenly, check repeat purchase/churn before celebrating.")
