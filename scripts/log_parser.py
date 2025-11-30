#!/usr/bin/env python3
import re, json, argparse, os
from datetime import datetime

parser = argparse.ArgumentParser(description='Parse auth.log into JSON of failed/successful attempts')
parser.add_argument('--log', default='../samples/auth.log')
parser.add_argument('--out', default='../reports/parsed_logs.json')
args = parser.parse_args()

pattern = re.compile(r'(?P<ts>\w{3}\s+\d{1,2}\s+[\d:]+)\s+\S+\s+sshd\[\d+\]:\s+(?P<action>Failed password|Accepted password|Accepted publickey)\s+for\s+(?P<user>[^\s]+(?:\s[^\s]+)?)\s*(?:from\s+(?P<ip>\d{1,3}(?:\.\d{1,3}){3}))?', re.IGNORECASE)

events = []
with open(os.path.abspath(os.path.join(os.path.dirname(__file__), args.log)), 'r', errors='ignore') as f:
    for line in f:
        m = pattern.search(line)
        if m:
            d = m.groupdict()
            ts = d.get('ts')
            try:
                dt = datetime.strptime(ts, '%b %d %H:%M:%S').replace(year=datetime.now().year)
                ts_iso = dt.isoformat()
            except Exception:
                ts_iso = ts
            events.append({
                'timestamp': ts_iso,
                'action': d.get('action'),
                'user': d.get('user'),
                'ip': d.get('ip') or None,
                'raw': line.strip()
            })

os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(os.path.abspath(os.path.join(os.path.dirname(__file__), args.out)), 'w') as fo:
    json.dump(events, fo, indent=2)
print(f'[OK] Parsed {len(events)} events -> {args.out}')
