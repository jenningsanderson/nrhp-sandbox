#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 94001067 J.A. Bookman General Store, Main St Ingomar -- MANUAL bespoke, Tier C tranche5 (tier X).
# Evidence 2026-12-28: nomination text + east-elevation photos viewed. Tall-ceilinged
# 1-story commercial brick, two 25ft lots (50ft frontage), nearly flat roof low brick
# parapet stepped sides, east facade two single-bay storefronts symmetrical, recessed
# center doors, large display windows low sills, transom lites, splayed glazed recess
# sides, wooden aprons, wide upper brick wall string course + diamond brick accents,
# polychromatic dark red/brown field light-red accents, red common brick sidewalls,
# concrete substructure/full basement. Bank (Jersey Lilly) abuts south.
# Match REASSIGNED b12993ba named 'Jersey Lilly' 95m W of NRHP point: polygon
# articulates Bookman north block 23.5m deep x14.9m wide (=49ft frontage) + bank
# south block 8.5m deep x14.6m; model Bookman north block only. Nearest 56b80823
# (305 First Ave/USPS, claimed by bank 94001069) rejected: east post-office polygon,
# NOT Main St row -- bank rematch flagged in index/review, not edited here.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'b12993ba-f23a-4816-a2cb-69ea10e88da4','version':1,
  'outline':[[-107.3752928,46.577347],[-107.3752896,46.5776131],[-107.3755969,46.5776148],[-107.3755985,46.577481],[-107.3754025,46.5774799],[-107.3754041,46.5773476],[-107.3752928,46.577347]]},
]
footprints.use(FOOTPRINTS, name='Bookman, J. A., General Store')
from _big_horn_helpers import band, panels, win
REF='94001067'; GERS='b12993ba-f23a-4816-a2cb-69ea10e88da4'
b=B(REF, wall=(0.48,0.26,0.20), roof=(0.35,0.32,0.30), trim=(0.72,0.42,0.32), accent=(0.62,0.36,0.28))
b.colors['glass']=(0.22,0.30,0.34); b.colors['door']=(0.28,0.20,0.14); b.colors['stone']=(0.60,0.57,0.52)
# Bookman north block only
b.pts=[[9.3,2.0],[9.3,16.8],[-14.2,16.9],[-14.3,2.2]]
b.cx=sum(p[0] for p in b.pts)/4; b.cy=sum(p[1] for p in b.pts)/4
EAVE=5.55
b.walls(EAVE,mat='wall')
band(b,0,0.5,'stone',0.06)
band(b,4.55,4.8,'trim',0.10)        # string course upper wall
band(b,5.3,EAVE,'trim',0.14)        # parapet rowlock cap
b.flat_roof(EAVE)
# east storefronts (edge0): two bays, recessed doors, display windows, transoms, aprons
for cy in (5.7,13.1):
    b.box('door',9.42,cy,0.05,2.9,0.22,1.15)
    for dy in (-2.15,2.15):
        win(b,9.42,cy+dy,0.65,3.25,w=2.5,yaw=math.pi/2)
        b.box('accent',9.40,cy+dy,0.08,0.62,0.16,2.5)   # wooden apron panel
    b.box('glass',9.42,cy,3.35,4.05,0.18,6.4)           # transom band
    b.box('trim',9.40,cy,4.05,4.3,0.16,6.6)             # storefront header
for y in (3.2,6.2,9.4,12.4,15.4):                        # diamond accents row
    b.box('trim',9.44,y,4.95,5.35,0.14,0.55)
panels(b,1,3,1.6,3.6,w=1.0)        # north sidewall windows
panels(b,2,2,1.8,3.6,w=0.9)        # west rear small windows
finish(b,ROOT/f'models/montana/rosebud/models-by-gers/{GERS}.gltf')  # JUDGE r1: east storefront viewpoint


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
