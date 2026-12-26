import unittest,tempfile,sqlite3
from filter import *
from collector import clock,trends,record
class Tests(unittest.TestCase):
    def setUp(self):
        self.d=read(ROOT/'examples/demo.json')
        self.t=timeof(self.d['as_of'])
        self.p=self.d['products'][0]; self.cap=self.d['capabilities']
    def check(self,**fields):return gates({**self.p,**fields},self.t,self.cap)[0]
    def test_A(self):
        self.assertIn('COMMISSION_A',self.check(price=500000,standard_pct=4,ads_pct=40))
        self.assertIn('COMMISSION_A',self.check(price=99999,standard_pct=5))
        self.assertFalse(self.check(price=100000,standard_pct=5))
    def test_bait(self):self.assertIn('VERIFY_BAIT',self.check(min_price=5000))
    def test_c(self):
        self.assertEqual(len(run(self.d,self.t)[1]),4)
        self.assertIn('INACTIVE',self.check(gmv='INACTIVE'))
        self.assertIn('VERIFY_GMV',self.check(tiktok_ad=False))
        self.cap.update(mode='PARTIAL')
        self.assertIn('VERIFY_GMV',self.check())
    def test_direct(self):
        self.p['gmv']='CONFIRMED';self.p['evidence']['gmv']=self.p['evidence']['live']
        self.assertEqual(len(run(self.d,self.t)[1]),1)
    def test_hold(self):
        self.assertIn('CHECK_policy_ok',self.check(policy_ok=None))
        self.assertIn('REFRESH_LIVE',gates(self.p,self.t+timedelta(hours=4),self.cap)[0])
    def test_repeat(self):
        h=self.p['history'];h.update(orders=0,views=3500,clicks=120,posted=[(self.t-timedelta(hours=x)).isoformat() for x in (30,66)])
        self.assertIn('WAIT_72H',self.check())
        h['posted']=h['posted'][1:]
        self.assertEqual(repeat(self.p,self.t+timedelta(hours=8)),'START_COOLDOWN_7D')
        h['zero_review_at']=(self.t+timedelta(hours=8)).isoformat()
        self.assertEqual(repeat(self.p,self.t+timedelta(days=4)),'COOLDOWN_7D')
        self.assertFalse(repeat(self.p,self.t+timedelta(days=8)))
    def test_epm(self):
        self.p['ads_pct']=None
        s=score(self.p,self.t,15000)
        self.assertEqual(s['scenarios']['used'],[1440,7128,20700])
        self.assertEqual(s['coverage'],100)
        self.p['history'].update(cohort_orders=10,cohort_views=5000,settled_vnd=125000,fully_settled=True)
        self.p['evidence']['cohort']=self.p['evidence']['live']
        s=score(self.p,self.t,15000)
        self.assertEqual(s['epm'],25000)
        self.assertEqual(s['epm_kind'],'SETTLED')
    def test_missing(self):
        self.p['complete_creators']=False
        self.assertEqual(score(self.p,self.t,15000)['coverage'],85)
    def test_dupe(self):
        self.d['products'].append(self.p)
        self.assertRaises(ValueError,run,self.d,self.t)
    def test_deadline(self):
        self.assertEqual(sum(CFG['budget']),300)
        self.assertTrue(clock(self.d['as_of'],self.t+timedelta(minutes=255))['reserve'])
        self.assertEqual(clock(self.d['as_of'],self.t+timedelta(minutes=300))['stage'],'STOP')
    def test_db(self):
        row=dict(at=self.t.isoformat(),shop='a',id='b',sku='c',sold='133',ref='https://example.org')
        with sqlite3.connect(':memory:') as db:
            data=record(db,[row,row,dict(row,at=(self.t+timedelta(days=7)).isoformat(),sold='300')])
            self.assertEqual(data[-1]['units_delta_7'],167)
            self.assertRaises(ValueError,record,db,[dict(row,sold='1K+')])
    def test_file(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            f=Path(tmp)/'csv'
            f.write_text('\n'.join(f'2026-01-{i:02d},{i}' for i in range(1,15)))
            self.assertEqual(trends(f,1)['trend7'],11)
            out=Path(tmp)/'out'
            self.assertEqual(export(self.d,out,self.t),4)
            self.assertEqual(len(read(out/'ma2-draft.json')['jobs']),4)
            self.assertRaises(FileExistsError,export,self.d,out,self.t)
    def test_too_few_samples(self):
        self.cap['samples']=['a']*5
        self.assertIn('VERIFY_GMV',self.check())
    def test_expired_capabilities(self):
        self.cap['tested_at']=(self.t-timedelta(hours=25)).isoformat()
        self.assertIn('VERIFY_GMV',self.check())
    def test_single_source(self):
        for e in self.p['evidence'].values():e['ref']='https://example.org/one'
        self.assertIn('VERIFY_GMV',self.check())
    def test_missing_asset(self):
        self.assertIn('WAIT_ASSET',self.check(asset_ref=''))
    def test_sample_isolation(self):
        self.d['demo']=False
        self.assertRaises(ValueError,run,self.d,self.t)
    def test_pending_post(self):
        self.p['history']['pending_upload']=True
        self.assertIn('WAIT_POST',self.check())
    def test_coverage(self):
        self.p['evidence'].pop('sales')
        self.p['evidence'].pop('creators')
        self.p['evidence'].pop('comments')
        self.assertEqual(score(self.p,self.t,10000)['level'],'WATCH')
    def test_family(self):
        for p in self.d['products']:p['family']='one'
        self.assertEqual(len(run(self.d,self.t)[1]),1)
if __name__=='__main__':unittest.main(verbosity=2)
