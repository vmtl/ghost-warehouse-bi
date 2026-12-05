"""Validate the generated release before publication using independently recorded KPI targets."""
import csv
import json
import sys
from decimal import Decimal
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    root=Path(sys.argv[1])
    expected=read(Path(__file__).resolve().parents[1]/'validation/expected_kpis.csv')
    counts={'DimDate':61,'DimScenario':4,'FactDailyOperations':106,'FactInventorySnapshot':106,'FactFinancialPerformance':106}
    t={n:read(root/f'{n}.csv') for n in counts}
    manifest=json.loads((root/'manifest.json').read_text())
    require(manifest['row_counts']==counts and manifest['checks_passed']==1973 and manifest['mismatches']==0,'manifest')
    for n,c in counts.items(): require(len(t[n])==c,n)
    dates={r['Date'] for r in t['DimDate']}
    scenarios={r['ScenarioKey'] for r in t['DimScenario']}
    require(len(dates)==61 and len(scenarios)==4,'duplicate dimension key')
    keysets=[]
    for n in list(counts)[2:]:
        keys={(r['Date'],r['ScenarioKey']) for r in t[n]}
        require(len(keys)==106 and all(d in dates and s in scenarios for d,s in keys),f'{n}: keys')
        keysets.append(keys)
    require(keysets[0]==keysets[1]==keysets[2],'fact coverage')
    require({r['ScenarioKey'] for r in expected}==scenarios and len(expected)==4,'expected scenarios')
    checked=0
    for e in expected:
        k=e['ScenarioKey']
        o,i,f=([r for r in t[n] if r['ScenarioKey']==k] for n in list(counts)[2:])
        def total(rows,col): return sum(Decimal(r[col]) for r in rows)
        def last(rows,col): return Decimal(max(rows,key=lambda r:r['Date'])[col])
        actual={'OperatingDays':len(o),'NewOrders':total(o,'NewOrders'),'ShippedOrders':total(o,'ShippedOrders'),'ReceivedUnits':total(o,'ReceivedUnits'),'ClosingBacklog':last(o,'ClosingBacklog'),'ClosingInventoryUnits':last(i,'ClosingInventoryUnits')}
        for col in ('ShipmentRevenueUSD','ModeledOperatingIncomeUSD','PurchaseCommitmentsUSD'): actual[col]=total(f,col)
        for col,val in actual.items():
            require(Decimal(e[col])==val,f'{k} {col}: {val} != {e[col]}')
            checked+=1
        receiving=k.startswith('receiving:')
        require(all(bool(r['OccupancyPct'])==receiving for r in i),f'{k}: occupancy coverage')
        require(all(bool(r['ClosingInventoryValueUSD'])!=receiving for r in f),f'{k}: value coverage')
    print(f'PASS: five tables, {sum(counts.values())} rows, {checked} scenario KPI checks, keys and coverage')

if __name__=='__main__': main()
