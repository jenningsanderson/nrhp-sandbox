#!/usr/bin/env python3
"""MANUAL bespoke: Doncaster Round Barn (15000150), c.1882, Twin Bridges.
Read S7 + nomination photos embedded in Text PDF pp.52-61 (Photos PDF is
NPS not-digitized placeholder). Evidence: 3-storey round wood frame, red
board-and-batten (photos), white trim, diameters ground 95.5ft / second
73.8ft / third 29.6ft; ground+second multi-shed (faceted conical) asphalt
roofs, third conical roof + wood windmill platform/base (12ft base, photos
show small finial-like remnant); east primary + west secondary gable-roof
entry vestibules, east with diagonal stickwork, plaques, double ledger
doors with round-top 6-light windows; 20 ground windows + 20 stall doors
alternating, 8 second windows, 4 third windows at cardinal points; 2/2 sash
upper, 4-light casement ground, scroll lintels/sills (white trim), modillions
at eaves, 2 iron smokestacks flanking east vestibule, concrete pier foundation.
FOOTPRINT FLAG: Overture ML polygon is a 23.8x27.6m rectangle vs nominated
29.1m diameter circle; evidence circle centred on footprint centroid,
east vestibule to Riverside Dr. Heights by photo proportion: ground eave
3.6m, second eave 7.6m, third eave 11.2m, cone apex 13.0m, windmill base
to 14.6m (manifest area-default 5.0m rejected - 3 storeys).
Local: x east, y north. 40 facets ground (door/window per facet pair).
"""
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
 {'gersId':'becc98d9-4833-446c-b2ee-eca12b0113e0','version':4,
  'outline':[[-112.313898,45.570017],[-112.313601,45.570012],[-112.313592,45.570257],[-112.31389,45.570262],[-112.313898,45.570017]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "15000150", "becc98d9-4833-446c-b2ee-eca12b0113e0"
def build():
    pts,b=footprint(GERS); B=Builder(pts); g=B.g
    B.c=(0,0)
    N=40
    def ring(r,phase=0.0):
        return [[r*math.cos(phase+2*math.pi*i/N), r*math.sin(phase+2*math.pi*i/N)] for i in range(N)]
    def tier(r,h0,h1,mat="wall"):
        p=ring(r)
        for i in range(N):
            B.wall(p[i],p[(i+1)%N],h1,mat,h0,0)
        return p
    def shed(r0,h0,r1,h1):
        a,bb=ring(r0),ring(r1)
        for i in range(N):
            B.roof_quad("roof",(a[i],h0),(a[(i+1)%N],h0),(bb[(i+1)%N],h1),(bb[i],h1))
    def eave_band(r,h):
        p=ring(r+0.14)
        for i in range(N):
            B.strip(p[i],p[(i+1)%N],h-0.20,h,"trim",0)
            # modillion per facet
            B.rect(p[i],p[(i+1)%N],0.5,0.22,h-0.42,h-0.20,mat="trim",trim=False,mullions=0)
    # ground tier r14.55 h0-3.4, shed to second r11.25 base4.35 wall to7.0,
    # shed to third r4.51 base7.95 wall to10.3, cone to12.0
    tier(14.55,0,3.6); eave_band(14.55,3.6); shed(14.75,3.58,11.25,4.95)
    tier(11.25,4.9,7.6); eave_band(11.25,7.6); shed(11.45,7.58,4.51,8.75)
    tier(4.51,8.7,11.2); eave_band(4.51,11.2)
    # conical roof
    p=ring(4.72)
    for i in range(N):
        g.triangle("roof",P(p[i],11.18),P(p[(i+1)%N],11.18),[0,13.0,0])
    # windmill platform/base remnant (white finial in photos)
    g.cylinder("trim",[0,12.85,0],0.55,0.35,segments=12)
    g.cone("trim",[0,13.15,0],0.42,1.45,segments=12)
    # ground: 20 doors + 20 windows alternating (skip east/west vestibule facets)
    gp=ring(14.55)
    for i in range(N):
        ang=math.degrees(2*math.pi*(i+0.5)/N)%360
        if min(abs(ang-0),abs(ang-360),abs(ang-180))<10: continue
        a,c=gp[i],gp[(i+1)%N]
        if i%2==0:
            B.door(a,c,0.5,w=1.15,h0=0.12,h1=2.55,transom=False)
        else:
            B.rect(a,c,0.5,0.95,1.25,2.45,mullions=1)
    # second: 8 windows; third: 4 cardinal windows
    sp=ring(11.25)
    for k in range(8):
        i=int(k*N/8+2)%N
        B.rect(sp[i],sp[(i+1)%N],0.5,0.95,5.7,7.1,mullions=0)
    tp=ring(4.51)
    for k in range(4):
        i=int(k*N/4)%N
        # facet centred near cardinal: use segment i-? offset half facet approx
        B.rect(tp[i],tp[(i+1)%N],0.5,0.85,9.5,10.85,mullions=0)
    # vestibules east/west: gable projection from circle
    def vestibule(sgn,east=True):
        x0,x1=(13.2,15.35) if sgn>0 else (-15.35,-13.2)
        # side walls + front wall
        for seg in [([x0,-2.6],[x1,-2.6]),([x1,2.6],[x0,2.6])]:
            B.wall(seg[0],seg[1],3.9,"wall",0,0)
        front=([x1,-2.6],[x1,2.6]) if sgn>0 else ([x1,2.6],[x1,-2.6])
        B.wall(front[0],front[1],3.9,"wall",0,0)
        B.strip(front[0],front[1],0,0.35,"trim",0.05)
        # gable roof ridge E-W
        B.gable(min(x0,x1),max(x0,x1),-2.6,2.6,3.9,6.05,axis="x",over=0.32,gable_mat="wall")
        # double ledger doors with X brace hint (trim diagonals as thin rects)
        B.door(front[0],front[1],0.5,w=2.5,h0=0.12,h1=2.85,double=True,transom=False)
        for t in (0.30,0.70):
            B.rect(front[0],front[1],t,0.62,1.95,2.62,mullions=1)  # round-top door lights approx
        # gable windows + plaque + stickwork trim
        for t in (0.32,0.68):
            B.arch(front[0],front[1],t,0.62,4.3,5.35)
        B.rect(front[0],front[1],0.5,0.9,4.95,5.6,mat="trim",trim=False,mullions=0)
        B.strip(front[0],front[1],3.8,4.05,"trim",0.10)
        for t in (0.08,0.92):
            B.rect(front[0],front[1],t,0.22,0.2,3.85,mat="trim",trim=False,mullions=0)
        if not east:
            B.rect(front[0],front[1],0.5,1.6,2.95,3.30,mullions=2)  # 4-light transom
    vestibule(1,True); vestibule(-1,False)
    # two iron smokestacks flanking east vestibule
    for y in (-4.6,4.6):
        x=math.sqrt(max(0,14.55**2-y**2))-0.4
        g.cylinder("accent",[x,0,-y],0.17,6.1,segments=10)
        g.cylinder("accent",[x,6.1,-y],0.24,0.35,segments=10)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Doncaster Round Barn",GERS,B,
      [0.62,0.18,0.14,1],[0.45,0.43,0.40,1],[0.22,0.20,0.18,1],3.6,14.6,
      "Manual bespoke from S7 + Text-PDF photos pp.52-61 (Photos PDF not-digitized placeholder). Red board-and-batten 3-tier round barn, diameters 29.1/22.5/9.0m per nomination, faceted shed roofs, conical top + windmill base, E/W gable vestibules, 20 stall doors+20 ground windows, 8 second + 4 third windows, white trim/modillions, 2 iron stacks east. Ground eave 3.6m, total 14.6m by photo proportion (area-default 5.0m rejected). FOOTPRINT: ML rectangle 23.8x27.6m vs 29.1m circle; evidence circle centred on centroid. No generator, no photo textures.",
      texture="clapboard")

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
        _repo / "models/montana/by-gers/becc98d9-4833-446c-b2ee-eca12b0113e0/model.gltf",
        _here.parent / "models-by-gers/becc98d9-4833-446c-b2ee-eca12b0113e0.gltf",
        _repo / "public/models/montana/15000150.gltf",
        _here / "model.gltf",
        _here / "15000150.gltf",
        _here / "becc98d9-4833-446c-b2ee-eca12b0113e0.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 15000150 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 15000150 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
