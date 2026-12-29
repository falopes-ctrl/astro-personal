import unittest
from datetime import date
import astro21 as a
class NewTests(unittest.TestCase):
    def test_birth(self): self.assertEqual(a.profection(date(2000,1,1),date(2000,1,1),0)['house_whole_sign'],1)
    def test_cycle(self): self.assertEqual(a.profection(date(2000,1,1),date(2012,1,1),11)['sign'],'Peixes')
    def test_before_birthday(self): self.assertEqual(a.profection(date(2000,6,1),date(2020,5,31),0)['age'],19)
    def test_leap(self): self.assertEqual(a.profection(date(2000,2,29),date(2021,2,28),0)['age'],21)
    def test_invalid(self):
        with self.assertRaises(ValueError): a.profection(date(2000,1,1),date(1999,1,1),0)
        with self.assertRaises(ValueError): a.profection(date(2000,1,1),date(2020,1,1),12)
    def test_synthesis(self):
        items=[{'a':'Sun','b':'Moon','aspect':'conjunção','orb':3},{'a':'Mars','b':'Venus','aspect':'sextil','orb':.1}]
        self.assertEqual(a.synthesis({'aspects':items})['aspects_by_geometric_exactness'][0]['a'],'Mars')
    def test_invalid_aspect(self):
        with self.assertRaises(ValueError): a.synthesis({'aspects':[{'aspect':'sextil','orb':float('nan')}]})
    def test_diary(self):
        x=a.diary([{'registered_at':'2026-01-01T00:00:00Z','event_at':'2026-01-02T00:00:00Z','outcome':'unmatched'}])
        self.assertEqual(x['self_reported_prospective'],1);self.assertEqual(x['outcomes']['unmatched'],1)
    def test_diary_bad_timezone(self):
        with self.assertRaises(ValueError): a.diary([{'registered_at':'2026-01-01','event_at':'2026-01-02','outcome':'pending'}])
    def test_star_chart_epoch(self):
        try: import swisseph
        except ImportError: self.skipTest('PySwissEph indisponível')
        with self.assertRaises(ValueError): a.fixed_stars('2000-01-02T12:00','UTC',chart={'meta':{'birth_utc':'2000-01-01T12:00:00+00:00'},'points':{}})
    def test_stars(self):
        try: import swisseph
        except ImportError: self.skipTest('PySwissEph indisponível')
        x=a.fixed_stars('2000-01-01T12:00','UTC',1)
        self.assertEqual(len(x['stars'])+len(x['unavailable']),len(a.STARS))
        self.assertTrue(all(0<=s['longitude']<360 for s in x['stars']))
if __name__=='__main__': unittest.main(verbosity=2)
