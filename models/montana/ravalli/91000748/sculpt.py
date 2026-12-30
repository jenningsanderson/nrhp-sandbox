"""Lancaster House, Stevensville. Evidence (Text S7 + Photo p1 viewed):
single-story ashlar-faced cast concrete block, pyramidal cottage, L-plan:
main mass under truncated pyramid + intersecting hip-roofed extension south;
faces north on Third St; north facade two large cottage windows w/ leaded
headers, entrance offset west w/ diamond-window slab door; west 4x 1/1 equally
spaced; south shortened 1/1; east 1/1 centered in pyramidal mass, non-original
enclosed porch SE corner vertical siding shed roof + small shed south of it;
cement lintels, wooden box cornice, asphalt shingles, concrete foundation.
Photo p1 confirms truncated pyramid, light shingles, block walls."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'5e4fff55-4bd5-4e95-b900-f10c4013e5c0','version':2,
  'outline':[[-114.088625,46.5091812],[-114.0887351,46.5091986],[-114.088773,46.5090848],[-114.0887093,46.5090748],[-114.0886963,46.5091139],[-114.0886499,46.5091066],[-114.088625,46.5091812]]},
]
footprints.use(FOOTPRINTS, name='Lancaster House')
from _finish_st import *
b=B("91000748",wall=(0.72,0.68,0.60),roof=(0.58,0.54,0.48),trim=(0.90,0.88,0.82),accent=(0.30,0.28,0.25))
EAVE,RIDGE=3.25,5.9
b.walls(EAVE)
pyramid_rot(b,-0.6,1.9,10.4,9.6,EAVE,RIDGE+0.35,-0.223,flat=2.6)  # indep: rotated -12.8deg to footprint (was axis-aligned, corners overhung)
pyramid_rot(b,-3.3,-4.3,6.6,5.6,EAVE-0.15,RIDGE-1.1,-0.223,flat=2.4)  # indep: hip (truncated pyramid) per text, was a gable prism
b.face_openings(0,3,0.9,2.6,w=1.35,door_at=0)   # north: door offset west + 2 cottage windows
b.face_openings(1,4,0.95,2.55,w=0.9)            # west four 1/1
b.face_openings(5,1,0.95,2.55,w=0.95)           # east centered 1/1
b.face_openings(2,2,1.25,2.45,w=0.85)           # south shortened windows
b.box("accent",2.2,-3.4,0,2.5,2.6,2.2)          # enclosed SE porch, vertical siding
b.box("roof",2.2,-3.4,2.5,2.75,2.9,2.5)         # its shed roof slab
b.box("trim",2.2,-5.2,0,2.1,1.8,1.2)            # small shed south of porch
finish(b,["single story residence constructed of ashlar-faced cast concrete blocks","main mass organized under a truncated pyramid, and an intersecting, hip-roofed extension to the south",
 "main or north facade features two large cottage windows with leaded headers","main entrance is offset slightly to the west",
 "Across the west elevation fenestration, four 1-over-1, double-hung windows are equally spaced","enclosed porch fills the southeast corner"],
 ["Leaded headers/diamond door light not modeled at this scale","South extension hip intersection with main pyramid simplified (intersecting truncated pyramids)","Block ashlar texture is flat color"],
 "Footprint 11.3x13.7m/95m2 L-plan matches text; Overture h4.80 below truncated-pyramid ridge 5.9 (ML height likely eave-ish).",
 EAVE,RIDGE,[1],az=205)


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
