#!/usr/bin/env python3
import json, argparse, os

parser = argparse.ArgumentParser(description='Correlate parsed logs, brute-force, and TI results')
parser.add_argument('--parsed', default='../reports/parsed_logs.json')
parser.add_argument('--brute', default='../reports/brute_force_report.json')
parser.add_argument('--ti', default='../reports/ti_lookup_results.json')
parser.add_argument('--out', default='../reports/correlation_report.json')
args = parser.parse_args()

paths = {k: os.path.abspath(os.path.join(os.path.dirname(__file__), v)) for k,v in [('parsed',args.parsed),('brute',args.brute),('ti',args.ti)]}
for p in paths.values():
    if not os.path.exists(p):
        print(f'[ERROR] Missing file: {p}'); raise SystemExit(1)

parsed = json.load(open(paths['parsed']))
brute = json.load(open(paths['brute']))
ti = json.load(open(paths['ti']))

brute_ips = set(brute.keys()) if isinstance(brute, dict) else set(brute)

report = []
for e in parsed:
    ip = e.get('ip') or 'unknown'
    report.append({
        'timestamp': e.get('timestamp'),
        'user': e.get('user'),
        'ip': ip,
        'raw': e.get('raw'),
        'brute_flag': ip in brute_ips,
        'ti_reputation': ti.get(ip, {}).get('reputation', 'unknown'),
        'ti_tags': ti.get(ip, {}).get('tags', [])
    })

out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.path.dirname(args.out)))
os.makedirs(out_dir, exist_ok=True)
with open(os.path.abspath(os.path.join(os.path.dirname(__file__), args.out)), 'w') as fo:
    json.dump(report, fo, indent=2)
print(f'[OK] Correlation report -> {args.out} (entries: {len(report)})')
