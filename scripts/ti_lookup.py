#!/usr/bin/env python3
import json, argparse, os

def resolve(path):
    """Return an absolute path relative to this script."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), path))

def main():
    parser = argparse.ArgumentParser(description='Local TI enrichment for IPs')
    parser.add_argument('--ips', default='../reports/brute_force_report.json',
                        help='Input brute-force report (default: ../reports/brute_force_report.json)')
    parser.add_argument('--db', default='../samples/ti_db.json',
                        help='Local TI database (default: ../samples/ti_db.json)')
    parser.add_argument('--out', default='../reports/ti_lookup_results.json',
                        help='Output enriched results JSON')
    args = parser.parse_args()

    # Resolve all paths
    ips_path = resolve(args.ips)
    db_path = resolve(args.db)
    out_path = resolve(args.out)

    # Validate input files
    if not os.path.exists(ips_path):
        print(f'[ERROR] Input IPs file missing: {ips_path}')
        return
    if not os.path.exists(db_path):
        print(f'[ERROR] TI database missing: {db_path}')
        return

    # Read inputs
    raw = json.load(open(ips_path))
    if isinstance(raw, dict):
        ips = list(raw.keys())
    elif isinstance(raw, list):
        ips = raw
    else:
        print('[ERROR] Unsupported format in input IPs file.')
        return

    ti_db = json.load(open(db_path))

    # Enrich IPs
    results = {}
    for ip in ips:
        results[ip] = ti_db.get(ip, {
            'reputation': 'unknown',
            'tags': [],
            'source': 'local-db'
        })

    # Save output
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w') as f:
        json.dump(results, f, indent=2)

    print(f'[OK] TI lookup completed -> {out_path}')

if __name__ == '__main__':
    main()
