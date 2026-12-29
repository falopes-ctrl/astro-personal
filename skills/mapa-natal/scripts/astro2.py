"""Astro Personal 2.3 CLI. JSON output; no external calls."""
import argparse,json
from datetime import datetime
from astro import utc,jd,natal,position,point,aspects,PLANETS,swe
import advanced as a
import astro
import precision23 as precision

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["natal","transits","calendar","solar-return","progressions","synastry","returns","stations","lunations","eclipses","astrocartography","election","audit","validate","sensitivity","houses","asteroids"])
    p.add_argument("--birth");p.add_argument("--tz",default="UTC");p.add_argument("--lat",type=float);p.add_argument("--lon",type=float)
    p.add_argument("--at");p.add_argument("--end");p.add_argument("--year",type=int);p.add_argument("--planet",choices=list(PLANETS),default="Sun")
    p.add_argument("--birth2");p.add_argument("--tz2");p.add_argument("--lat2",type=float);p.add_argument("--lon2",type=float)
    p.add_argument("--return-lat",type=float);p.add_argument("--return-lon",type=float)
    p.add_argument("--fast",action="store_true");p.add_argument("--svg",action="store_true")
    p.add_argument("--backend",choices=["auto","swiss","moshier"],default="auto")
    p.add_argument("--ephe-dir");p.add_argument("--jpl-kernel");p.add_argument("--uncertainty-min",type=int,default=5);p.add_argument("--tolerance-arcsec",type=float,default=1.0)
    v=p.parse_args()
    directory=v.ephe_dir or precision.data_dir()
    try: astro.configure(v.backend,directory)
    except ValueError as err: p.error(str(err))
    def coords(lat,lon):
        if (lat is None)!=(lon is None) or (lat is not None and not(-90<lat<90 and -180<=lon<=180)): p.error("Coordenadas inválidas ou incompletas")
    coords(v.lat,v.lon);coords(v.lat2,v.lon2);coords(v.return_lat,v.return_lon)
    def time(value):
        if not value: p.error("Data obrigatória")
        return jd(utc(value,v.tz))
    def make(j,lat,lon):
        if lat is None: return {n:point(*position(j,k)) for n,k in PLANETS.items()},None
        return natal(j,lat,lon)
    def interval():
        l,r=time(v.at),time(v.end)
        if not l<r<=l+366*5:p.error("Intervalo máximo 5 anos")
        if v.fast and r-l>366:p.error("Com planetas rápidos, máximo 366 dias")
        return l,r
    result={"meta":{"engine":swe.version,"backend":astro.backend_name(),"files_verified":precision.status(directory),"zodiac":"tropical","houses":"Placidus if coordinates supplied","timezone":v.tz,"natal_orb":6,"transit_orb":2,"independent_validation":False}}
    m=v.mode
    if m=="validate":
        from pathlib import Path
        result["validation"]=precision.validate(time(v.at),v.jpl_kernel or Path(directory)/"de440s.bsp",v.tolerance_arcsec)
        result["meta"]["independent_validation"]=result["validation"]["status"]=="passed"
    elif m=="audit":result["checks"]={"sun_j2000":position(2451545,swe.SUN),"moon_j2000":position(2451545,swe.MOON)}
    elif m in ("stations","lunations","eclipses"):result["events"]=getattr(a,m)(*interval(),v.tz)
    else:
        if not v.birth or "T" not in v.birth:p.error("Informe data e hora ISO; se hora desconhecida, use protocolo de intervalo da skill, não invente hora")
        j=time(v.birth);pts,c=make(j,v.lat,v.lon)
        result["meta"].update(birth_utc=utc(v.birth,v.tz).isoformat(),latitude=v.lat,longitude=v.lon)
        if m=="sensitivity":result["sensitivity"]=precision.sensitivity(j,v.lat,v.lon,v.uncertainty_min)
        elif m=="houses":result["house_comparison"]=precision.compare_houses(j,v.lat,v.lon)
        elif m=="asteroids":
            extra=a.extras(j,pts,c)
            result["asteroids"]={k:extra[k] for k in ("Chiron","Ceres","Pallas","Juno","Vesta","Pholus")}
            result["available"]=sum(x is not None for x in result["asteroids"].values())
            result["aspects_to_natal"]=aspects({k:v for k,v in result["asteroids"].items() if v is not None},pts,2)
            result["meta"]["asteroid_orb"]=2
        elif m=="natal":
            result.update(points=pts,cusps=c,aspects=aspects(pts,pts,6,True),extras=a.extras(j,pts,c),structure=a.natal_structure(pts,c))
            if v.svg:result["svg"]=a.chart_svg(pts,c)
        elif m=="transits":
            t=time(v.at);tr={n:point(*position(t,k),c) for n,k in PLANETS.items()};result.update(transits=tr,aspects=aspects(tr,pts,2))
            for h in result["aspects"]:
                name=h["a"];target=pts[h["b"]]["longitude"];angle=next(k for k,val in a.ASPECTS.items() if val==h["aspect"])
                future=abs(abs(a.delta(position(t+.001,PLANETS[name])[0],target))-angle)
                h["phase"]="exact" if h["orb"]<1e-7 else "applying" if future<h["orb"] else "separating"
        elif m=="calendar":result["events"]=a.exact_calendar(*interval(),pts,v.tz,v.fast)
        elif m=="solar-return":
            if not v.year:p.error("--year obrigatório")
            result["return"]=a.solar_return(j,v.year,v.tz,v.return_lat,v.return_lon)
        elif m=="progressions":result["progressions"]=a.progressions(j,time(v.at))
        elif m=="synastry":
            if not v.birth2 or "T" not in v.birth2:p.error("--birth2 data/hora obrigatório")
            pts2,c2=make(jd(utc(v.birth2,v.tz2 or v.tz)),v.lat2,v.lon2)
            result.update(a.relationship(pts,pts2,c,c2))
        elif m=="returns":result["events"]=a.returns(j,pts[v.planet]["longitude"],PLANETS[v.planet],*interval(),v.tz)
        elif m=="astrocartography":result["lines"]=a.angular_lines(j)
        elif m=="election":
            if v.return_lat is None:p.error("--return-lat e --return-lon para local do evento")
            result["samples"]=a.election(*interval(),v.return_lat,v.return_lon,pts,v.tz)
    print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
if __name__=="__main__":main()
