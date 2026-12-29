import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import biblioteca22 as b

class TestBiblioteca(unittest.TestCase):
    def test_accent(self):self.assertEqual(b.tokens('TRÂNSITOS, relações!'),['transitos','relacoes'])
    def test_rank(self):
        h=b.rank_pages([(1,'lua lua lua'),(3,'Lua e Saturno'),(2,'Saturno Lua')],'lua saturno')
        self.assertEqual([x['pdf_page'] for x in h],[2,3,1])
    def test_no_match(self):self.assertEqual(b.rank_pages([(1,'Sol')],'Marte'),[])
    def test_limits(self):
        for q,n in [('',8),('sol',0),('sol',31)]:
            with self.assertRaises(ValueError):b.rank_pages([],q,n)
    def test_no_text_copied(self):
        x=b.rank_pages([(1,'lua dado privado')],'lua')[0]
        self.assertNotIn('dado privado',str(x))
    def test_pdf_page_selection(self):
        try:import fitz
        except ImportError:self.skipTest('PyMuPDF não disponível')
        with TemporaryDirectory() as tmp:
            f=Path(tmp)/'sample.pdf'
            with fitz.open() as d:
                p=d.new_page();p.insert_text((72,72),'Lua Saturno')
                d.new_page();d.save(f)
            pages,m,missing,total=b.read_pdf(f,1,2)
            self.assertEqual(total,2);self.assertEqual(missing,[2]);self.assertEqual(b.rank_pages(pages,'lua')[0]['pdf_page'],1)
            with self.assertRaises(ValueError):b.read_pdf(f,0,1)
    def test_ocr_limit(self):
        try:import fitz
        except ImportError:self.skipTest('PyMuPDF não disponível')
        with TemporaryDirectory() as tmp:
            f=Path(tmp)/'sample.pdf'
            with fitz.open() as d:
                for _ in range(21):d.new_page()
                d.save(f)
            with self.assertRaises(ValueError):b.read_pdf(f,1,21,True)
if __name__=='__main__':unittest.main(verbosity=2)
