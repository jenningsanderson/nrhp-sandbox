#!/usr/bin/env python3
"""MANUAL bespoke: Masonic Lodge (90000649), Missoula, Beaux Arts.
Read S7 + Photos pp.1,3,5 (captions 2,4,6).
Evidence: three-story brick+terra cotta, seven front 2nd/3rd-story bays
separated by brick pilasters, elaborate crested terra cotta cornice w/
scrolled brackets extending ~4ft down pilasters, globe finials atop cornice,
double dentilation, frieze relief panels + central Masonic shield (modeled
as shield disc, NO lettering), end bays project ~1ft w/ two-story arched
window insets (3rd arched fanlight, 2nd double-hung), central 3rd windows
ribbon triple double-hung w/ narrow sides, 2nd central glass-block infill,
terra cotta belt course, storefront metal plate glass + recessed entries,
flat canopy on rods, granite panels, west tripart windows, rear chimney +
1/1 and 9/1 windows, glass-block 2nd rear. Photos: p.3 NNE front elevation
7 bays, canopy; p.1 E oblique west blank side wall deep; p.5 SSW rear w/
fire escape (modeled simplified), chimney.
Footprint: polygon front edge 25.4m = Broadway (south) facade, depth ~38m
NE in L/stepped plan; massing follows polygon. Height Overture 16.03m to
cornice top (3 tall stories; stories-vs-height conflict noted in manifest,
Overture kept). Local u=ESE along front, v=NNE depth; origin SW front corner
(-19.8,-12.3). Polygon local (verified by transform print): front 25.4m, depth 38.3m,
small NW notch."""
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
 {'gersId':'630ae6af-d882-425b-a721-b68bba4a3d8a','version':2,
  'outline':[[-113.9930417,46.872079],[-113.9931078,46.8719747],[-113.9928012,46.8718838],[-113.9927371,46.8719849],[-113.9926,46.8722016],[-113.9928999,46.8722901],[-113.992976,46.8721701],[-113.9929462,46.8721613],[-113.9930052,46.8720682],[-113.9930417,46.872079]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000649", "630ae6af-d882-425b-a721-b68bba4a3d8a"
EU=(0.920,-0.391); EV=(0.391,0.920); ORG=(-19.8,-12.3)
def T(u,v): return [ORG[0]+u*EU[0]+v*EV[0], ORG[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
EAVE, TOTAL = 14.7, 16.03
POLY=[(0,0),(25.4,0),(25.8,38.2),(0.9,38.3),(0.8,23.8),(3.3,23.8),(3.2,12.6),(0.1,12.6)]  # verified vs footprint local print
def build():
    pts,b = footprint(GERS); B = Builder(pts); g = B.g
    # verify local polygon vs footprint (print only)
    print("footprint local", [[round((p[0]-ORG[0])*EU[0]+(p[1]-ORG[1])*EU[1],1),
                               round((p[0]-ORG[0])*EV[0]+(p[1]-ORG[1])*EV[1],1)] for p in pts])
    n=len(POLY)
    for i in range(n):
        a,bb=POLY[i],POLY[(i+1)%n]; seg=S(a[0],a[1],bb[0],bb[1])
        B.wall(seg[0],seg[1],EAVE,"wall"); B.strip(seg[0],seg[1],0,0.6,"trim",0.06)
    # flat asphalt roof slab over polygon (fan from interior point)
    c=T(13,19)
    for i in range(n):
        a,bb=POLY[i],POLY[(i+1)%n]
        g.triangle("roof",P(c,EAVE-0.15),P(T(a[0],a[1]),EAVE-0.15),P(T(bb[0],bb[1]),EAVE-0.15),normal=[0,1,0])
    front=S(0,0,25.4,0)
    def at(u): return u/25.4
    # belt course + cornice stack (terra cotta trim), dentils, frieze
    B.strip(front[0],front[1],5.15,5.65,"trim",0.22)
    B.strip(front[0],front[1],13.15,13.55,"trim",0.30)   # frieze band
    B.strip(front[0],front[1],13.95,14.25,"trim",0.42)   # dentil course bed
    B.strip(front[0],front[1],14.25,15.15,"trim",0.55)   # crested cornice
    B.strip(front[0],front[1],15.15,15.45,"trim",0.38)
    for i in range(56):
        B.rect(front[0],front[1],(i+0.5)/56,0.20,13.62,13.95,mat="trim",trim=False,mullions=0)
    # globe finials along cornice top
    for i in range(8):
        u=1.6+i*3.17; c=T(u,-0.45); B.column(c[0],c[1],15.45,15.75,r=0.09,mat="trim",square=True)
        g.box("trim",[c[0],15.95,-c[1]],[0.42,0.42,0.42],yaw=math.atan2(-EU[1],EU[0]))
    # pilasters between 7 bays + scrolled brackets under cornice
    bay_u=[1.85+i*3.62 for i in range(7)]
    for u in [0.35]+[1.85+i*3.62+1.81 for i in range(6)]+[25.05]:
        B.rect(front[0],front[1],at(u),0.72,5.65,13.15,mat="wall",trim=False,mullions=0)
        B.rect(front[0],front[1],at(u),0.95,12.55,13.15,mat="trim",trim=False,mullions=0)  # capital/bracket
        B.rect(front[0],front[1],at(u),0.55,11.95,12.55,mat="trim",trim=False,mullions=0)  # bracket drop ~4ft zone
    # central Masonic shield in frieze (disc, no lettering)
    B.disc(front[0],front[1],0.5,0.95,13.35,mat="accent",off=0.42)
    B.disc(front[0],front[1],0.5,0.55,13.35,mat="trim",off=0.46)
    # upper windows: end bays arched 2-story insets; central ribbon triples
    for idx,u in enumerate(bay_u):
        if idx in (0,6):
            B.arch(front[0],front[1],at(u),1.85,6.1,12.75)
            B.rect(front[0],front[1],at(u),1.85,9.35,9.6,mat="trim",trim=False,mullions=0)
        else:
            # 3rd ribbon triple
            for du in (-0.95,0,0.95):
                B.rect(front[0],front[1],at(u+du),0.82,10.15,12.55,mullions=0)
            B.rect(front[0],front[1],at(u),2.9,12.55,12.9,mat="trim",trim=False,mullions=3)
            # 2nd glass-block infill (pale trim panel w/ grid mullions)
            B.rect(front[0],front[1],at(u),2.55,6.35,9.15,mat="trim",mullions=0)
            for gh in (7.05,7.75,8.45):
                B.rect(front[0],front[1],at(u),2.55,gh,gh+0.06,mat="accent",trim=False,mullions=0)
            for gdu in (-0.85,0,0.85):
                B.rect(front[0],front[1],at(u+gdu),0.06,6.35,9.15,mat="accent",trim=False,mullions=0)
    # storefront: plate glass bays, recessed entries, granite panels, canopy
    for idx,u in enumerate(bay_u):
        if idx in (1,5):
            B.door(front[0],front[1],at(u),w=1.7,h0=0.15,h1=3.4,double=True,transom=True)
        elif idx==3:
            B.door(front[0],front[1],at(u),w=1.4,h0=0.15,h1=3.4,double=False,transom=True)
        else:
            B.rect(front[0],front[1],at(u),2.9,0.75,4.35,mullions=2)
            B.strip(S(u-1.55,0,u+1.55,0)[0],S(u-1.55,0,u+1.55,0)[1],0.15,0.75,"trim",0.10)
    # flat canopy slab on rods over storefront
    g.quad("roof",P(T(-0.4,-2.3),4.85),P(T(25.8,-2.3),4.85),P(T(25.8,0.1),5.05),P(T(-0.4,0.1),5.05),u=6,v=1,normal=[0,1,0])
    g.quad("trim",P(T(-0.4,-2.3),4.55),P(T(25.8,-2.3),4.55),P(T(25.8,-2.3),4.85),P(T(-0.4,-2.3),4.85),u=6,v=1)
    for u in (2,8,12.7,17.5,23.5):  # canopy tie rods to facade (not ground posts)
        seg=S(u,-2.25,u,0); B.strip(seg[0],seg[1],5.0,5.08,"accent",0.0)
    # west side (u=0..2.5 step): tripart upper windows, some bricked street level
    west=S(0.1,12.6,0,0)
    for t in (0.28,0.55,0.82):
        for du in (-0.0,):
            B.rect(west[0],west[1],t,1.5,10.2,12.6,mullions=2)
            B.rect(west[0],west[1],t,1.5,6.4,9.2,mullions=2)
    B.rect(west[0],west[1],0.4,1.4,1.0,3.6,mullions=1)
    B.door(west[0],west[1],0.78,w=1.1,h0=0.15,h1=3.1,transom=True)
    # east side plain brick, sparse windows
    east=S(25.4,0,25.8,38.2)
    for t in (0.25,0.55,0.85):
        B.rect(east[0],east[1],t,1.1,10.2,12.5,mullions=0)
        B.rect(east[0],east[1],t,1.1,6.4,9.1,mullions=0)
    # rear (v=37): chimney, windows, glass-block 2nd, fire escape simplified
    rear=S(25.8,38.2,0.9,38.3)
    for i,t in enumerate((0.15,0.32,0.5,0.68,0.85)):
        B.rect(rear[0],rear[1],t,1.15,10.3,12.6,mullions=0)
        B.rect(rear[0],rear[1],t,1.5,6.4,9.2,mat="trim" if i<4 else "accent",mullions=2)
        B.rect(rear[0],rear[1],t,1.1,1.2,3.8,mullions=0)
    B.door(rear[0],rear[1],0.5,w=1.2,h0=0.15,h1=3.2,transom=False)
    c=T(13.2,37.3); g.box("wall",[c[0],15.6,-c[1]],[1.1,3.4,1.1],yaw=math.atan2(-EU[1],EU[0]))
    # fire escape platforms + diagonal stair (accent iron) on rear
    for h in (5.9,9.9):
        a,bb=T(6,38.9),T(20,38.9)
        g.quad("accent",P(T(6,38.35),h),P(T(20,38.35),h),P(T(20,39.25),h),P(T(6,39.25),h),u=4,v=1,normal=[0,1,0])
        seg=S(6,39.25,20,39.25); B.strip(seg[0],seg[1],h+0.85,h+0.95,"accent",0.02)
    for i in range(10):
        c=T(8+i*0.85,38.8); g.box("accent",[c[0],6.3+i*0.38,-c[1]],[0.9,0.09,0.8],yaw=math.atan2(-EU[1],EU[0]))
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Masonic Lodge",GERS,B,[0.52,0.34,0.27,1],[0.30,0.29,0.28,1],[0.16,0.20,0.24,1],EAVE,TOTAL,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Beaux Arts 7-bay Broadway facade, pilasters, crested terra-cotta cornice+dentils+globe finials, shield disc no lettering, arched end bays, ribbon triples, glass-block 2nd, belt course, plate-glass storefront+canopy, west tripart, rear chimney/fire escape. Polygon massing followed; Overture height 16.03 kept. No generator, no photo textures.",texture="brick")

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
        _repo / "models/montana/by-gers/630ae6af-d882-425b-a721-b68bba4a3d8a/model.gltf",
        _here.parent / "models-by-gers/630ae6af-d882-425b-a721-b68bba4a3d8a.gltf",
        _repo / "public/models/montana/90000649.gltf",
        _here / "model.gltf",
        _here / "90000649.gltf",
        _here / "630ae6af-d882-425b-a721-b68bba4a3d8a.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000649 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000649 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
