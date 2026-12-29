"""Busca lexical local de documentos autorizados; sem rede ou persistência."""
import argparse
import json
import re
import os
import subprocess
import unicodedata
from collections import Counter
from pathlib import Path

def normalize(value):
    return ''.join(c for c in unicodedata.normalize('NFKD',value.casefold()) if not unicodedata.combining(c))

def tokens(value):
    return re.findall(r'[^\W_]+',normalize(value),flags=re.UNICODE)

def rank_pages(pages,query,limit=8):
    query_terms=set(tokens(query))
    if not query_terms or not 1<=limit<=30:
        raise ValueError('Consulta vazia ou limite fora de 1–30')
    hits=[]
    for number,text in pages:
        counts=Counter(tokens(text))
        distinct=sum(t in counts for t in query_terms)
        if distinct:
            occurrences=sum(counts[t] for t in query_terms)
            hits.append({'pdf_page':number,'matched_terms':distinct,'query_terms':len(query_terms),'occurrences':occurrences})
    return sorted(hits,key=lambda x:(-x['matched_terms'],-x['occurrences'],x['pdf_page']))[:limit]

def read_pdf(path,start=1,end=None,ocr=False,lang='eng'):
    import fitz
    if not path.is_file() or path.suffix.lower()!='.pdf':
        raise ValueError('Selecione um PDF local autorizado')
    pages=[];methods={};missing=[]
    with fitz.open(path) as doc:
        stop=doc.page_count if end is None else end
        if not 1<=start<=stop<=doc.page_count:
            raise ValueError('Intervalo inválido; números físicos do PDF começam em 1')
        if ocr and stop-start+1>20:
            raise ValueError('OCR: selecione até 20 páginas por consulta')
        for n in range(start,stop+1):
            p=doc[n-1]
            text=p.get_text().strip()
            method='text'
            if len(text)<40 and ocr:
                pix=p.get_pixmap(dpi=165,colorspace=fitz.csGRAY)
                proc=subprocess.run(['tesseract','stdin','stdout','-l',lang,'--psm','3'],input=pix.tobytes('png'),capture_output=True,timeout=90,env=dict(os.environ,OMP_THREAD_LIMIT='1'))
                if proc.returncode:
                    raise RuntimeError('OCR falhou; confira Tesseract e o idioma local')
                text=proc.stdout.decode(errors='replace').strip();method='ocr'
            if not text:
                missing.append(n)
            pages.append((n,text));methods[n]=method
        return pages,methods,missing,doc.page_count

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pdf',type=Path,required=True);p.add_argument('--query',required=True);p.add_argument('--start',type=int,default=1);p.add_argument('--end',type=int);p.add_argument('--limit',type=int,default=8);p.add_argument('--ocr',action='store_true');p.add_argument('--lang',default='eng')
    a=p.parse_args()
    try:
        if not re.fullmatch(r'[a-zA-Z_]+(?:\+[a-zA-Z_]+)*',a.lang):raise ValueError('Idioma OCR inválido')
        pages,methods,missing,total=read_pdf(a.pdf,a.start,a.end,a.ocr,a.lang)
        hits=rank_pages(pages,a.query,a.limit)
        for h in hits:h['extraction']=methods[h['pdf_page']]
        print(json.dumps({'page_count':total,'pages_examined':len(pages),'pages_without_text':missing,'hits':hits,'notice':'Busca lexical, confira página e contexto; não é leitura automática nem validação científica.'},ensure_ascii=False,indent=2))
    except (ImportError,ValueError,RuntimeError,OSError,subprocess.TimeoutExpired) as exc:
        p.error(str(exc))
if __name__=='__main__':main()
