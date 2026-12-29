"""Astro Personal 2.3: local data setup, sensitivity and independent audit."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
from urllib.request import urlopen

SWISS = "https://raw.githubusercontent.com/aloistr/swisseph/master/ephe/"
JPL = "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/"
FILES = {
    "sepl_18.se1": (SWISS, 864591, "9f057b316b1890a7f9340d0bf92db96edbab4939dbcc54762b62f6a70a059eb0"),
    "semo_18.se1": (SWISS, 1304771, "1ca07bd67c24374d77226180c20a4f9996cba013697894810518e7eb582ca4f7"),
    "seas_18.se1": (SWISS, 240041, "911a60ed2d706049dab426c03ebc58978fbef20ffd22f9ad957daa2a721e7d89"),
    "de440s.bsp": (JPL, 32726016, "c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2"),
}
def data_dir():
    return Path(os.environ.get("ASTRO_EPHE_DIR", Path(__file__).with_name("ephemeris"))).expanduser()

def verified(path):
    path = Path(path)
    if path.name not in FILES or not path.is_file():
        return False
    _, size, digest = FILES[path.name]
    if path.stat().st_size != size:
        return False
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest() == digest if hasattr(hashlib, "file_digest") else hashlib.sha256(f.read()).hexdigest() == digest

def setup(directory, jpl=True):
    """Explicit opt-in download; no birth data or telemetry involved."""
    directory = Path(directory).expanduser()
    directory.mkdir(parents=True, exist_ok=True)
    for name, (base, size, digest) in FILES.items():
        if not jpl and name == "de440s.bsp":
            continue
        target = directory / name
        if verified(target):
            continue
        temp = None
        try:
            with tempfile.TemporaryDirectory(dir=directory) as folder:
                temp = Path(folder) / name
                with urlopen(base + name, timeout=60) as response, temp.open("wb") as f:
                    total = 0
                    while chunk := response.read(65536):
                        total += len(chunk)
                        if total > size:
                            raise ValueError(f"Tamanho inesperado: {name}")
                        f.write(chunk)
                if not verified(temp):
                    raise ValueError(f"SHA-256/tamanho incorreto: {name}; revise fonte oficial")
                os.replace(temp, target)
        except Exception as err:
            raise RuntimeError(f"Download de {name} não concluído: {err}") from err
    return status(directory)

def status(directory):
    return {name: verified(Path(directory) / name) for name in FILES}

def sensitivity(j, lat, lon, minutes=5):
    import astro
    if not 1 <= minutes <= 60:
        raise ValueError("Incerteza deve estar entre 1 e 60 minutos")
    out = {}
    for offset in range(-minutes, minutes+1):
        if lat is None:
            pts = {n: astro.point(*astro.position(j+offset/1440,k)) for n,k in astro.PLANETS.items()}
        else:
            pts, _ = astro.natal(j+offset/1440,lat,lon)
        for name, v in pts.items():
            r = out.setdefault(name, {"signs":[], "houses":[], "longitudes":[]})
            if v["sign"] not in r["signs"]: r["signs"].append(v["sign"])
            if v["house"] not in r["houses"]: r["houses"].append(v["house"])
            r["longitudes"].append(v["longitude"])
    for item in out.values():
        longs=item.pop("longitudes")
        item["max_offset_deg"]=max(abs(astro.delta(x,longs[minutes])) for x in longs)
        item["sign_stable"]=len(item["signs"])==1
        item["house_stable"]=len(item["houses"])==1 if lat is not None else None
    return {"uncertainty_minutes":minutes,"sample_step_minutes":1,"points":out,"note":"Amostragem, não retificação de horário."}

def compare_houses(j, lat, lon):
    import astro
    if lat is None: raise ValueError("Coordenadas obrigatórias")
    result={}
    for name, code in (("Placidus",b"P"),("Whole Sign",b"W"),("Equal",b"A")):
        try:
            cusps,axes=astro.swe.houses(j,lat,lon,code)
            result[name]={"cusps":cusps,"ASC":axes[0],"MC":axes[1],"planet_houses":{n:astro.house(astro.position(j,p)[0],cusps) for n,p in astro.PLANETS.items()}}
        except astro.swe.Error as err:
            result[name]={"error":str(err)}
    return result

def validate(j, kernel=None, tolerance_arcsec=1.0):
    """Compare two implementations, same apparent geocentric tropical frame.
    Outer-planet system barycenters; not a validation of houses or astrology.
    """
    import astro
    if not 0 < tolerance_arcsec <= 3600:
        raise ValueError("Tolerância fora do intervalo (0,3600]")
    kernel=Path(kernel) if kernel else data_dir()/"de440s.bsp"
    if not verified(kernel):
        return {"status":"unavailable","reason":"de440s.bsp ausente ou não autenticado pelo hash fixado"}
    try:
        from skyfield.api import load, load_file
        from skyfield.framelib import ecliptic_frame
    except ImportError:
        return {"status":"unavailable","reason":"Skyfield não instalado"}
    eph=load_file(str(kernel))
    try:
        ts=load.timescale(builtin=True)
        # Compare at identical TT; report (rather than hide) the independent UT1->TT model difference.
        primary_dt=astro.swe.deltat_ex(j,astro.FLAGS & (astro.swe.FLG_SWIEPH|astro.swe.FLG_MOSEPH))
        sky_dt=float(ts.ut1_jd(j).delta_t)
        t=ts.tt_jd(j+primary_dt)
        rows={}
        targets=("sun","moon","mercury","venus","mars barycenter","jupiter barycenter","saturn barycenter","uranus barycenter","neptune barycenter","pluto barycenter")
        for (name, code), target in zip(astro.PLANETS.items(),targets):
            _, longitude, _=eph["earth"].at(t).observe(eph[target]).apparent().frame_latlon(ecliptic_frame)
            primary=astro.position(j,code)[0]
            diff=abs(astro.delta(primary,float(longitude.degrees)))*3600
            rows[name]={"primary_deg":primary,"jpl_deg":float(longitude.degrees),"difference_arcsec":diff,"within_tolerance":diff<=tolerance_arcsec}
        return {"status":"passed" if all(x["within_tolerance"] for x in rows.values()) else "failed","primary":astro.backend_name(),"reference":"Skyfield / JPL DE440s","tolerance_arcsec":tolerance_arcsec,"max_difference_arcsec":max(x["difference_arcsec"] for x in rows.values()),"points":rows,"time_scale":{"tt_jd":j+primary_dt,"swiss_delta_t_seconds":primary_dt*86400,"skyfield_delta_t_seconds":sky_dt},"scope":"Somente longitudes aparentes geocêntricas no mesmo TT (conversão principal pelo Swiss; delta T independente informado); baricentros de Marte a Plutão. Não valida casas, asteroides ou astrologia."}
    finally:
        eph.close()

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["setup","status"])
    p.add_argument("--ephe-dir",type=Path,default=data_dir())
    p.add_argument("--swiss-only",action="store_true")
    args=p.parse_args()
    print(json.dumps(setup(args.ephe_dir,not args.swiss_only) if args.mode=="setup" else status(args.ephe_dir),indent=2))
