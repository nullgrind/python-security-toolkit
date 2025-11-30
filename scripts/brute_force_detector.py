#!/usr/bin/env python3
import json, argparse, os
from collections import defaultdict
from datetime import datetime

parser = argparse.ArgumentParser(description='Sliding-window brute-force detector')
parser.add_argument('--parsed', default='../reports/parsed_logs.json')
parser.add_argument('--out', default='../reports/brute_force_report.json')
parser.add_argument('--threshold', type=int, default=5)
parser.add_argument('--window', type=int, default=60, help='window minutes')
args = parser.parse_args()

pfile = os.path.abspath(os.path.join(os.path.dirname(__file__), args.parsed))
if not os.path.exists(pfile):
    print(f'[ERROR] Parsed file not found: {pfile}'); exit(1)
events = json.load(open(pfile))

failures = defaultdict(list)
for e in events:
    if e.get('action') and 'Failed' in e['action'] and e.get('ip'):
        try:
            failures[e['ip']].append(datetime.fromisoformat(e['timestamp']))
        except Exception:
            continue

reports = {}
for ip, times in failures.items():
    times = sorted(times)
    start = 0
    for i in range(len(times)):
        while (times[i] - times[start]).total_seconds() > args.window*60:
            start += 1
        count = i - start + 1
        if count >= args.threshold:
            reports[ip] = {'count': count, 'start': times[start].isoformat(), 'end': times[i].isoformat()}
            break

os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(os.path.abspath(os.path.join(os.path.dirname(__file__), args.out)), 'w') as fo:
    json.dump(reports, fo, indent=2)

print(f'[OK] Brute-force report -> {args.out} (found {len(reports)} suspects)')
