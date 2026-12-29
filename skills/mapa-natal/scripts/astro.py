"""Astro Personal: JSON natal and transit calculations. No network calls."""
import argparse, json, math
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import swisseph as swe

PLANETS={swe.get_planet_name(i):i for i in range(10)}
SIGNS='Áries Touro Gêmeos Câncer Leão Virgem Libra Escorpião Sagitário Capricórnio Aquário Peixes'.split()
ASPECTS={0:'conjunção',60:'sextil',90:'quadratura',120:'trígono',180:'oposição'}
FLAGS=swe.FLG_MOSEPH|swe.FLG_SPEED

def configure(backend="auto", directory=None):
    """Select one backend per run. Reject silent Swiss -> Moshier fallback."""
    global FLAGS
    from precision23 import data_dir, status
    from pathlib import Path
    directory=Path(directory) if directory else data_dir()
    present=status(directory)
    swiss=all(present[k] for k in ("sepl_18.se1","semo_18.se1","seas_18.se1"))
    if backend=="swiss" and not swiss:
        raise ValueError("Efemérides Swiss ausentes/inválidas; execute precision23.py setup")
    swe.close()
    if swiss and backend!="moshier":
        swe.set_ephe_path(str(directory.resolve()))
        FLAGS=swe.FLG_SWIEPH|swe.FLG_SPEED
    else:
        FLAGS=swe.FLG_MOSEPH|swe.FLG_SPEED
    return backend_name()

def backend_name():
    return "Swiss Ephemeris (arquivos DE441)" if FLAGS&swe.FLG_SWIEPH else "Moshier"

def calc(j,p,extra=0):
    x,f=swe.calc_ut(j,p,FLAGS|extra)
    expected=FLAGS&(swe.FLG_SWIEPH|swe.FLG_MOSEPH)
    if not f&expected: raise RuntimeError("Backend inesperado: fallback silencioso recusado")
    return x

def require_swiss(j):
    if not FLAGS&swe.FLG_SWIEPH: raise RuntimeError("Efemérides Swiss não selecionadas")
    return calc(j,swe.SUN)


def utc(value,tz):
    d=datetime.fromisoformat(value)
    if d.tzinfo: return d.astimezone(timezone.utc)
    z=ZoneInfo(tz); candidates=set()
    for fold in (0,1):
        u=d.replace(tzinfo=z,fold=fold).astimezone(timezone.utc)
        if u.astimezone(z).replace(tzinfo=None)==d: candidates.add(u)
    if len(candidates)!=1: raise ValueError('Horário ambíguo ou inexistente: informe offset explícito.')
    return candidates.pop()
def jd(d): return swe.julday(d.year,d.month,d.day,d.hour+d.minute/60+d.second/3600+d.microsecond/3.6e9)
def dt(j):
    y,m,d,h=swe.revjul(j); return datetime(y,m,d,tzinfo=timezone.utc)+timedelta(hours=h)
def delta(a,b): return (a-b+180)%360-180
def house(x,c):
    return next((i+1 for i,v in enumerate(c) if (x-v)%360<(c[(i+1)%12]-v)%360),None)
def position(j,p):
    x=calc(j,p)
    return x[0],x[3]
def point(x,speed=None,c=None):
    return dict(longitude=x,sign=SIGNS[int(x//30)%12],degree=x%30,speed=speed,house=house(x,c) if c else None)
def aspects(a,b,orb,same=False):
    out=[]
    for i,(n,x) in enumerate(a.items()):
        for k,(m,y) in enumerate(b.items()):
            if same and k<=i: continue
            d=abs(delta(x['longitude'],y['longitude'])); q=min(ASPECTS,key=lambda q:abs(d-q))
            if abs(d-q)<=orb: out.append(dict(a=n,b=m,aspect=ASPECTS[q],orb=abs(d-q)))
    return sorted(out,key=lambda x:x['orb'])
def natal(j,lat,lon):
    c,axes=swe.houses(j,lat,lon,b'P')
    p={n:point(*position(j,i),c) for n,i in PLANETS.items()}
    p.update(ASC=point(axes[0],c=c),MC=point(axes[1],c=c))
    return p,c

def calendar(a,b,natal_points,tz):
    step=.25; events=[]
    for n,p in PLANETS.items():
        if p<swe.MARS: continue
        t=a; prev=position(t,p)[0]
        while t<b:
            end=min(t+step,b); cur=position(end,p)[0]
            for name,x in natal_points.items():
                for angle in (0,60,-60,90,-90,120,-120,180):
                    target=(x['longitude']+angle)%360
                    l,r=delta(prev,target),delta(cur,target)
                    if l*r>0 or abs(l-r)>=180 or (r==0 and end!=b): continue
                    lo,hi=t,end
                    for _ in range(24):
                        mid=(lo+hi)/2; z=delta(position(mid,p)[0],target)
                        if l*z<=0: hi=mid
                        else: lo=mid;l=z
                    exact=(lo+hi)/2; residual=abs(delta(position(exact,p)[0],target))
                    if residual>1e-5: continue
                    when=dt(exact)
                    events.append(dict(transit=n,natal=name,aspect=ASPECTS[abs(angle)],utc=when.isoformat(),local=when.astimezone(ZoneInfo(tz)).isoformat(),residual_deg=residual))
            t=end;prev=cur
    return sorted(events,key=lambda x:x['utc'])
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['natal','transits','calendar']);p.add_argument('--birth',required=True);p.add_argument('--tz',required=True);p.add_argument('--lat',type=float,required=True);p.add_argument('--lon',type=float,required=True);p.add_argument('--at');p.add_argument('--end');a=p.parse_args()
    if not(-90<a.lat<90 and -180<=a.lon<=180): p.error('Coordenadas inválidas')
    configure(); u=utc(a.birth,a.tz); j=jd(u); points,c=natal(j,a.lat,a.lon)
    result=dict(meta=dict(version=swe.version,backend=backend_name(),zodiac='tropical',houses='Placidus, longitude eclíptica',birth_utc=u.isoformat(),tz=a.tz,lat=a.lat,lon=a.lon),points=points,cusps=c,aspects=aspects(points,points,6,True))
    if a.mode!='natal':
        if not a.at: p.error('--at necessário')
        at=jd(utc(a.at,a.tz))
        if a.mode=='transits':
            t={n:point(*position(at,i),c) for n,i in PLANETS.items()};result.update(transits=t,transit_aspects=aspects(t,points,2))
        else:
            if not a.end: p.error('--end necessário')
            end=jd(utc(a.end,a.tz))
            if not at<end<=at+366*5:p.error('Intervalo inválido: máximo 5 anos')
            result['events']=calendar(at,end,points,a.tz)
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
