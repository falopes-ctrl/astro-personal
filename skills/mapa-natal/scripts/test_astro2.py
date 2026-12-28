import unittest, json, subprocess, sys, xml.etree.ElementTree as ET
from datetime import datetime,timezone
from pathlib import Path
from astro import utc,jd,dt,position,natal,delta,swe,house
import advanced as a

J=2451545.0
P,C=natal(J,0,0)
class TestAstro(unittest.TestCase):
    def test_daylight(self):
        self.assertEqual(utc('2000-01-01T12:00','America/Sao_Paulo').hour,14)
    def test_ambiguous(self):
        for s in ('2024-11-03T01:30','2024-03-10T02:30'):
            with self.assertRaises(ValueError):utc(s,'America/New_York')
    def test_jd(self):
        self.assertEqual(jd(datetime(2000,1,1,12,tzinfo=timezone.utc)),J)
        self.assertLess(abs(jd(dt(J+.1234))-(J+.1234)),1e-8)
    def test_natal(self):
        self.assertEqual(len(C),12)
        self.assertEqual(len(P),12)
        self.assertTrue(279< P['Sun']['longitude'] <282)
        self.assertTrue(all(1<=v['house']<=12 for v in P.values()))
    def test_extras(self):
        e=a.extras(J,P,C);self.assertAlmostEqual(abs(delta(e['South Node']['longitude'],e['True Node']['longitude'])),180)
        self.assertIsNotNone(e['Part of Fortune'])
    def test_structure(self):
        d=a.natal_structure(P,C);self.assertEqual(len(d['house_rulers']),12)
    def test_root(self):
        self.assertAlmostEqual(a.root(lambda x:x*x-2,0,2),2**.5)
        self.assertEqual(list(a.crossings(lambda x:delta(x,0),179,181,.25,True)),[])
    def test_solar(self):
        r=a.solar_return(J,2024,'UTC');self.assertLess(r['residual_deg'],1e-5);self.assertNotIn('cusps',r)
        r=a.solar_return(J,2024,'UTC',0,0);self.assertEqual(len(r['cusps']),12)
    def test_returns(self):
        self.assertEqual(len(a.returns(J,P['Sun']['longitude'],swe.SUN,J+350,J+380,'UTC')),1)
    def test_progress(self):
        r=a.progressions(J,J+365.2422*20);self.assertEqual(r['progressed_utc'],dt(J+20).isoformat())
    def test_synastry(self):
        r=a.relationship(P,P,C,C);self.assertEqual(r['A_in_B_houses']['Sun'],P['Sun']['house'])
        self.assertEqual(a.midpoint(350,10),0);self.assertIsNone(a.midpoint(0,180))
    def test_stations(self):
        r=a.stations(J,J+365,'UTC');self.assertGreater(len(r),5);self.assertTrue(all(abs(x['speed'])<1e-5 for x in r))
    def test_lunations(self):
        r=a.lunations(J,J+30,'UTC');self.assertIn(len(r),(4,5))
    def test_eclipses(self):
        start=jd(utc('2024-01-01','UTC'));r=a.eclipses(start,start+366,'UTC')
        self.assertEqual(len(r),4);self.assertEqual(r[1]['utc'][:10],'2024-04-08')
    def test_calendar(self):
        r=a.exact_calendar(J,J+30,P,'UTC',True);self.assertGreater(len(r),20)
        self.assertTrue(all(x['residual_deg']<1e-5 for x in r))
        self.assertEqual(len(r),len({(x['utc'],x['transit'],x['natal'],x['aspect']) for x in r}))
    def test_lines(self):
        r=a.angular_lines(J)
        for v in r.values():
            self.assertAlmostEqual(abs(delta(v['MC'],v['IC'])),180)
            self.assertTrue(all(-180<=lon<=180 for _,lon in v['ASC']))
    def test_election(self):
        self.assertEqual(len(a.election(J,J+1,0,0,P,'UTC')),5)
    def test_svg(self):
        self.assertTrue(ET.fromstring(a.chart_svg(P,C)).tag.endswith('svg'))
    def test_cli(self):
        raw=subprocess.check_output([sys.executable,str(Path(__file__).with_name('astro2.py')),'natal','--birth','2000-01-01T12:00','--tz','UTC'])
        self.assertIsNone(json.loads(raw)['cusps'])
if __name__=='__main__':unittest.main(verbosity=2)
