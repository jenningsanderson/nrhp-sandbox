#!/usr/bin/env python3
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
# 86002777 House at 916 Preston Avenue, Thompson Falls -- MANUAL, Tier C batch C.
# Evidence 2026-12-28: inventory text + photo looking north. 1.5-story, asbestos
# shingle hipped roof flared eaves, front (S) porch protected by roof up wood
# stairs lattice pier foundation, W+S dormers 3-pane fixed, concrete foundation,
# S window box to roofline (2x7-pane + larger colored-glass double-hung),
# 17-pane fixed beside entry, W/E window-seat boxes, N slant entry, brick stack N.
# Match reassigned fdd49909 (31.5m, 99m2): next house NW in Preston sequence
# 904(eef9277d, contains 904) -> 906(1fcdc66b, 906 at edge, nearest rejected)
# -> fdd49909 unaddressed -> 112 Park 62d01dec claimed -> 1012 Preston NW.
# Assumptive: 916 has no address point in latest Overture.
import sys, math
sys.path.insert(0, str(_REPO / 'pipeline/manual'))
from footprint_builder import B, finish, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'fdd49909-8857-4d4a-9ccd-30358b692566','version':4,
  'outline':[[-115.3527846,47.5972354],[-115.3528267,47.5971678],[-115.3526785,47.5971258],[-115.3526364,47.5971935],[-115.3527846,47.5972354]]},
]
footprints.use(FOOTPRINTS, name='House at 916 Preston Avenue')
from _big_horn_helpers import band, panels, shed_dormer
REF='86002777'; GERS='fdd49909-8857-4d4a-9ccd-30358b692566'
b=B(REF, wall=(0.82,0.80,0.74), roof=(0.45,0.43,0.40), trim=(0.94,0.93,0.89), accent=(0.55,0.52,0.47))
b.colors['glass']=(0.22,0.28,0.32); b.colors['door']=(0.35,0.27,0.20); b.colors['stone']=(0.58,0.56,0.52); b.colors['brick']=(0.55,0.34,0.27)
EAVE=3.15
b.walls(EAVE,mat='wall')
band(b,0,0.45,'stone',0.07)
b.gable_roof(EAVE,5.7,hip=True)       # hipped roof, flared eaves approx by overhang
# front S porch under roof along SE long edge1, lattice base + stairs
b.porch(1,width_frac=0.82,h=2.75,depth=1.8)
panels(b,1,4,0.85,2.55,w=1.0,door_at=3)     # window box trio + entry
panels(b,3,3,0.85,2.55,w=1.0)               # north/rear
panels(b,0,2,0.85,2.55,w=1.05)              # west window seat
panels(b,2,2,0.85,2.55,w=1.05)              # east window seat
# dormers S + W (photo: large front dormer 3 lights)
shed_dormer(b,b.cx+0.6,b.cy-3.1,'S',3.6,3.25,4.9,depth=1.9,mat='wall',nwin=3)  # JUDGE r1: dormer buried in roof
shed_dormer(b,b.cx-3.8,b.cy+0.4,'W',2.2,3.15,4.35,depth=1.5,mat='wall',nwin=2)  # JUDGE r2: W dormer roof spike
b.box('brick',b.cx-1.2,b.cy+2.8,4.2,5.9,0.5,0.5)  # N brick stack
finish(b,ROOT/f'models/montana/sanders/models-by-gers/{GERS}.gltf')  # JUDGE r1: S front + dormer viewpoint (photo looking north)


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
