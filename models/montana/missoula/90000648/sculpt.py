#!/usr/bin/env python3
"""MANUAL bespoke: Independent Telephone Company Building (90000648),
Missoula. From nomination Section 7 + Photos pp.1,3 viewed (captions pp.2,4:
front facing SSW, rear NNE -- downtown rotated grid).
Evidence: 1911 rectangular two-story, three front bays, glazed (white
enameled) brick + terra cotta front, flat roof with centered terra cotta
gabled pediment (dentilation in tympanum, medallion), frieze band
'INDEPENDENT TELEPHONE', glazed-brick pilasters Corinthian terra cotta
capitals, double-hung 2nd-story + fixed street-level windows, centered
arched doorway terra cotta hood + fanlite + sidelights, garland terra cotta
panels between floors, canvas awnings over door + all facade windows,
terra cotta sills, concrete foundation granite facing; east side stretcher
red brick modern metal windows maroon awnings sandstone sills; rear red
brick two large windows each floor, wood-frame fire escape, basement doors
(photo p.3). Front sculpted in trim (cream terra cotta/glazed brick) over
red-brick wall material used on sides/rear.
FOOTPRINT MAJOR MISMATCH: OSM relation polygon 54.9x50.5m merges block;
evidence form 10.5m wide x 19m deep on rotated grid (front edge direction
-22deg, facing SSW) anchored with front plane on polygon SE street edge
midpoint; exact segment along street uncertain, rest of polygon empty.
ML height 13.48m rejected; parapet 9.2m/pediment 10.6m by photo proportion.
Local s=along front (NE+), d=into building (NNE); glTF [x,h,-y]."""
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'d9cbee4d-bf70-48ab-825d-a89ac5b52f12','version':3,
  'outline':[[-113.9933414,46.8702265],[-113.9929054,46.8701053],[-113.9928094,46.8702642],[-113.9927179,46.8702424],[-113.9926205,46.8704113],[-113.9931437,46.8705623],[-113.9933414,46.8702265]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "90000648", "d9cbee4d-bf70-48ab-825d-a89ac5b52f12"
PARAPET, PEDIMENT = 9.2, 10.6
# front-plane centre on SE street edge of merged polygon; u NE, v NNE(inward)
ORG=(-9.73,-18.51); U=(0.927,-0.375); V=(0.375,0.927); YAW=math.atan2(0.375,0.927)

def T(s,d): return [ORG[0]+U[0]*s+V[0]*d, ORG[1]+U[1]*s+V[1]*d]

def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    W,D=5.25,19.0
    ref=T(0,D/2)
    front=(T(-W,0),T(W,0)); rear=(T(W,D),T(-W,D))
    east=(T(W,0),T(W,D)); west=(T(-W,D),T(-W,0))
    def seg(s0,d0,s1,d1): return T(s0,d0),T(s1,d1)
    def awning(s,w,h):
        # sloped canvas awning proud of front (d<0), accent material
        a,b=T(s-w/2,-0.05),T(s+w/2,-0.05); c,dd=T(s+w/2,-1.05),T(s-w/2,-1.05)
        g.quad("accent",P(a,h),P(b,h),P(c,h-0.62),P(dd,h-0.62),u=2,v=1)
        g.triangle("accent",P(a,h),P(dd,h-0.62),P(T(s-w/2,-0.05),h-0.62))
        g.triangle("accent",P(b,h-0.62),P(c,h-0.62),P(b,h))
    def box_sd(mat,s,d,hc,size):
        p=T(s,d); g.box(mat,[p[0],hc,-p[1]],size,yaw=YAW)

    for a,b in (front,east,rear,west):
        B.wall(a,b,1.0,"roof",0,0.0,ref)        # concrete/granite base
        B.wall(a,b,PARAPET,"wall",1.0,0.0,ref)  # red brick sides/rear
    B.roof_slab([T(-W,0),T(W,0),T(W,D),T(-W,D)],8.85,"roof",inset=0.02)
    # glazed-brick/terra-cotta front skin over red brick
    B.wall(front[0],front[1],8.75,"trim",1.0,0.06,ref)
    B.strip(front[0],front[1],1.0,1.28,"trim",0.14,ref)
    # pilasters with Corinthian capitals (4) + bases
    for s in (-4.62,-1.56,1.56,4.62):
        t=(s+W)/(2*W)
        B.pilaster(front[0],front[1],t,0.62,1.28,7.75,mat="trim",off=0.20,ref=ref)
        box_sd("trim",s,-0.30,7.82,[1.05,0.55,0.42])   # capital block
        box_sd("trim",s,-0.24,7.62,[0.80,0.22,0.30])
    # entablature: frieze band with lettering blocks, dentils, cornice
    B.strip(front[0],front[1],7.95,8.62,"trim",0.22,ref)
    for i in range(21):  # 'INDEPENDENT TELEPHONE' suggested, not literal text
        s=-4.35+i*0.435
        if i in (10,): continue
        box_sd("accent",s,-0.26,8.28,[0.26,0.40,0.06])
    for s in (-4.95,4.95):
        B.disc(front[0],front[1],(s+W)/(2*W),0.55,8.28,"trim",0.26,seg=14)
    B.dentils(front[0],front[1],8.62,ref=ref,spacing=0.34)
    B.strip(front[0],front[1],8.84,9.02,"trim",0.30,ref)
    # centered gabled pediment + tympanum medallion + finial
    g.triangle("trim",P(T(-W-0.15,-0.28),9.02),P(T(W+0.15,-0.28),9.02),P(T(0,-0.28),PEDIMENT))
    g.triangle("trim",P(T(-W+0.55,-0.34),9.12),P(T(W-0.55,-0.34),9.12),P(T(0,-0.34),PEDIMENT-0.38))
    B.disc(front[0],front[1],0.5,0.85,9.62,"trim",0.38,seg=16)
    B.disc(front[0],front[1],0.5,0.55,9.62,"accent",0.42,seg=16)
    box_sd("trim",0,-0.28,PEDIMENT+0.18,[0.34,0.42,0.34])
    # parapet coping sides/rear
    for a,b in (east,rear,west):
        B.strip(a,b,PARAPET-0.18,PARAPET,"trim",0.08,ref)

    # three bays: upper double-hung + awnings; garland panels between floors
    for s in (-3.1,0,3.1):
        t=(s+W)/(2*W)
        B.window(front[0],front[1],t,1.7,5.15,7.6,mullions=1,ref=ref)
        awning(s,2.05,7.78)
    for s in (-3.1,3.1):
        t=(s+W)/(2*W)
        B.rect(front[0],front[1],t,1.85,3.95,4.72,"trim",0.16,ref)   # garland panel
        B.rect(front[0],front[1],t,1.55,4.08,4.59,"wall",0.19,ref)
        B.disc(front[0],front[1],t,0.42,4.33,"trim",0.22,seg=12)
        B.window(front[0],front[1],t,1.8,1.25,3.55,mullions=1,ref=ref)
        awning(s,2.15,3.95)
    # centered arched doorway, fanlite, sidelights, flat hood, big awning
    B.arch(front[0],front[1],0.5,1.9,0.25,3.95,mat="accent",ref=ref,mullion=True)
    B.disc(front[0],front[1],0.5,1.0,3.5,"accent",0.12,seg=14)       # fanlite
    for s in (-1.32,1.32):
        B.window(front[0],front[1],(s+W)/(2*W),0.55,0.4,3.3,ref=ref)  # sidelights
    box_sd("trim",0,-0.42,4.18,[2.9,0.20,0.85])                       # terra cotta hood
    awning(0,2.7,4.85)
    B.steps(front[0],front[1],0.5,w=2.4,top=0.25,nsteps=2,ref=ref)

    # east side: red brick, metal windows + maroon awnings (accent)
    for d in (3.2,7.6,12.0,16.2):
        t=d/D
        B.window(east[0],east[1],t,1.5,5.3,7.4,mullions=1,ref=ref)
        B.window(east[0],east[1],t,1.5,1.6,3.7,mullions=1,ref=ref)
        box_sd("accent",W+0.45,d,7.62,[0.9,0.14,1.85])
        box_sd("accent",W+0.45,d,3.92,[0.9,0.14,1.85])
    # west party wall: blank (taller neighbour in photo), 2 small rear windows
    for d in (13.5,16.5):
        B.window(west[0],west[1],1-d/D,1.0,5.4,7.1,ref=ref)
    # rear: two large windows each floor, centre upper door to fire escape
    for t in (0.24,0.76):
        B.window(rear[0],rear[1],t,2.5,5.2,7.7,mullions=1,ref=ref)
        B.window(rear[0],rear[1],t,2.5,1.5,4.0,mullions=1,ref=ref)
    B.door(rear[0],rear[1],0.5,w=1.05,h0=4.55,h1=6.9,ref=ref)
    B.door(rear[0],rear[1],0.30,w=1.9,h0=0.05,h1=1.15,ref=ref)  # basement doors
    # fire escape: platform, rails, stair flight down westward, supports
    box_sd("accent",0,D+0.85,4.5,[3.4,0.14,1.7])
    for i in range(9):
        box_sd("accent",-1.6+i*0.4,D+1.62,5.05,[0.06,1.0,0.06])
    box_sd("accent",0,D+1.62,5.58,[3.4,0.08,0.08])
    for i in range(9):
        box_sd("accent",-1.9-i*0.34,D+0.85,4.25-i*0.46,[0.42,0.10,1.35])
    for s in (-1.55,1.55):
        box_sd("accent",s,D+1.55,2.25,[0.12,4.5,0.12])
    box_sd("accent",0,D+1.55,0.35,[3.4,0.12,0.12])
    return B

def main():
    B=build()
    bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Independent Telephone Company Building",
      "nrhpRef":REF,"buildingId":GERS,"photoTitle":"",
      "photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.52,0.27,0.20,1],"roofColor":[0.32,0.30,0.28,1],
      "accentColor":[0.23,0.16,0.17,1],"eaveHeightM":PARAPET,"totalHeightM":PEDIMENT+0.4,
      "heightNote":"Manual model S7+photos pp.1,3; parapet 9.2m/pediment 10.6m by photo, ML 13.48m rejected. MAJOR: OSM polygon 55x50m merges block; 10.5x19m evidence form on SE street edge, segment uncertain."}
    print(bm.write_gltf(model,B.g,b""))

if __name__=="__main__":
    main()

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
        _repo / "models/montana/by-gers/d9cbee4d-bf70-48ab-825d-a89ac5b52f12/model.gltf",
        _here.parent / "models-by-gers/d9cbee4d-bf70-48ab-825d-a89ac5b52f12.gltf",
        _repo / "public/models/montana/90000648.gltf",
        _here / "model.gltf",
        _here / "90000648.gltf",
        _here / "d9cbee4d-bf70-48ab-825d-a89ac5b52f12.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000648 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000648 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
