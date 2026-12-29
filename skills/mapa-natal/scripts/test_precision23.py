import os
import tempfile
import unittest
from pathlib import Path
import astro
import advanced
import precision23 as p
from unittest.mock import patch
J=2451545.0

class TestPrecision(unittest.TestCase):
    def tearDown(self):
        astro.configure("moshier")
    def test_missing_strict(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): astro.configure("swiss",d)
            self.assertEqual(astro.configure("auto",d),"Moshier")
    def test_wrong_hash(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"seas_18.se1";f.write_bytes(b"invalid")
            self.assertFalse(p.verified(f))
    def test_deny_silent_fallback(self):
        astro.configure("moshier")
        with patch.object(astro.swe,"calc_ut",return_value=([0]*6,astro.swe.FLG_SWIEPH)):
            with self.assertRaises(RuntimeError): astro.position(J,astro.swe.SUN)
    def test_no_minor_bodies_fallback(self):
        astro.configure("moshier")
        self.assertIsNone(advanced.extras(J,*astro.natal(J,0,0))["Chiron"])
    def test_sensitivity(self):
        astro.configure("moshier")
        r=p.sensitivity(J,0,0,5)
        self.assertEqual(r["sample_step_minutes"],1)
        self.assertGreater(r["points"]["ASC"]["max_offset_deg"],0)
        self.assertGreater(r["points"]["Moon"]["max_offset_deg"],0)
    def test_sensitivity_no_location(self):
        r=p.sensitivity(J,None,None,2)
        self.assertNotIn("ASC",r["points"])
        self.assertIsNone(r["points"]["Moon"]["house_stable"])
    def test_sensitivity_limits(self):
        with self.assertRaises(ValueError): p.sensitivity(J,0,0,0)
    def test_houses(self):
        r=p.compare_houses(J,12,20)
        self.assertEqual(set(r),{"Placidus","Whole Sign","Equal"})
        self.assertEqual(r["Whole Sign"]["cusps"][0]%30,0)
        self.assertAlmostEqual(r["Equal"]["cusps"][0],r["Equal"]["ASC"])
        self.assertEqual(len(r["Placidus"]["planet_houses"]),10)
    def test_validation_missing(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(p.validate(J,Path(d)/"de440s.bsp")["status"],"unavailable")
    def test_swiss_asteroids(self):
        directory=p.data_dir()
        if not all(p.status(directory)[n] for n in p.FILES if n!="de440s.bsp"):
            self.skipTest("arquivos Swiss ausentes")
        self.assertIn("Swiss",astro.configure("swiss",directory))
        r=advanced.extras(J,*astro.natal(J,0,0))
        for name in ("Chiron","Ceres","Pallas","Juno","Vesta","Pholus"):
            self.assertTrue(0<=r[name]["longitude"]<360)
        self.assertTrue(250<r["Chiron"]["longitude"]<253)
    def test_independent_grid(self):
        if not all(p.status(p.data_dir()).values()): self.skipTest("efemérides ausentes")
        astro.configure("swiss",p.data_dir())
        for value in ("1900-01-01T12:00","2000-01-01T12:00","2027-07-01T12:00","2100-01-01T12:00"):
            result=p.validate(astro.jd(astro.utc(value,"UTC")))
            if result["status"]=="unavailable": self.skipTest(result["reason"])
            self.assertEqual(result["status"],"passed",result)
            self.assertEqual(len(result["points"]),10)

if __name__=="__main__": unittest.main(verbosity=2)
