#!/usr/bin/env python3
"""MANUAL bespoke: Target Range Elementary School (11000526), Missoula.
Read nomination Section 7 + photos in Text PDF (pp.63-85: 1907 front,
north/west/south/east elevations, entry detail). Photos PDF = Unknown
Asset placeholder, but Text PDF contains the photo set.
Evidence: 1907 white drop-siding front-gabled two-room school 25x45ft,
projecting central north entry wing with pedimented roof (enclosed,
sidelights), sunburst stickwork + vent in gable, square bell tower on
tapered pedestal over ridge, louvered vents, pyramidal cap, lightning
rod, green asphalt shingles; paired two-over-two windows east (4 sets),
two-over-two flanking entry north; 1949 red-brick addition west 36x30ft,
two-story, hipped green roof, white frieze, six-over-six sash (4 north,
3 west + basement openings, 3+small south, rear door), brick chimney
south roof slope; 1935 bathroom addition rear-west, 1972 locker-room
addition south with shed roof + 3 hopper windows.
FOOTPRINT FLAG (MAJOR): Overture polygon 161x83m is the whole modern
school complex (incl. 1992 school east), NOT the historic building
(~18x16m with additions). Model is the historic building only, centred
on footprint centroid; true position within complex is west portion -
coordinator must reposition/flag, do not treat as footprint replacement.
Heights estimated: 1907 eave 4.1 ridge 6.9, brick eave 5.7 hip 7.5,
bell tower cap 9.6, rod 10.4. Local: u east, v north; 1907 block
u 0..7.62, v -13.72..0 (front north v=0); brick west u -10.97..0.
Wall material = red brick; white siding = trim-material overlays.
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
 {'gersId':'7dbba0c0-65ee-4615-a3b5-e0e0f9047a34','version':2,
  'outline':[[-114.0814162,46.84808],[-114.0806566,46.8480827],[-114.0806538,46.847714],[-114.0802886,46.8477153],[-114.0802908,46.8480062],[-114.0802917,46.8481152],[-114.0798272,46.8481169],[-114.0798262,46.8479837],[-114.0796575,46.8479843],[-114.0796578,46.8480208],[-114.079567,46.8480211],[-114.0795707,46.8484627],[-114.0798535,46.8484616],[-114.079852,46.8482852],[-114.0803123,46.8482833],[-114.0803137,46.8484522],[-114.0807764,46.8484504],[-114.0807756,46.8483549],[-114.0808071,46.8483548],[-114.0808064,46.848268],[-114.0809941,46.8482673],[-114.0809956,46.8484537],[-114.0813127,46.8484526],[-114.0813114,46.8482944],[-114.0816838,46.848293],[-114.0816824,46.8481121],[-114.0814165,46.848113],[-114.0814162,46.84808]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "11000526", "7dbba0c0-65ee-4615-a3b5-e0e0f9047a34"
OX,OY=-1.7,-7.0  # centre-ish offset so model sits at footprint centroid
def T(u,v): return [u-OX, v-OY]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
def build():
    pts,b=footprint(GERS); B=Builder([T(-11,2),T(8,2),T(8,-17),T(-11,-17)]); g=B.g
    def block(u0,u1,v0,v1,h,mat="wall",overlay=None):
        segs=[S(u0,v1,u1,v1),S(u1,v1,u1,v0),S(u1,v0,u0,v0),S(u0,v0,u0,v1)]
        _c=B.c; B.c=T((u0+u1)/2,(v0+v1)/2)
        for seg in segs:
            B.wall(seg[0],seg[1],h,mat)
            if overlay: B.strip(seg[0],seg[1],0.35,h,overlay,0.035)
            B.strip(seg[0],seg[1],0,0.35,"trim",0.05)
        B.c=_c
        return segs  # north, east, south, west
    def roofquad(a,bb,c,d,h0,h1,mat="roof"):
        g.quad(mat,P(T(*a),h0),P(T(*bb),h0),P(T(*c),h1),P(T(*d),h1),u=4,v=2)
    # ---- 1949 brick addition (west) ----
    bk=block(-10.97,0,-9.14,0,5.7)
    for seg in bk: B.strip(seg[0],seg[1],5.25,5.7,"trim",0.09)  # white frieze
    # hipped roof (ridge E-W)
    roofquad((-11.3,-9.47),(0.3,-9.47),(-2.2,-4.57),(-8.8,-4.57),5.7,7.5)
    roofquad((0.3,0.33),(-11.3,0.33),(-8.8,-4.57),(-2.2,-4.57),5.7,7.5)
    g.triangle("roof",P(T(0.3,-9.47),5.7),P(T(0.3,0.33),5.7),P(T(-2.2,-4.57),7.5))
    g.triangle("roof",P(T(-11.3,0.33),5.7),P(T(-11.3,-9.47),5.7),P(T(-8.8,-4.57),7.5))
    # brick windows: north 4, west 3 + basement, south 3+small+door
    for i,u in enumerate((-9.2,-6.7,-4.2,-1.7)):
        B.rect(bk[0][0],bk[0][1],(u+10.97)/10.97,1.05,2.6,4.9,mullions=1)
    for v in (-7.4,-4.57,-1.7):
        B.rect(bk[3][0],bk[3][1],1-(v+9.14)/9.14,1.05,2.6,4.9,mullions=1)
        B.rect(bk[3][0],bk[3][1],1-(v+9.14)/9.14,0.9,0.45,1.15,mat="accent",trim=False,mullions=0)
    for u in (-9.2,-6.7,-4.2):
        B.rect(bk[2][0],bk[2][1],1-(u+10.97)/10.97,1.05,2.6,4.9,mullions=1)
    B.rect(bk[2][0],bk[2][1],1-(-2.2+10.97)/10.97,0.75,3.0,4.7,mullions=1)
    B.door(bk[2][0],bk[2][1],1-(-0.9+10.97)/10.97,w=0.95,h0=0.15,h1=2.35,transom=False)
    cx,cy=T(-5.5,-7.6); B.chimney(cx,cy,6.2,8.0,w=0.75,mat="wall")
    # ---- 1907 white school (east) ----
    sc=block(0,7.62,-13.72,0,4.1,overlay="trim")
    # front gable roof, ridge N-S at u=3.81
    roofquad((-0.35,0.35),(-0.35,-14.07),(3.81,-14.07),(3.81,0.35),4.1,6.9)
    roofquad((7.97,-14.07),(7.97,0.35),(3.81,0.35),(3.81,-14.07),4.1,6.9)
    for v in (0,-13.72):
        g.triangle("trim",P(T(0,v),4.1),P(T(7.62,v),4.1),P(T(3.81,v),6.9))
    # gable vent + sunburst stickwork (north)
    B.rect(sc[0][0],sc[0][1],0.5,0.35,5.2,6.3,mat="accent",trim=False,mullions=0)
    for du in (-0.9,-0.45,0,0.45,0.9):
        B.rect(sc[0][0],sc[0][1],0.5+du/7.62,0.09,4.35,5.15,mat="accent",trim=False,mullions=0)
    # north windows flanking entry; east 4 paired sets; south gable window
    B.rect(sc[0][0],sc[0][1],0.16,1.0,1.5,3.5,mullions=1)
    B.rect(sc[0][0],sc[0][1],0.84,1.0,1.5,3.5,mullions=1)
    for v in (-2.6,-5.4,-8.2,-11.0):
        for dv in (-0.55,0.55):
            B.rect(sc[1][0],sc[1][1],1-(v+dv+13.72)/13.72,0.85,1.5,3.5,mullions=0)
    # entry wing projecting north, pedimented
    en=block(2.31,5.31,0,1.85,3.35,overlay="trim")
    roofquad((2.0,2.15),(2.0,-0.2),(3.81,-0.2),(3.81,2.15),3.35,4.35)
    roofquad((5.62,-0.2),(5.62,2.15),(3.81,2.15),(3.81,-0.2),3.35,4.35)
    g.triangle("trim",P(T(2.31,1.85),3.35),P(T(5.31,1.85),3.35),P(T(3.81,1.85),4.35))
    B.door(en[0][0],en[0][1],0.5,w=1.05,h0=0.35,h1=2.55,transom=True)
    B.rect(en[0][0],en[0][1],0.18,0.55,0.9,2.55,mullions=0)  # sidelights
    B.rect(en[0][0],en[0][1],0.82,0.55,0.9,2.55,mullions=0)
    B.steps(en[0][0],en[0][1],0.5,w=2.2,top=0.35,n=2)
    B.rect(en[1][0],en[1][1],0.5,0.8,1.4,2.7,mullions=1)
    B.rect(en[3][0],en[3][1],0.5,0.8,1.4,2.7,mullions=1)
    # bell tower on ridge near front: tapered pedestal, louvered vents, pyramid cap, rod
    for (u0,u1,v0,v1,h0,h1) in [(3.0,4.62,-4.1,-2.5,6.3,7.15),(3.16,4.46,-3.94,-2.66,7.15,8.55)]:
        for seg in [S(u0,v1,u1,v1),S(u1,v1,u1,v0),S(u1,v0,u0,v0),S(u0,v0,u0,v1)]:
            B.wall(seg[0],seg[1],h1,"trim",h0,0)
    for seg in [S(3.16,-2.66,4.46,-2.66),S(4.46,-2.66,4.46,-3.94),S(3.16,-3.94,3.16,-2.66)]:
        B.rect(seg[0],seg[1],0.5,0.8,7.45,8.35,mat="accent",trim=False,mullions=2)
    corners=[T(2.95,-4.15),T(4.67,-4.15),T(4.67,-2.45),T(2.95,-2.45)]; apex=T(3.81,-3.3)
    for i in range(4):
        g.triangle("roof",P(corners[i],8.55),P(corners[(i+1)%4],8.55),P(apex,9.6))
    g.box("accent",[apex[0],10.0,-apex[1]],[0.06,0.85,0.06])
    # 1935 bathroom addition rear-west of 1907 (south of brick)
    ba=block(-2.1,0,-13.4,-10.2,3.0,overlay="trim")
    roofquad((-2.4,-13.7),(0.2,-13.7),(-0.6,-11.8),(-1.6,-11.8),3.0,3.8)
    roofquad((0.2,-9.9),(-2.4,-9.9),(-1.6,-11.8),(-0.6,-11.8),3.0,3.8)
    for v in (-12.5,-11.1):
        B.rect(ba[3][0],ba[3][1],1-(v+13.4)/3.2,0.8,1.3,2.6,mullions=0)
    # 1972 locker room south, shed roof, 3 hopper windows
    lk=block(0.6,7.0,-16.2,-13.72,2.9,overlay="trim")
    roofquad((0.3,-16.5),(7.3,-16.5),(7.3,-13.5),(0.3,-13.5),2.9,3.45)
    for u in (1.9,3.8,5.7):
        B.rect(lk[2][0],lk[2][1],1-(u-0.6)/6.4,1.0,1.7,2.45,mullions=0)
    B.rect(lk[1][0],lk[1][1],0.5,0.85,1.3,2.6,mullions=0)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Target Range Elementary School",GERS,B,
        [0.58,0.30,0.22,1],[0.30,0.42,0.34,1],[0.16,0.20,0.24,1],
        5.7,10.4,"Manual bespoke from nomination S7+photos in Text PDF; MAJOR footprint mismatch: Overture 161x83m modern complex vs historic ~18x16m building modelled at centroid; heights estimated.",
        texture="brick")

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
        _repo / "models/montana/by-gers/7dbba0c0-65ee-4615-a3b5-e0e0f9047a34/model.gltf",
        _here.parent / "models-by-gers/7dbba0c0-65ee-4615-a3b5-e0e0f9047a34.gltf",
        _repo / "public/models/montana/11000526.gltf",
        _here / "model.gltf",
        _here / "11000526.gltf",
        _here / "7dbba0c0-65ee-4615-a3b5-e0e0f9047a34.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 11000526 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 11000526 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
