"""Complementos locais do Astro Personal 2.1. Sem rede ou gravação de dados."""
import argparse
import json
import math
from pathlib import Path
from datetime import date, datetime
from collections import Counter

SIGNS = 'Áries Touro Gêmeos Câncer Leão Virgem Libra Escorpião Sagitário Capricórnio Aquário Peixes'.split()
RULERS = 'Mars Venus Mercury Moon Sun Mercury Venus Mars Jupiter Saturn Saturn Jupiter'.split()
STARS = ('Spica', 'Regulus', 'Aldebaran', 'Antares', 'Sirius', 'Fomalhaut')

def profection(birth, at, asc):
    if at < birth or not 0 <= asc <= 11:
        raise ValueError('Data ou signo ascendente inválido')
    try:
        anniversary = birth.replace(year=at.year)
    except ValueError:
        anniversary = date(at.year, 2, 28)
    age = at.year - birth.year - (at < anniversary)
    sign = (asc + age) % 12
    return {'age': age, 'house_whole_sign': age % 12 + 1, 'sign': SIGNS[sign],
            'traditional_ruler': RULERS[sign], 'method': 'annual whole-sign profection',
            'leap_day_convention': '28 February in non-leap years'}

def synthesis(chart):
    aspects = chart.get('aspects', [])
    if not isinstance(aspects, list):
        raise ValueError('aspects deve ser lista')
    allowed = {'conjunção','sextil','quadratura','trígono','oposição'}
    rows = []
    for item in aspects:
        orb = item['orb']
        if not isinstance(orb, (int,float)) or not math.isfinite(orb) or not 0 <= orb <= 180 or item['aspect'] not in allowed:
            raise ValueError('Aspecto inválido')
        rows.append({k:item[k] for k in ('a','b','aspect','orb')})
    return {'aspects_by_geometric_exactness': sorted(rows,key=lambda x:x['orb']),
            'notice': 'Orbe é distância angular, não probabilidade ou importância humana.'}

def diary(entries):
    if not isinstance(entries,list):
        raise ValueError('Diário deve ser uma lista')
    counts = Counter()
    prospective = 0
    for item in entries:
        registration = datetime.fromisoformat(item['registered_at'].replace('Z','+00:00'))
        event = datetime.fromisoformat(item['event_at'].replace('Z','+00:00'))
        outcome = item['outcome']
        if registration.utcoffset() is None or event.utcoffset() is None:
            raise ValueError('Datas devem conter offset')
        if outcome not in ('pending','matched','unmatched','unclear'):
            raise ValueError('Resultado inválido')
        counts[outcome] += 1
        prospective += registration < event
    return {'records': len(entries), 'self_reported_prospective': prospective,
            'outcomes': {k: counts[k] for k in ('pending','matched','unmatched','unclear')},
            'notice': 'Contagem descritiva; sem validação de timestamps, causalidade ou eficácia.'}

def fixed_stars(at, tz, orb=1, chart=None, ephe_path=None):
    if not 0 < orb <= 5:
        raise ValueError('Orbe deve ser maior que zero e até 5 graus')
    from astro import utc, jd, swe, delta
    if ephe_path:
        swe.set_ephe_path(str(Path(ephe_path).resolve()))
    instant = utc(at,tz)
    j = jd(instant)
    if chart is not None:
        # Require the chart's verified epoch; do not compare coordinates of different dates.
        chart_instant = utc(chart['meta']['birth_utc'],'UTC')
        if abs((instant-chart_instant).total_seconds()) > 1:
            raise ValueError('Data da estrela deve coincidir com a época do mapa')
        for value in chart['points'].values():
            lon=value['longitude']
            if not isinstance(lon,(int,float)) or not math.isfinite(lon) or not 0<=lon<360:
                raise ValueError('Longitude natal inválida')
    rows, unavailable = [], []
    for name in STARS:
        try:
            x, resolved, flags = swe.fixstar2_ut(name,j,swe.FLG_MOSEPH)
            if not (math.isfinite(x[0]) and math.isfinite(x[1])):
                raise ValueError('Posição não finita')
            row = {'star': name, 'resolved_name': resolved, 'longitude': x[0]%360,
                   'latitude': x[1], 'returned_flags': flags}
            if chart is not None:
                row['longitude_conjunctions'] = [
                    {'point': p, 'separation_deg': abs(delta(x[0],v['longitude']))}
                    for p,v in chart['points'].items()
                    if abs(delta(x[0],v['longitude'])) <= orb]
            rows.append(row)
        except (swe.Error, ValueError) as exc:
            unavailable.append({'star':name,'reason':str(exc)})
    return {'stars':rows,'unavailable':unavailable,'orb':orb,'engine':swe.version,
            'notice':'Posição eclíptica da data; conjunção por longitude, não distância espacial. Catálogo não incluído.'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='mode',required=True)
    q=sub.add_parser('profection');q.add_argument('--birth-date',type=date.fromisoformat,required=True);q.add_argument('--at',type=date.fromisoformat,required=True);q.add_argument('--asc-sign',type=int,required=True)
    q=sub.add_parser('synthesis');q.add_argument('--chart',type=Path,required=True)
    q=sub.add_parser('diary');q.add_argument('--journal',type=Path,required=True)
    q=sub.add_parser('stars');q.add_argument('--at',required=True);q.add_argument('--tz',default='UTC');q.add_argument('--orb',type=float,default=1);q.add_argument('--chart',type=Path);q.add_argument('--ephe-path')
    a=p.parse_args()
    try:
        if a.mode=='profection': result=profection(a.birth_date,a.at,a.asc_sign)
        elif a.mode=='synthesis': result=synthesis(json.loads(a.chart.read_text(encoding='utf-8')))
        elif a.mode=='diary': result=diary(json.loads(a.journal.read_text(encoding='utf-8')))
        else: result=fixed_stars(a.at,a.tz,a.orb,json.loads(a.chart.read_text(encoding='utf-8')) if a.chart else None,a.ephe_path)
    except (ValueError, KeyError, TypeError, OSError, ImportError) as exc:
        p.error(str(exc))
    print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))

if __name__=='__main__': main()
