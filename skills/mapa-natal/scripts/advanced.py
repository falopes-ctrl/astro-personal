"""Local astronomical extensions. No network or persistent user data."""
import math
from datetime import timedelta
from zoneinfo import ZoneInfo
import swisseph as swe
import astro
from astro import PLANETS, ASPECTS, delta, position, point, natal, aspects, dt, jd, house

def event_time(j, tz):
    d=dt(j)
    return {"utc":d.isoformat(),"local":d.astimezone(ZoneInfo(tz)).isoformat()}

def root(f,a,b):
    fa,fb=f(a),f(b)
    if abs(fa)<1e-10: return a
    if abs(fb)<1e-10: return b
    if fa*fb>0: raise ValueError("Raiz não delimitada")
    for _ in range(45):
        m=(a+b)/2
        if m==a or m==b: break
        fm=f(m)
        if fa*fm<=0: b=m
        else: a,fa=m,fm
    return (a+b)/2

def crossings(f,a,b,step,angular=False):
    if not a<b or step<=0: raise ValueError("Intervalo inválido")
    t=a; prev=f(t); last=None
    while t<b:
        end=min(b,t+step); cur=f(end)
        if prev*cur<=0 and (not angular or abs(prev-cur)<180):
            r=root(f,t,end)
            if abs(f(r))<1e-5 and (last is None or abs(r-last)>1e-5):
                yield r; last=r
        t,prev=end,cur

def returns(j, target, planet, a,b,tz):
    f=lambda t:delta(position(t,planet)[0],target)
    step=1/48 if planet==swe.MOON else .125
    return [dict(event_time(t,tz),residual_deg=abs(f(t)),speed=position(t,planet)[1])
            for t in crossings(f,a,b,step,True)]

def solar_return(j,year,tz,lat=None,lon=None):
    from datetime import datetime,timezone
    birth=dt(j); center=jd(datetime(year,birth.month,min(birth.day,28) if birth.month==2 else birth.day,tzinfo=timezone.utc))
    f=lambda t:delta(position(t,swe.SUN)[0],position(j,swe.SUN)[0])
    hits=list(crossings(f,center-5,center+5,.25,True))
    if len(hits)!=1: raise ValueError("Retorno solar não isolado")
    t=hits[0]; result=dict(event_time(t,tz),residual_deg=abs(f(t)))
    if lat is not None and lon is not None:
        result["points"],result["cusps"]=natal(t,lat,lon)
    else: result["points"]={n:point(*position(t,p)) for n,p in PLANETS.items()}
    return result

def progressions(j,at):
    if at<j: raise ValueError("Data anterior ao nascimento")
    t=j+(at-j)/365.2422
    return {"progressed_utc":dt(t).isoformat(),"convention":"1 day per tropical year","points":{n:point(*position(t,p)) for n,p in PLANETS.items()}}

def midpoint(a,b):
    d=delta(b,a)
    return None if abs(abs(d)-180)<1e-8 else (a+d/2)%360

def relationship(a,b,ca=None,cb=None,orb=6):
    shared={k:midpoint(v["longitude"],b[k]["longitude"]) for k,v in a.items() if k in b and k not in ("ASC","MC")}
    return {"cross_aspects":aspects(a,b,orb),"composite":{k:point(v) if v is not None else None for k,v in shared.items()},
            "A_in_B_houses":{k:house(v["longitude"],cb) for k,v in a.items() if k not in ("ASC","MC")} if cb else None,
            "B_in_A_houses":{k:house(v["longitude"],ca) for k,v in b.items() if k not in ("ASC","MC")} if ca else None}

def stations(a,b,tz):
    out=[]
    for n,p in PLANETS.items():
        if p<swe.MERCURY: continue
        f=lambda t:position(t,p)[1]
        for t in crossings(f,a,b,.25):
            out.append(dict(event_time(t,tz),planet=n,direction="direct" if f(t+.01)>0 else "retrograde",speed=f(t)))
    return sorted(out,key=lambda x:x["utc"])

def lunations(a,b,tz):
    out=[]
    for angle in (0,90,180,270):
        f=lambda t:delta(position(t,swe.MOON)[0]-position(t,swe.SUN)[0],angle)
        for t in crossings(f,a,b,1/24,True):
            out.append(dict(event_time(t,tz),elongation=angle,residual_deg=abs(f(t))))
    return sorted(out,key=lambda x:x["utc"])

def eclipses(a,b,tz):
    out=[]
    for kind,fn in [("solar",swe.sol_eclipse_when_glob),("lunar",swe.lun_eclipse_when)]:
        cursor=a-1e-5
        while True:
            flags,times=fn(cursor,astro.FLAGS & (swe.FLG_SWIEPH|swe.FLG_MOSEPH))
            t=times[0]
            if t>b: break
            if t>=a: out.append(dict(event_time(t,tz),kind=kind,flags=flags))
            cursor=t+1
    return sorted(out,key=lambda x:x["utc"])

def exact_calendar(a,b,natal_points,tz,fast=False):
    out=[]
    for n,p in PLANETS.items():
        if not fast and p<swe.MARS: continue
        # Split at stations to catch contacts around turning points.
        step=1/48 if p==swe.MOON else .25
        speed=lambda t:position(t,p)[1]
        cuts=[a,*[x for x in crossings(speed,a,b,step) if a<x<b],b]
        samples=[]
        for l,r in zip(cuts,cuts[1:]):
            t=l
            while t<r:
                end=min(t+step,r); samples.append((t,end,position(t,p)[0],position(end,p)[0]));t=end
        for key,v in natal_points.items():
            for angle in (0,60,-60,90,-90,120,-120,180):
                target=(v["longitude"]+angle)%360
                f=lambda t:delta(position(t,p)[0],target)
                last=None
                for t,end,x,y in samples:
                    l,r=delta(x,target),delta(y,target)
                    if l*r>0 or abs(l-r)>=180: continue
                    z=root(f,t,end)
                    if abs(f(z))>1e-5 or (last is not None and abs(z-last)<1e-5): continue
                    last=z
                    out.append(dict(event_time(z,tz),transit=n,natal=key,aspect=ASPECTS[abs(angle)],residual_deg=abs(f(z)),speed=speed(z)))
    return sorted(out,key=lambda x:x["utc"])

def extras(j,points,cusps):
    out={}
    for name,code in [("True Node",swe.TRUE_NODE),("Mean Node",swe.MEAN_NODE),("Mean Lilith",swe.MEAN_APOG)]:
        out[name]=point(*position(j,code),cusps)
    out["South Node"]=point((out["True Node"]["longitude"]+180)%360,c=cusps)
    if cusps:
        sun,moon,asc=[points[n]["longitude"] for n in ("Sun","Moon","ASC")]
        day=points["Sun"]["house"] in range(7,13)
        out["Part of Fortune"]=point((asc+(moon-sun)*(1 if day else -1))%360,c=cusps)
    for name, code in [("Chiron",swe.CHIRON),("Ceres",swe.CERES),("Pallas",swe.PALLAS),("Juno",swe.JUNO),("Vesta",swe.VESTA),("Pholus",swe.PHOLUS)]:
        try:
            astro.require_swiss(j)
            x=astro.calc(j,code)
            out[name]=point(x[0],x[3],cusps)
        except (swe.Error,RuntimeError,ValueError):
            out[name]=None
    return out

def angular_lines(j,step=5):
    if not 1<=step<=30: raise ValueError("Passo 1–30°")
    gst=swe.sidtime(j)*15
    out={}
    for n,p in PLANETS.items():
        eq=astro.calc(j,p,swe.FLG_EQUATORIAL)
        ra,dec=eq[:2]
        lines={"MC":delta(ra,gst),"IC":delta(ra+180,gst),"ASC":[],"DSC":[]}
        for lat in range(-85,86,step):
            x=-math.tan(math.radians(lat))*math.tan(math.radians(dec))
            if abs(x)>1: continue
            h=math.degrees(math.acos(x))
            lines["ASC"].append([lat,delta(ra-h,gst)])
            lines["DSC"].append([lat,delta(ra+h,gst)])
        out[n]=lines
    return out

def election(a,b,lat,lon,targets,tz,step_hours=6):
    if not a<b or b-a>31 or not 1<=step_hours<=24: raise ValueError("Janela máxima 31 dias, passo 1–24h")
    out=[];t=a
    while t<=b:
        pts,c=natal(t,lat,lon)
        out.append(dict(event_time(t,tz),moon=pts["Moon"],aspects=aspects(pts,targets,2)))
        t+=step_hours/24
    return out

TRAD_RULERS=("Mars","Venus","Mercury","Moon","Sun","Mercury","Venus","Mars","Jupiter","Saturn","Saturn","Jupiter")
EXALT={"Sun":0,"Moon":1,"Jupiter":3,"Mercury":5,"Saturn":6,"Mars":9,"Venus":11}
def natal_structure(points,cusps):
    out={}
    for n,v in points.items():
        if n in ("ASC","MC"): continue
        s=int(v["longitude"]//30)
        item={"dispositor":TRAD_RULERS[s],"element":("fire","earth","air","water")[s%4],"modality":("cardinal","fixed","mutable")[s%3]}
        dignities=[]
        if TRAD_RULERS[s]==n: dignities.append("domicile")
        if TRAD_RULERS[(s+6)%12]==n: dignities.append("detriment")
        if EXALT.get(n)==s: dignities.append("exaltation")
        if EXALT.get(n)==(s+6)%12: dignities.append("fall")
        item["traditional_dignities"]=dignities;out[n]=item
    minor=[]
    keys=list(points)
    for i,n in enumerate(keys):
        for m in keys[i+1:]:
            d=abs(delta(points[n]["longitude"],points[m]["longitude"]))
            for angle in (30,45,72,135,144,150):
                if abs(d-angle)<=2: minor.append({"a":n,"b":m,"angle":angle,"orb":abs(d-angle)})
    return {"planets":out,"house_rulers":[TRAD_RULERS[int(x//30)] for x in cusps] if cusps else None,"minor_aspects":minor}

def chart_svg(points,cusps):
    # Original geometry, no third-party graphics.
    from html import escape
    def xy(angle,r):
        a=math.radians(angle);return 250-r*math.cos(a),250+r*math.sin(a)
    asc=points.get("ASC",{"longitude":0})["longitude"]
    el=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 540" role="img" aria-label="Mapa tropical"><rect width="500" height="540" fill="#fff"/>']
    for r in (225,190,145):el.append(f'<circle cx="250" cy="250" r="{r}" fill="none" stroke="#49566b"/>')
    from astro import SIGNS
    for i,s in enumerate(SIGNS):
        x,y=xy(i*30-asc,225);u,v=xy(i*30-asc,190)
        el.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="#49566b"/>')
        x,y=xy(i*30+15-asc,208);el.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="10">{escape(s)}</text>')
    for i,c in enumerate(cusps or ()):
        x,y=xy(c-asc,190);u,v=xy(c-asc,145);el.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="#999"/>')
    # Leaders to sorted label lanes avoid collisions.
    ranked=sorted(points.items(),key=lambda a:(a[1]["longitude"]-asc)%360)
    for i,(n,p) in enumerate(ranked):
        a=p["longitude"]-asc;x,y=xy(a,145);side=0 if x<250 else 1
        el.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="#a57231"/><text x="{x:.2f}" y="{y+3:.2f}" font-size="8" text-anchor="middle" fill="white">{i+1}</text>')
    # Fixed legend with exact positions rather than overlapping text on wheel.
    for i,(n,p) in enumerate(ranked):
        x=120+(i%2)*150;y=165+(i//2)*27
        el.append(f'<text x="{x}" y="{y}" font-size="11">{i+1}. {escape(n)} {p["degree"]:.1f}° {escape(p["sign"][:3])}</text>')
    el.append('<text x="250" y="520" text-anchor="middle" font-size="12">Tropical · posições eclípticas</text></svg>')
    return "".join(el)
