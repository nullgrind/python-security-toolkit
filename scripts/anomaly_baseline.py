#!/usr/bin/env python3
import json, argparse, os
from collections import Counter

def extract_hour(ts):
    try:
        if 'T' in ts:
            return int(ts.split('T')[1].split(':')[0])
        else:
            return int(ts.split()[-1].split(':')[0])
    except Exception:
        return None

parser = argparse.ArgumentParser(description='Build login-hour baseline and flag anomalies')
parser.add_argument('--parsed', default='../reports/parsed_logs.json')
parser.add_argument('--out', default='../reports/anomaly_report.json')
args = parser.parse_args()

pfile = os.path.abspath(os.path.join(os.path.dirname(__file__), args.parsed))
if not os.path.exists(pfile):
    print(f'[ERROR] Parsed logs missing: {pfile}'); exit(1)

events = json.load(open(pfile))
hours = [h for h in (extract_hour(e.get('timestamp','')) for e in events) if h is not None]
baseline = Counter(hours)
total = sum(baseline.values()) or 1
threshold = max(1, int(total * 0.15))

result = {'baseline': dict(baseline), 'anomaly_hours': {str(k):v for k,v in baseline.items() if v>=threshold}, 'total_events': total}
os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(os.path.abspath(os.path.join(os.path.dirname(__file__), args.out)), 'w') as fo:
    json.dump(result, fo, indent=2)

print(f'[OK] Anomaly report -> {args.out}')
