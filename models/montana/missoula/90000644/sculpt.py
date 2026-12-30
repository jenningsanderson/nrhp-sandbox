#!/usr/bin/env python3
"""MANUAL bespoke: Apartment Building at 116 Spruce Street (90000644), Missoula.
Read Section 7 + Photos pp.1,3 (captions 2 NNE, 4 SW).
Evidence: T-shaped two-story polychrome brick veneer Queen Anne, flat roof
with side stepped roof, west-side polygonal bay, two-story front porch,
stone foundation, rusticated sandstone crown cornice over corbelled
polychrome belt course; bay windows narrow 1/1 flat arches, sandstone sills;
east front bay 30/1 windows; paneled doors with transoms; porch gently
sloping hip roof, turned posts, scrolled brackets, spindled balustrade both
floors, lattice apron; rear brick section, varied flat-arch windows, white
multi-panel rear doors, two-story rear porch, spindled posts, lattice apron,
exterior wood stair to second story (photo p.3).
Photo p.1: bay left/west full height, porch right/east ~60% of front,
3 posts across porch front, door at east end both floors, steps east.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is an 18.4x6.5m parallelogram.
Photo door-scale front width is ~10.4m (bay+porch) and plan is T-shaped
(wide front bar, narrower rear stem ~6.8m = footprint width). Model is the
evidence T (front bar 10.4 wide, stem 6.8, porches front/rear, total depth
~18m along footprint long axis, oriented to footprint axes: front ESE-WNW
facing SSW to Spruce, depth NNE). Front bar extends beyond footprint sides.
Heights: eave 7.4/cornice 7.7 by photo tall floors; ML 6.62 rejected low.
Local: u east along front (plan angle -20deg), v north/depth (70deg)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'e38122cc-4d91-4e08-a52d-74b49cd529b9','version':2,
  'outline':[[-113.9936449,46.8746748],[-113.9936547,46.8746773],[-113.9937387,46.8745215],[-113.9936579,46.8745011],[-113.9935739,46.874657],[-113.9936449,46.8746748]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder
ROOT = _REPO
REF, GERS = "90000644", "e38122cc-4d91-4e08-a52d-74b49cd529b9"
EAVE, TOP = 7.4, 7.7
A = math.radians(-20); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def seg(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c = T((u0+u1)/2,(v0+v1)/2)
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=YAW)
    def walls(u0,u1,v0,v1,h0,h1,mat="wall"):
        ref = T((u0+u1)/2,(v0+v1)/2)
        for a,b in [seg(u0,v0,u1,v0),seg(u1,v0,u1,v1),seg(u1,v1,u0,v1),seg(u0,v1,u0,v0)]:
            B.wall(a,b,h1,mat,h0,0.0,ref)
        return ref
    def roof(u0,u1,v0,v1,h):
        B.roof_slab([T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)],h)
    # --- massing: front bar + rear stem (T), stone foundations
    walls(-5.2,5.2,-7.5,-1.0,0,0.55,"trim"); refF = walls(-5.2,5.2,-7.5,-1.0,0.55,EAVE)
    walls(-3.4,3.4,-1.0,6.0,0,0.55,"trim");  refR = walls(-3.4,3.4,-1.0,6.0,0.55,7.1)
    roof(-5.0,5.0,-7.3,-1.2,EAVE-0.12); roof(-3.2,3.2,-0.8,5.8,6.98)
    # parapet + sandstone crown cornice + corbelled belt (front bar, stem lower stepped)
    for (u0,u1,v0,v1,h,ref) in [(-5.2,5.2,-7.5,-1.0,EAVE,refF),(-3.4,3.4,-1.0,6.0,7.1,refR)]:
        for a,b in [seg(u0,v0,u1,v0),seg(u1,v0,u1,v1),seg(u1,v1,u0,v1),seg(u0,v1,u0,v0)]:
            B.strip(a,b,h-0.42,h-0.18,"wall",0.14,ref)      # corbelled belt
            B.strip(a,b,h-0.18,h+0.12,"trim",0.22,ref)      # rusticated sandstone cornice
            B.strip(a,b,h+0.12,h+0.30,"trim",0.10,ref)
    # --- west polygonal bay: 3 faces projecting from front-west
    bay = [(-5.2,-7.5),(-4.7,-8.45),(-3.1,-8.45),(-2.2,-7.5)]
    for (u0,v0),(u1,v1) in zip(bay,bay[1:]):
        a,b = seg(u0,v0,u1,v1)
        B.wall(a,b,0.55,"trim",0,0,refF); B.wall(a,b,EAVE,"wall",0.55,0,refF)
        B.strip(a,b,EAVE-0.42,EAVE-0.18,"wall",0.14,refF)
        B.strip(a,b,EAVE-0.18,EAVE+0.12,"trim",0.22,refF)
        B.strip(a,b,EAVE+0.12,TOP,"trim",0.10,refF)
        for h0,h1 in [(1.05,3.35),(4.35,6.65)]:   # tall narrow 1/1, flat arch, stone sill
            B.window(a,b,0.5,0.78,h0,h1,ref=refF)
            B.rect(a,b,0.5,1.05,h1+0.05,h1+0.22,"wall",0.10,refF)  # vertical-stretcher flat arch
    roof(-4.7,-3.1,-8.4,-7.4,EAVE-0.1)
    # --- front wall behind porch (east bay): 30/1 windows + doors both floors
    f = seg(-2.2,-7.5,5.2,-7.5)
    def tf(u): return (u+2.2)/7.4
    for h0,h1 in [(1.15,3.3),(4.45,6.6)]:
        B.window(f[0],f[1],tf(0.2),1.15,h0,h1,ref=refF,mullions=2)   # 30/1 upper sash suggested
        B.rect(f[0],f[1],tf(0.2),1.15,h1-0.55,h1-0.42,"trim",0.10,refF)
        B.window(f[0],f[1],tf(2.3),0.95,h0,h1,ref=refF)
    B.door(f[0],f[1],tf(4.15),w=1.05,h0=0.62,h1=3.05,ref=refF,transom_h=0.45)
    B.door(f[0],f[1],tf(4.15),w=1.05,h0=3.92,h1=6.35,ref=refF,transom_h=0.4)
    # --- two-story front porch (east): slabs, turned posts, spindled rails, hip roof
    def balustrade(u0,v0,u1,v1,hbase):
        a,b = seg(u0,v0,u1,v1); ref = T(1.5,-4)
        B.strip(a,b,hbase+0.82,hbase+0.95,"trim",0.0,ref)
        B.strip(a,b,hbase+0.08,hbase+0.18,"trim",0.0,ref)
        L = math.hypot(u1-u0,v1-v0); n = max(4,int(L/0.19))
        for i in range(n+1):
            B.rect(a,b,i/n,0.055,hbase+0.15,hbase+0.85,"trim",0.012,ref)
    for lvl,fl in [(0,0.62),(1,3.92)]:
        box(-1.9,5.35,-9.25,-7.45,fl-0.16,fl,"trim")                    # porch floor
        for u in (-1.75,0.7,3.1,5.2):                                   # turned posts (front)
            B.column(T(u,-9.05),0.09,fl,fl+2.95,"trim",seg=10)
            box(u-0.16,u+0.16,-9.2,-8.9,fl+2.62,fl+2.95,"trim")         # bracket block
        B.column(T(5.2,-7.6),0.09,fl,fl+2.95,"trim",seg=10)
        balustrade(-1.75,-9.05,3.35,-9.05,fl)                           # front rail, gap at steps east
        balustrade(5.2,-9.05,5.2,-7.6,fl)                               # east return
        if lvl==1: balustrade(3.35,-9.05,5.2,-9.05,fl)
    # lattice apron under first porch floor
    box(-1.9,5.35,-9.24,-9.18,0.02,0.50,"accent")  # lattice apron backing
    a,b=seg(-1.9,-9.27,5.35,-9.27)
    for i in range(34):
        B.rect(a,b,(i+0.5)/34,0.06,0.04,0.48,"trim",0.01,T(1.5,-4))
    a,b = seg(-1.9,-9.2,5.35,-9.2); B.strip(a,b,0.42,0.52,"trim",0.0,T(1.5,-4))
    # gently sloping hip porch roof
    e=[T(-2.05,-9.45),T(5.5,-9.45),T(5.5,-7.35),T(-2.05,-7.35)]
    r=[T(-0.6,-8.4),T(4.1,-8.4)]
    g.quad("roof",P(e[0],7.02),P(e[1],7.02),P(r[1],7.78),P(r[0],7.78),u=4,v=1)
    g.quad("roof",P(e[2],7.02),P(e[3],7.02),P(r[0],7.78),P(r[1],7.78),u=4,v=1)
    g.triangle("roof",P(e[1],7.02),P(e[2],7.02),P(r[1],7.78))
    g.triangle("roof",P(e[3],7.02),P(e[0],7.02),P(r[0],7.78))
    a,b=seg(-2.05,-9.45,5.5,-9.45); B.strip(a,b,6.82,7.04,"trim",0.02,T(1.5,-4))  # plain fascia
    # front steps at east door
    for i in range(4):
        box(3.45,4.95,-9.95+i*0.24,-9.7+i*0.24,0,0.16+i*0.15,"trim")
    # --- side elevations: flat-arch windows both floors
    for sgn,ref in [(1,refF),(-1,refF)]:
        a,b = seg(sgn*5.2,-7.5,sgn*5.2,-1.0)
        for t in (0.3,0.68):
            for h0,h1 in [(1.15,3.25),(4.45,6.55)]:
                B.window(a,b,t,0.95,h0,h1,ref=ref)
    for sgn in (1,-1):
        a,b = seg(sgn*3.4,-1.0,sgn*3.4,6.0)
        for t in (0.22,0.5,0.78):
            for h0,h1 in [(1.15,3.15),(4.35,6.35)]:
                B.window(a,b,t,0.9,h0,h1,ref=refR)
    # --- rear: white doors, windows, two-story rear porch + exterior stair
    rface = seg(-3.4,6.0,3.4,6.0)
    for t in (0.22,0.78):
        for h0,h1 in [(1.15,3.15),(4.35,6.35)]:
            B.window(rface[0],rface[1],t,0.9,h0,h1,ref=refR)
    B.door(rface[0],rface[1],0.5,w=1.0,h0=0.55,h1=2.95,mat="trim",ref=refR,transom_h=0.4)
    B.door(rface[0],rface[1],0.5,w=1.0,h0=3.85,h1=6.25,mat="trim",ref=refR,transom_h=0.4)
    for lvl,fl in [(0,0.55),(1,3.85)]:
        box(-3.4,3.4,6.0,7.85,fl-0.16,fl,"trim")
        for u in (-3.25,-1.1,1.1,3.25):
            B.column(T(u,7.68),0.08,fl,fl+2.8,"trim",seg=10)
        balustrade(-3.25,7.68,1.7,7.68,fl)
        balustrade(-3.25,7.68,-3.25,6.1,fl)
        if lvl==1: balustrade(1.7,7.68,3.25,7.68,fl)
    box(-3.4,3.4,7.80,7.86,0.02,0.44,"accent")
    a,b=seg(-3.4,7.92,3.4,7.92)
    for i in range(30):
        B.rect(a,b,(i+0.5)/30,0.06,0.04,0.42,"trim",0.01,T(0,9))   # lattice apron rear
    # rear porch shed/hip roof (photo: broad low roof on posts)
    e=[T(-3.65,8.05),T(3.65,8.05),T(3.65,5.9),T(-3.65,5.9)]
    g.quad("roof",P(e[0],6.78),P(e[1],6.78),P(e[2],7.28),P(e[3],7.28),u=4,v=1)
    g.triangle("roof",P(e[1],6.78),P(e[2],7.28),P(T(3.65,7.0),7.0))
    g.triangle("roof",P(e[3],7.28),P(e[0],6.78),P(T(-3.65,7.0),7.0))
    # exterior stair east end of rear porch, descending north (photo p.3)
    for i in range(11):
        box(2.15,3.25,7.95+i*0.27,8.22+i*0.27,3.62-i*0.33,3.78-i*0.33,"trim")
    for i in range(6):
        box(3.18,3.26,8.0+i*0.55,8.08+i*0.55,3.7-i*0.66,4.65-i*0.66,"trim")
    a,b=seg(3.22,7.95,3.22,11.0)
    # chimney on stem roof
    box(-0.4,0.4,2.2,3.0,6.9,8.15,"wall"); box(-0.52,0.52,2.08,3.12,8.02,8.18,"trim")
    return B

def main():
    B=build(); bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Apartment Building at 116 Spruce Street","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.52,0.33,0.27,1],"roofColor":[0.34,0.32,0.30,1],"accentColor":[0.16,0.19,0.23,1],
      "eaveHeightM":EAVE,"totalHeightM":TOP,
      "heightNote":"Manual bespoke S7+Photos pp.1,3 viewed. T-plan polychrome brick, west polygonal bay, 2-story front+rear porches, sandstone cornice. Eave7.4/cornice7.7 photo tall floors (ML6.62 low). FOOTPRINT MAJOR: Overture 18.4x6.5 parallelogram vs evidence T front bar 10.4 wide/stem6.8; oriented to footprint axes. No generator/photo textures."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()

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
        _repo / "models/montana/by-gers/e38122cc-4d91-4e08-a52d-74b49cd529b9/model.gltf",
        _here.parent / "models-by-gers/e38122cc-4d91-4e08-a52d-74b49cd529b9.gltf",
        _repo / "public/models/montana/90000644.gltf",
        _here / "model.gltf",
        _here / "90000644.gltf",
        _here / "e38122cc-4d91-4e08-a52d-74b49cd529b9.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000644 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000644 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
