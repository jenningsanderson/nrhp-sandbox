#!/usr/bin/env python3
"""MANUAL bespoke: KPRK Radio (79001414), 1947, William Fox.
Read S7 + Photo p.1 (front looking SE). Evidence: 1-story white stucco
Moderne rectangle ~50x20ft, asymmetrical semi-circular vestibule to front
crowned 4-tiered round roof diminishing upward, miniature simulated radio
tower (tripod+bands) above, glass block vestibule + narrow corner openings,
black KPRK letters over large plate-glass windows, red bands above/below
windows + red door, steps with brick planters. Tall antenna mast behind.
Footprint parallelogram 16.5x7.7m on 27.7deg axis (front NW); text
15.2x6.1m + vestibule projection fits depth, length oversized - flagged.
Vestibule SW of centre (right in SE-looking photo), plate glass/letters NE.
Local u=NE along front, v=NW toward front."""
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
 {'gersId':'b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c','version':2,
  'outline':[[-110.5405793,45.672733],[-110.5406258,45.6727945],[-110.5408136,45.6727252],[-110.540767,45.6726637],[-110.5405793,45.672733]]},
]
footprints.use(FOOTPRINTS)
REF,GERS="79001414","b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c"
A=math.radians(27.7); EU=(math.cos(A),math.sin(A)); EV=(-math.sin(A),math.cos(A))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
H=3.9; VU=-2.6; VF=2.25  # vestibule centre u, front wall v
def build():
    pts,b=footprint(GERS); B=Builder(pts); yaw=math.atan2(-EU[1],EU[0])
    # main rectangle u -7.62..7.62, v -3.85..2.25
    poly=[(-7.62,VF),(7.62,VF),(7.62,-3.85),(-7.62,-3.85)]
    for i in range(4):
        a,bb=seg(*poly[i],*poly[(i+1)%4])
        B.wall(a,bb,H,"wall",0,0); B.strip(a,bb,H-0.22,H,"trim",0.07)
    B.g.quad("roof",P(T(-7.5,VF-0.1),H-0.06),P(T(7.5,VF-0.1),H-0.06),
             P(T(7.5,-3.75),H-0.06),P(T(-7.5,-3.75),H-0.06),u=6,v=3,normal=[0,1,0])
    # front facade
    a,bb=seg(-7.62,VF,7.62,VF)
    def at(u): return (u+7.62)/15.24
    # plate glass NE of vestibule + red bands (accent = dark red)
    B.rect(a,bb,at(3.6),5.4,1.05,2.75,mullions=4)
    B.strip(a,bb,2.82,3.02,"accent",0.08); B.strip(a,bb,0.82,1.0,"accent",0.08)
    # narrow glass-block corner openings
    for u in (7.15,0.35,-7.15):
        B.rect(a,bb,at(u),0.42,1.05,2.75,mat="trim",mullions=0)
        for h in (1.45,1.9,2.35): B.rect(a,bb,at(u),0.42,h,h+0.07,mat="accent",trim=False,mullions=0)
    # SW section small windows (right of vestibule in photo)
    for u in (-6.3,-5.2): B.rect(a,bb,at(u),0.85,1.35,2.6,mullions=1)
    # KPRK letters, black/dark-red stroke geometry over plate glass
    def stroke(u,h0,h1,w=0.16):
        B.rect(a,bb,at(u),w,h0,h1,mat="accent",trim=False,mullions=0)
    def hstroke(u,w,h):
        B.rect(a,bb,at(u),w,h,h+0.15,mat="accent",trim=False,mullions=0)
    x=5.15
    for ch in "KPRK":
        stroke(x,3.12,3.72)
        if ch=="K":
            for k in range(3):
                stroke(x-0.42+k*0.13,3.55-k*0.14,3.72-k*0.14,0.15)
                stroke(x-0.20-k*0.13,3.30-k*0.10,3.46-k*0.10,0.15)
        elif ch=="P":
            hstroke(x-0.28,0.72,3.57); hstroke(x-0.28,0.72,3.30); stroke(x-0.58,3.30,3.72)
        elif ch=="R":
            hstroke(x-0.28,0.72,3.57); hstroke(x-0.28,0.72,3.30); stroke(x-0.58,3.30,3.72)
            for k in range(3): stroke(x-0.28-k*0.14,3.22-k*0.08,3.36-k*0.08,0.15)
        x-=1.18
    # lightning bolts flanking letters (small diagonal strokes)
    for u in (0.95,6.15):
        for k in range(3): stroke(u+k*0.1,3.55-k*0.16,3.72-k*0.16,0.13)
    # semi-circular vestibule: curved glass-block wall
    R=1.75; NSEG=14
    for i in range(NSEG):
        t0=math.pi*i/NSEG; t1=math.pi*(i+1)/NSEG
        # angle from +u axis toward +v (front)
        p0=T(VU+R*math.cos(t0), VF+R*math.sin(t0)*0.92)
        p1=T(VU+R*math.cos(t1), VF+R*math.sin(t1)*0.92)
        B.wall(p0,p1,H-0.15,"wall",0,0)
        if i not in (6,7):  # glass block panels either side of door
            B.strip(p0,p1,1.05,2.85,"accent",0.05)
            B.strip(p0,p1,1.85,1.95,"trim",0.07)
    # door on front tangent + steps + brick planters
    a,bb=seg(VU-1.2,VF+1.62,VU+1.2,VF+1.62)
    B.door(a,bb,0.5,w=1.1,h0=0.35,h1=2.55,double=False,transom=False)
    B.rect(a,bb,0.5,0.7,2.65,3.15,mat="trim",mullions=2)  # glass block over door
    for i in range(3):
        c=T(VU, VF+1.95+i*0.34)
        B.g.box("trim",[c[0],0.28-i*0.09,-c[1]],[2.6,0.2,0.36],yaw=yaw)
    for du in (-1.75,1.75):
        c=T(VU+du, VF+1.55)
        B.g.box("accent",[c[0],0.45,-c[1]],[0.85,0.9,1.15],yaw=yaw)  # brick planters
    # four-tiered round roof over vestibule
    c=T(VU,VF+0.55)
    for i,(r,h) in enumerate([(2.05,3.95),(1.65,4.42),(1.28,4.89),(0.95,5.36)]):
        B.g.cylinder("roof" if i%2==0 else "trim",[c[0],h,-c[1]],r,0.30,segments=28)
        B.g.cylinder("accent",[c[0],h,-c[1]],r+0.04,0.09,segments=28)
    # miniature simulated radio tower: tripod legs + diminishing bands + spire
    for k in range(3):
        ang=2*math.pi*k/3+0.5
        lx,ly=VU+0.42*math.cos(ang),VF+0.55+0.42*math.sin(ang)
        cc=T(lx,ly); B.g.cylinder("accent",[cc[0],5.6,-cc[1]],0.035,1.7,segments=6)
    for i in range(6):
        r=0.52-i*0.07; h=5.85+i*0.42
        B.g.cylinder("accent",[c[0],h,-c[1]],r,0.07,segments=20)
    B.g.cylinder("accent",[c[0],5.6,-c[1]],0.045,2.9,segments=8)
    B.g.cone("accent",[c[0],8.45,-c[1]],0.16,0.55,segments=12)
    # tall antenna mast behind vestibule (photo), guyed pole
    cc=T(VU+0.9,VF-0.9); B.g.cylinder("accent",[cc[0],H,-cc[1]],0.035,7.6,segments=6)
    B.g.box("accent",[cc[0],10.6,-cc[1]],[0.55,0.04,0.04],yaw=yaw)
    # side + rear windows (inferred, plain)
    a,bb=seg(7.62,VF,7.62,-3.85)
    for t in (0.3,0.65): B.rect(a,bb,t,1.0,1.2,2.7,mullions=1)
    a,bb=seg(-7.62,-3.85,-7.62,VF)
    for t in (0.35,0.7): B.rect(a,bb,t,1.0,1.2,2.7,mullions=1)
    a,bb=seg(7.62,-3.85,-7.62,-3.85)
    for t in (0.2,0.45,0.7,0.88): B.rect(a,bb,t,1.2,1.2,2.7,mullions=1)
    B.door(a,bb,0.58,w=1.0,h0=0.12,h1=2.35,double=False,transom=False)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"KPRK Radio",GERS,B,[0.96,0.95,0.92,1],[0.78,0.77,0.74,1],
      [0.42,0.14,0.12,1],H,11.5,
      "Manual bespoke S7+Photo p.1. White stucco Moderne 15.2x6.1m text, parapet 3.9m, semicircular glass-block vestibule SW of centre, 4-tier round roof, miniature tower/spire 9.0m, antenna mast 11.5m, KPRK letters, plate glass, red bands/door. Footprint 16.5m long oversized vs 50ft text (flagged). No generator/textures.",
      texture="stucco")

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
        _repo / "models/montana/by-gers/b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c/model.gltf",
        _here.parent / "models-by-gers/b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c.gltf",
        _repo / "public/models/montana/79001414.gltf",
        _here / "model.gltf",
        _here / "79001414.gltf",
        _here / "b6f5a64a-d0a2-474a-8dd6-8f5fb0876c2c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001414 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001414 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
