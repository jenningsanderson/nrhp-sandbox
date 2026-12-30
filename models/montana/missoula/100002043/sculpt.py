#!/usr/bin/env python3
"""MANUAL bespoke: West Fork Butte Lookout (100002043), 1934 L-4.
Read S7 text; Photos PDF fetch returned NPS 'Unknown Asset' PNG (no photo),
so TEXT-ONLY, labeled. Evidence: 14x14 ft ground-built (not tower) wood
frame, pyramidal cedar-shingle roof, mortared stone foundation, drop siding
lower walls, north door at west end (4 lights/2 panels), ribbon of four
9-light windows east of door, five 9-light sashes on other three walls,
exterior shutters covering W+N windows and 3 of 5 E windows, guy wires from
four roof corners, stainless stovepipe above west roof slope. Shed/toilet/
telephone poles are separate resources, NOT modeled.
Footprint 5.17x5.05m oversizes the stated 4.27m square (~eaves); model uses
14 ft evidence dimension, centered. Heights estimated from L-4 type/photo-
less text: eave 2.95m, peak 4.60m. Color unsourced (B&W/no photo): weathered
pale siding is inference, flagged."""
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
 {'gersId':'799f906d-34c9-4b81-88a6-b41810d67adc','version':1,
  'outline':[[-114.4157826,46.7357326],[-114.4157832,46.7357779],[-114.4158504,46.7357774],[-114.4158497,46.7357322],[-114.4157826,46.7357326]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002043", "799f906d-34c9-4b81-88a6-b41810d67adc"
H=2.135; EAVE=2.95; TOP=4.60
def beam(B,a,b,r=0.025,mat="accent"):
    # thin square prism a->b in plan+height coords [x,y,h]
    import numpy as np
    a=np.array(a,float); b=np.array(b,float); d=b-a; d/=np.linalg.norm(d)
    u=np.cross(d,[0,0,1]);
    if np.linalg.norm(u)<.1: u=np.cross(d,[0,1,0])
    u/=np.linalg.norm(u); v=np.cross(d,u)
    cs=[a+u*r+v*r,a-u*r+v*r,a-u*r-v*r,a+u*r-v*r]
    ds=[b+u*r+v*r,b-u*r+v*r,b-u*r-v*r,b+u*r-v*r]
    for i in range(4):
        j=(i+1)%4
        B.g.quad(mat,P([cs[i][0],cs[i][1]],cs[i][2]),P([cs[j][0],cs[j][1]],cs[j][2]),
                 P([ds[j][0],ds[j][1]],ds[j][2]),P([ds[i][0],ds[i][1]],ds[i][2]))
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    faces={"north":([-H,H],[H,H]),"east":([H,H],[H,-H]),"south":([H,-H],[-H,-H]),"west":([-H,-H],[-H,H])}
    # mortared stone foundation, slightly proud
    B.box("trim",-H-.12,H+.12,-H-.12,H+.12,0,0.45)
    for name,(a,b) in faces.items():
        B.wall(a,b,EAVE,"wall",0.35,0)
        B.strip(a,b,0.35,1.08,"wall",0.03)          # drop-siding lower wall
        B.strip(a,b,2.68,EAVE,"trim",0.05)          # header/frieze above ribbon
        B.strip(a,b,1.02,1.14,"trim",0.06)          # sill band
        for t in (0.02,0.98):                        # corner boards
            B.rect(a,b,t,0.16,0.4,2.9,mat="trim",trim=False,mullions=0)
    def sash(a,b,t,shutter=False):
        B.rect(a,b,t,0.68,1.18,2.62,mullions=2)     # 9-light: 3 cols x 3 rows w/ bars
        for h in (1.66,2.14):
            B.rect(a,b,t,0.68,h-0.03,h+0.03,mat="trim",trim=False,mullions=0)
        if shutter:  # original exterior shutter closed over sash
            B.poly(a,b,t,0.76,[(-.5,1.12),(.5,1.12),(.5,2.68),(-.5,2.68)],"roof",0.12)
            for h in (1.45,1.9,2.35):
                B.poly(a,b,t,0.76,[(-.5,h-0.025),(.5,h-0.025),(.5,h+0.025),(-.5,h+0.025)],"trim",0.135)
    # north: door west end + four sashes east of it, all shuttered
    a,b=faces["north"]; B.door(a,b,0.17,w=0.92,h0=0.42,h1=2.5,transom=False)
    for t in (0.44,0.62,0.80,0.94): sash(a,b,t,shutter=True)
    # east: five sashes, three shuttered (which three unsourced; middle three)
    a,b=faces["east"]
    for i,t in enumerate((0.12,0.31,0.5,0.69,0.88)): sash(a,b,t,shutter=i in (1,2,3))
    # south: five open sashes
    a,b=faces["south"]
    for t in (0.12,0.31,0.5,0.69,0.88): sash(a,b,t)
    # west: five shuttered sashes
    a,b=faces["west"]
    for t in (0.12,0.31,0.5,0.69,0.88): sash(a,b,t,shutter=True)
    # pyramidal cedar-shingle roof, wide eaves, metal ridge cap point
    B.hip(-H,H,-H,H,EAVE,TOP,inset=2.42,mat="roof",over=0.38)
    B.g.cylinder("accent",[0,TOP-0.04,0],0.16,0.14,segments=8)
    # stainless stovepipe above west slope
    B.g.cylinder("accent",[-1.15,3.45,0.55],0.09,0.85,segments=10)
    # guy wires roof corners -> talus anchors
    for sx in (-1,1):
        for sy in (-1,1):
            beam(B,[sx*(H+.3),sy*(H+.3),EAVE+0.05],[sx*(H+1.7),sy*(H+1.7),0.05],0.022)
    # entry step stone
    B.box("trim",-1.95,-0.95,H,H+0.55,0,0.32)
    return B
if __name__=="__main__":
    write_model(REF,"West Fork Butte Lookout",GERS,build(),
      [0.78,0.74,0.66,1],[0.42,0.36,0.30,1],[0.20,0.24,0.26,1],EAVE,TOP,
      "Manual bespoke TEXT-ONLY (NPS Photos fetch returned Unknown Asset; no photo). 14x14ft L-4 ground lookout, pyramidal cedar roof, stone foundation, 9-light ribbons (4N+door,5 E/S/W), shutters W/N+3E, guy wires, west stovepipe. Footprint 5.17x5.05m oversizes stated 4.27m square - evidence size used, flagged. Heights/color estimated, flagged. No generator/photo textures.",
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
        _repo / "models/montana/by-gers/799f906d-34c9-4b81-88a6-b41810d67adc/model.gltf",
        _here.parent / "models-by-gers/799f906d-34c9-4b81-88a6-b41810d67adc.gltf",
        _repo / "public/models/montana/100002043.gltf",
        _here / "model.gltf",
        _here / "100002043.gltf",
        _here / "799f906d-34c9-4b81-88a6-b41810d67adc.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 100002043 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 100002043 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
