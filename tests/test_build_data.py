"""Synthetic test fixture only; never publish fixture data as source evidence."""
import copy
import sys
import unittest
from datetime import date,timedelta
from decimal import Decimal
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from build_data import build,cents,dollars,git_blob_sha


def fixture():
    s,r,p,f,i={}, {'arms':{}},{'arms':{}},{},{'arms':{}}
    for exp, arms, start, count in [('receiving',('control','optimized'),date(2025,12,1),26),('replenishment',('static','predictive'),date(2025,12,31),27)]:
        rec=exp=='receiving'; s[exp]={}; f[exp]={}
        for idx,arm in enumerate(arms):
            base=[]; detail=[]; finance=[]; inventory=[]
            for n in range(count):
                day=(start+timedelta(days=n)).isoformat()
                b=dict(date=day,orders=10,shipped=5,shippedUnits=8,received=12,deferred=2,backlog=5,purchase=Decimal('10.25'),revenue=Decimal('20.50'),income=Decimal('5.05'))
                a={k:v for k,v in b.items() if k not in ('purchase','revenue','income')}; a.update(purchaseOrders=2,ordered=13,commitments=Decimal('10.25') if rec else 1025,inventory=100)
                z=dict(date=day,orders=10,shipped=5,revenue=2050,income=505,commitments=1025,inventoryValue=None if rec else 20000,carrying=None if rec else 100,backlogValue=None if rec else 1500)
                if rec:
                    a.update(demandFingerprint=str(n),occupied=10,empty=20,occupancy=Decimal('33.33'),utilization=Decimal('20.5'),overCapacity=0)
                    inventory.append(dict(date=day,closingInventory=100,occupied=10,empty=20,occupancy=Decimal('33.33'),volumeUtilization=Decimal('20.5'),overCapacity=0))
                else:
                    a.update(fingerprint=str(n),revenue=2050,income=505,inventoryValue=20000,carrying=100,backlogValue=1500,backlogUnits=6,zeroStock=3)
                base.append(b); detail.append(a); finance.append(z)
            s[exp][arm]=base; (r if rec else p)['arms'][arm]={'daily':detail}; f[exp]['ab'[idx]]=finance
            if rec:i['arms'][arm]=inventory
    return dict(snapshot=s,receiving=r,predictive=p,financial=f,inventory=i)

class Tests(unittest.TestCase):
    def test_counts_and_units(self):
        t,n=build(fixture()); self.assertEqual(n,1973)
        for k in ('FactDailyOperations','FactInventorySnapshot','FactFinancialPerformance'):self.assertEqual(len(t[k]),106)
        self.assertEqual(len(t['DimScenario']),4)
        self.assertEqual(t['FactFinancialPerformance'][0]['PurchaseCommitmentsUSD'],'10.25')
        self.assertEqual(t['FactFinancialPerformance'][-1]['PurchaseCommitmentsUSD'],'10.25')
        self.assertIsNone(t['FactInventorySnapshot'][-1]['OccupiedLocations'])
        self.assertEqual(t['FactInventorySnapshot'][0]['OccupancyPct'],Decimal('.3333'))
    def test_mismatch(self):
        d=fixture();d['financial']['receiving']['a'][0]['revenue']=99
        with self.assertRaises(ValueError):build(d)
    def test_fingerprint(self):
        d=fixture();d['predictive']['arms']['predictive']['daily'][0]['fingerprint']='bad'
        with self.assertRaises(ValueError):build(d)
    def test_missing_date(self):
        d=fixture();d['inventory']['arms']['control'].pop()
        with self.assertRaises(ValueError):build(d)
    def test_currency_and_hash(self):
        self.assertEqual(cents(Decimal('1.23')),123);self.assertEqual(dollars(123),'1.23');self.assertIsNone(dollars(None))
        with self.assertRaises(ValueError):cents(Decimal('.001'))
        self.assertEqual(git_blob_sha(b''),'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391')

if __name__=='__main__':unittest.main()
