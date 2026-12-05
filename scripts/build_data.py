"""Build public Power BI extracts from immutable Ghost Warehouse archives; no database."""
import argparse
import csv
import hashlib
import json
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen

REV = 'b2b82f0645067fec9754c2e5226b96305949ad3e'
BASE = f'https://raw.githubusercontent.com/vmtl/ghost-warehouse/{REV}/'
SOURCES = {
    'snapshot': ('app/portfolio/experiment-snapshot.json', '20a38d65d0446c4d63a1e85f97cc7b3e7704e85e'),
    'receiving': ('app/receiving-intelligence/receiving-evidence.json', '84eaf7994ea546c50b455ee11872809f468ed2f6'),
    'predictive': ('app/predictive-research/predictive-evidence.json', '77131c12710fd78a15ad697b3bfb78d2b8b5efd2'),
    'financial': ('app/financial-intelligence/financial-evidence.json', '998ca0198bd9cf40a14a5714a09114e9125e42c8'),
    'inventory': ('app/inventory-intelligence/inventory-evidence.json', '6ee294bcc29df92a9b7857860c9c78e0c32e7311'),
}
EXPERIMENTS = {'receiving': ('control', 'optimized'), 'replenishment': ('static', 'predictive')}
ROOT = Path(__file__).resolve().parents[1]


def cents(value):
    amount = Decimal(str(value)) * 100
    if amount != amount.to_integral_value():
        raise ValueError(f'Non-cent monetary value: {value}')
    return int(amount)


def dollars(value):
    if value is None:
        return None
    amount = Decimal(str(value))
    if amount != amount.to_integral_value():
        raise ValueError(f'Non-integer cents: {value}')
    return f'{amount / 100:.2f}'


def git_blob_sha(raw):
    return hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()


def load_sources(raw_dir, offline=False):
    raw_dir.mkdir(parents=True, exist_ok=True)
    data, manifest = {}, []
    for name, (path, sha) in SOURCES.items():
        local = raw_dir / f'{name}.json'
        if offline:
            raw = local.read_bytes()
        else:
            with urlopen(BASE + path, timeout=60) as response:
                raw = response.read()
        if git_blob_sha(raw) != sha:
            raise ValueError(f'Source blob mismatch: {path}')
        data[name] = json.loads(raw, parse_float=Decimal)
        local.write_bytes(raw)
        manifest.append({'source': name, 'url': BASE + path, 'git_blob_sha': sha, 'sha256': hashlib.sha256(raw).hexdigest()})
    return data, manifest


def build(data):
    s, r, p, f, inv = (data[k] for k in ('snapshot','receiving','predictive','financial','inventory'))
    tables = {k: [] for k in ('DimDate','DimScenario','FactDailyOperations','FactInventorySnapshot','FactFinancialPerformance')}
    checks = 0
    def eq(a, b, label):
        nonlocal checks
        checks += 1
        if a != b and not (isinstance(a, (int, Decimal)) and isinstance(b, (int, Decimal)) and abs(a-b) < Decimal('0.0000001')):
            raise ValueError(f'{label}: {a!r} != {b!r}')
    def dates(rows):
        return [x['date'] for x in rows]
    for exp, arms in EXPERIMENTS.items():
        rec = exp == 'receiving'
        evidence = r if rec else p
        streams = [evidence['arms'][arm]['daily'] for arm in arms]
        eq(dates(streams[0]), dates(streams[1]), f'{exp} matched dates')
        fingerprint = 'demandFingerprint' if rec else 'fingerprint'
        for x, y in zip(*streams):
            eq(x[fingerprint], y[fingerprint], f'{exp} demand fingerprint')
        for idx, arm in enumerate(arms):
            key = f'{exp}:{arm}'
            base, detail, fin = s[exp][arm], streams[idx], f[exp]['ab'[idx]]
            expected = 26 if rec else 27
            if len(base) != expected:
                raise ValueError(f'{key}: expected {expected} rows, got {len(base)}')
            eq(dates(base), dates(detail), f'{key} detail dates')
            eq(dates(base), dates(fin), f'{key} financial dates')
            eq(len(set(dates(base))), len(base), f'{key} unique dates')
            if dates(base) != sorted(dates(base)):
                raise ValueError(f'{key}: unsorted dates')
            tables['DimScenario'].append({'ScenarioKey':key,'Experiment':exp,'Policy':arm,'IsBaseline':int(idx==0)})
            if rec and len(inv['arms'][arm]) != expected:
                raise ValueError(f'{key}: inventory coverage mismatch')
            for n, (x,y,z) in enumerate(zip(base,detail,fin)):
                day = x['date']; common = {'Date':day,'ScenarioKey':key}
                for field in ('orders','shipped','shippedUnits','received','deferred','backlog'):
                    eq(x[field],y[field],f'{key} {day} {field}')
                eq(cents(x['purchase']),cents(y['commitments']) if rec else y['commitments'],f'{key} {day} commitments')
                for field in ('orders','shipped'):
                    eq(x[field],z[field],f'{key} {day} finance {field}')
                for field in ('revenue','income'):
                    eq(cents(x[field]),z[field],f'{key} {day} {field}')
                eq(cents(x['purchase']),z['commitments'],f'{key} {day} finance commitments')
                if rec:
                    q=inv['arms'][arm][n]
                    eq(q['date'],day,f'{key} inventory date')
                    for a,b in [('closingInventory','inventory'),('occupied','occupied'),('empty','empty'),('occupancy','occupancy'),('volumeUtilization','utilization'),('overCapacity','overCapacity')]:
                        eq(q[a],y[b],f'{key} {day} {a}')
                else:
                    for field in ('revenue','income','inventoryValue','carrying','backlogValue'):
                        eq(y[field],z[field],f'{key} {day} {field}')
                tables['FactDailyOperations'].append({**common,'NewOrders':y['orders'],'ShippedOrders':y['shipped'],'ShippedUnits':y['shippedUnits'],'ReceivedUnits':y['received'],'DeferredReceivingUnits':y['deferred'],'PurchaseOrdersCreated':y['purchaseOrders'],'OrderedUnits':y['ordered'],'ClosingBacklog':y['backlog'],'ClosingBacklogUnits':y.get('backlogUnits')})
                tables['FactInventorySnapshot'].append({**common,'ClosingInventoryUnits':y['inventory'],'OccupiedLocations':y.get('occupied'),'EmptyLocations':y.get('empty'),'OccupancyPct':y.get('occupancy')/100 if rec else None,'VolumeUtilizationPct':y.get('utilization')/100 if rec else None,'OverCapacityLocations':y.get('overCapacity'),'ZeroStockActiveSKUs':y.get('zeroStock')})
                tables['FactFinancialPerformance'].append({**common,'ShipmentRevenueUSD':dollars(z['revenue']),'ModeledOperatingIncomeUSD':dollars(z['income']),'PurchaseCommitmentsUSD':dollars(z['commitments']),'ClosingInventoryValueUSD':dollars(z['inventoryValue']),'ModeledDailyCarryingCostUSD':dollars(z['carrying']),'ClosingBacklogValueUSD':dollars(z['backlogValue'])})
    days={date.fromisoformat(x['Date']) for x in tables['FactDailyOperations']}
    d=min(days)
    while d<=max(days):
        tables['DimDate'].append({'Date':d.isoformat(),'Year':d.year,'Month':d.month,'YearMonth':d.strftime('%Y-%m'),'WeekStart':(d-timedelta(days=d.weekday())).isoformat(),'IsObservedOperatingDay':int(d in days)})
        d+=timedelta(days=1)
    return tables, checks


def publish(tables, checks, manifest, out):
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in tables.items():
        with (out/f'{name}.csv').open('w', newline='', encoding='utf-8') as fp:
            writer=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
    audit={'source_commit':REV,'checks_passed':checks,'mismatches':0,'row_counts':{k:len(v) for k,v in tables.items()},'sources':manifest}
    (out/'manifest.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(audit,indent=2))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline',action='store_true',help='Read previously downloaded, hash-verified raw files')
    args=parser.parse_args()
    data, manifest=load_sources(ROOT/'data/raw',args.offline)
    tables,checks=build(data)
    publish(tables,checks,manifest,ROOT/'data/processed')

if __name__=='__main__': main()
