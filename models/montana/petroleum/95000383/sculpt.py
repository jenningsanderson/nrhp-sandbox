#!/usr/bin/env python3
"""MANUAL bespoke: Winnett School (95000383), 1919/1921, Mission/Craftsman.
Read S7, viewed Photos pp.1,3,5,7,9 (captions 2,4,6,8,10: SW,NW,SE,
north entrance, west entrance). Evidence: one-story stucco over daylight
basement (dark base band in photos), gently pitched hipped wood-shingle
roof, projecting battered entry porticos with curvilinear/stepped Mission
pediments + round arches on north (original) and west (1921 primary),
tall multipaned windows banding east/west, 5 large gym windows east with
cinderblock-infilled lowers, small round-arched north classroom windows,
frame mudroom at north entrance, chimneys. North unit + central gym built;
planned south third unit never built.
FOOTPRINT FLAG (MAJOR): Overture 25.3m E-W x 12.5m N-S, but text+photos
prove long axis N-S (north entrance short end, west/east long elevations,
south gym end). Dimensions transposed: model 12.5m wide x 25.3m long.
Overture ML height 3.35m rejected (daylight basement+12ft ceilings+eave);
eave 5.5m, ridge 7.7m, north pediment 7.95m by photo proportion."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'824b82be-4065-4f3a-ae2c-4f17d702096a','version':2,
  'outline':[[-108.353797,47.003568],[-108.3541296,47.0035689],[-108.3541303,47.0034564],[-108.3537977,47.0034555],[-108.353797,47.003568]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "95000383", "824b82be-4065-4f3a-ae2c-4f17d702096a"
X=6.27; Y=12.65; EAVE=5.5; TOP=7.7
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    faces={"north":([-X,Y],[X,Y]),"east":([X,Y],[X,-Y]),"south":([X,-Y],[-X,-Y]),"west":([-X,-Y],[-X,Y])}
    for a,b in faces.values():
        B.wall(a,b,EAVE,"wall",0,0)
        B.strip(a,b,0,1.25,"accent",0.06)       # dark daylight-basement band
        B.strip(a,b,1.25,1.42,"trim",0.09)      # water table
        B.strip(a,b,5.18,EAVE,"trim",0.14)      # eaves frieze
    B.hip(-X,X,-Y,Y,EAVE,TOP,inset=7.4,mat="roof",over=0.5)
    def tall(a,b,t,w=0.95,h0=2.1,h1=4.95):
        B.rect(a,b,t,w,h0,h1,mullions=2)
        for h in (h0+(h1-h0)/3,h0+2*(h1-h0)/3):
            B.rect(a,b,t,w,h-0.03,h+0.03,mat="trim",trim=False,mullions=0)
    def base_win(a,b,t):
        B.rect(a,b,t,0.85,0.35,1.05,mullions=1)
    # west long elevation: north-wing classroom band, west entry, gym windows S
    a,b=faces["west"]  # t: 0=south -> 1=north
    for y in (11.2,9.6,8.0,6.4,4.9):
        tall(a,b,(y+Y)/(2*Y)); base_win(a,b,(y+Y)/(2*Y))
    for y in (-4.2,-6.6,-9.0):
        tall(a,b,(y+Y)/(2*Y)); base_win(a,b,(y+Y)/(2*Y))
    # east long elevation: classroom band N, 5 large gym windows S (infill lowers)
    a,b=faces["east"]  # t: 0=north -> 1=south
    for y in (11.2,9.6,8.0,6.4,4.9):
        tall(a,b,(Y-y)/(2*Y)); base_win(a,b,(Y-y)/(2*Y))
    for y in (-3.2,-5.4,-7.6,-9.8,-11.6):
        tall(a,b,(Y-y)/(2*Y),w=1.25,h0=1.9,h1=5.0)
        B.poly(a,b,(Y-y)/(2*Y),1.25,[(-.5,1.9),(.5,1.9),(.5,2.75),(-.5,2.75)],"trim",0.11)  # cinderblock infill
    # south short end: one tall window + basement (photo p.5)
    a,b=faces["south"]; tall(a,b,0.78); base_win(a,b,0.78); base_win(a,b,0.3)
    # north short end basement windows flanking pediment
    a,b=faces["north"]; base_win(a,b,0.14); base_win(a,b,0.86)
    def pediment(a,b,t,width,top,door_h=3.6,flank=False):
        # stepped curvilinear Mission pediment: layered poly outlines (battered)
        def outline(scale,base):
            pts=[(-0.5,base),(-0.5,4.6),(-0.42,4.6),(-0.42,5.35),(-0.33,5.35),
                 (-0.30,6.15),(-0.20,6.75),(-0.10,top-0.18),(0,top),(0.10,top-0.18),
                 (0.20,6.75),(0.30,6.15),(0.33,5.35),(0.42,5.35),(0.42,4.6),(0.5,4.6),(0.5,base)]
            return [(u*scale,h) for u,h in pts]
        B.poly(a,b,t,width+0.18,outline(1.0,0.9),"accent",0.16)   # dark outline layer
        B.poly(a,b,t,width,outline(1.0,0.9),"wall",0.30)
        def arch_poly(tt,w,h0,h1,mat,off):
            r=w/2; spring=h1-r; o=[(-.5,h0),(.5,h0),(.5,spring)]
            for i in range(1,9):
                ang=math.pi*i/8; o.append((0.5*math.cos(ang),spring+r*math.sin(ang)))
            o.append((-.5,spring)); B.poly(a,b,tt,w,o,mat,off)
        arch_poly(t,2.3,1.1,4.95,"accent",0.34)                   # arch outline
        arch_poly(t,2.0,1.15,4.75,"trim",0.38)                    # recess
        B.poly(a,b,t,1.55,[(-.5,1.15),(.5,1.15),(.5,door_h),(-.5,door_h)],"accent",0.42)
        B.poly(a,b,t,0.07,[(-.5,1.15),(.5,1.15),(.5,door_h),(-.5,door_h)],"trim",0.45)
        arch_poly(t,0.55,top-1.55,top-0.55,"accent",0.36)         # louver slit
        if flank:
            n,L=B.outward(a,b)
            for dt in (-0.30,0.30):
                arch_poly(t+dt*width/L,1.0,2.25,4.0,"accent",0.34)
                arch_poly(t+dt*width/L,0.85,2.3,3.9,"trim",0.38)
    # north pediment (photo p.7, wide/battered, flanking arched windows)
    a,b=faces["north"]; pediment(a,b,0.5,6.6,7.95,flank=True)
    B.steps(a,b,0.5,w=2.6,top=1.15,n=5)
    # frame mudroom projecting at north entrance (text + photo p.7)
    B.box("trim",-1.25,1.25,Y+0.25,Y+1.35,0,2.55)
    B.g.quad("roof",P([-1.45,Y+0.15],2.85),P([1.45,Y+0.15],2.85),P([1.45,Y+1.55],2.45),P([-1.45,Y+1.55],2.45))
    # west pediment (photo p.9, primary 1921 entrance, at lobby y~+1.6)
    a,b=faces["west"]; pediment(a,b,(1.6+Y)/(2*Y),4.7,7.35)
    B.steps(a,b,(1.6+Y)/(2*Y),w=2.6,top=1.15,n=5)
    # chimneys (photos pp.1,3)
    B.chimney(-1.8,8.6,6.4,8.35,w=0.75); B.chimney(1.6,4.6,6.7,8.15,w=0.65)
    return B
if __name__=="__main__":
    write_model(REF,"Winnett School",GERS,build(),
      [0.86,0.82,0.74,1],[0.38,0.35,0.33,1],[0.30,0.24,0.20,1],EAVE,7.95,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9. Stucco 1-story+daylight basement (dark band), hipped shingle roof, N+W Mission curvilinear pediment porticos, banded multipaned windows, 5 E gym windows w/ infill, N mudroom, chimneys. FOOTPRINT AXIS TRANSPOSED in Overture (25.3 E-W) - modeled 12.5x25.3 N-S per text/photos, flagged. ML height rejected; eave 5.5/pediment 7.95m photo proportion. No generator/photo textures.",
      texture="ashlar")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/824b82be-4065-4f3a-ae2c-4f17d702096a/model.gltf",
        _here.parent / "models-by-gers/824b82be-4065-4f3a-ae2c-4f17d702096a.gltf",
        _repo / "public/models/montana/95000383.gltf",
        _here / "model.gltf",
        _here / "95000383.gltf",
        _here / "824b82be-4065-4f3a-ae2c-4f17d702096a.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 95000383 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 95000383 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
