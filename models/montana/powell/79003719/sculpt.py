#!/usr/bin/env python3
"""Bielenberg, Nick J., House, Deer Lodge (79003719) — manual bespoke model.
Evidence (nomination): "detached ten room home includes two stories and a
basement, surmounted by a cross gable roof. It is designed in the bungalow
style with an incompassing porch on two sides; it contains an octagonal living
room bay"; "porch is laid in common bond (well fired quality brick) ...
rectangular brick columns"; "front dormer is lighted by three double hung
four-over-one sash windows forming a horizontal window band. The dormer gable
is half timbered"; "east and west gable ends ... half-timbering motif, shingled";
"All the gables have a gray stucco finish between the timbering motif";
"two rectangular chimneys"; garage 21'7"x27'11" brick (contributing 2, not matched).
Photo (5/8/79, looking southwest) viewed: low brick bungalow, deep wraparound
porch on massive brick piers with stone coping, wide low cross-gable roof,
prominent front dormer gable with window band, brick chimney.
FOOTPRINT MISMATCH: polygon 16.9x5.5m is far too shallow for the 10-room house
+ wraparound porch; form sculpted on footprint, porch/dormer kept dominant."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, json
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _batch2_builder import B, record
import footprints
FOOTPRINTS=[
 {'gersId':'7db25337-4554-4155-98b7-fa4f0b231126','version':4,
  'outline':[[-112.727052,46.400656],[-112.726832,46.400656],[-112.726832,46.400706],[-112.727052,46.400706],[-112.727052,46.400656]]},
]
footprints.use(FOOTPRINTS, name='Bielenberg, Nick J., House')
ROOT = _REPO
REF = "79003719"; rec = record(REF)
b = B(REF, wall=(0.55,0.33,0.24), roof=(0.38,0.34,0.30), trim=(0.78,0.74,0.66), accent=(0.30,0.24,0.18))
FRONT, EAST, BACK, WEST = 0, 1, 2, 3   # front = long south edge
b.walls(0.7, 0, "stone")               # rock-faced granite foundation/water table
b.walls(4.55, 0.6)                     # brick bungalow: upper story mostly in roof (photo), was blank 2nd-story wall
b.gable_roof(4.55, 7.7)                 # main cross-gable roof, wide eaves
# wraparound porch on two sides (front + west): low roof slab + brick piers
b.porch(FRONT, width_frac=0.97, h=3.05, depth=2.0)
b.porch(WEST, width_frac=0.9, h=3.05, depth=1.8)
a, c = b.edges()[FRONT]; n, L = b.outward(a, c)
for t in (0.04, 0.28, 0.52, 0.76, 0.97):   # massive rectangular brick porch columns
    px = a[0]+(c[0]-a[0])*t+n[0]*1.85; py = a[1]+(c[1]-a[1])*t+n[1]*1.85
    b.box("brick", px, py, 0, 2.9, 0.55, 0.55)
b.face_openings(FRONT, 5, 1.1, 2.9, w=1.2, door_at=3)   # off-center entry + bays behind porch
b.face_openings(WEST, 1, 1.1, 2.9, w=1.1, door_at=0)    # side entrance
b.face_openings(EAST, 2, 3.3, 4.35, w=0.85)               # gable-end windows
b.face_openings(BACK, 4, 1.2, 2.9, w=1.05)
# front dormer: half-timbered stucco gable with 3-window band, above porch
mid = [(a[0]+c[0])/2, (a[1]+c[1])/2]
dx, dy = mid[0]-n[0]*0.6, mid[1]-n[1]*0.6
b.box("trim", dx, dy, 4.45, 6.55, 4.6, 2.0)  # prominent half-timbered front dormer (photo)
_fy=dy+n[1]*1.05; _by=dy-n[1]*1.1
for _s in (-1,1):
    b.quad("roof",b.P([dx+_s*2.45,_fy],6.55),b.P([dx+_s*2.45,_by],6.55),b.P([dx,_by],7.85),b.P([dx,_fy],7.85))
b.tri("trim",b.P([dx-2.3,_fy],6.55),b.P([dx+2.3,_fy],6.55),b.P([dx,_fy],7.8))
for k in (-1.45, 0, 1.45):
    b.box("glass", dx+k, dy+n[1]*1.08, 5.05, 6.3, 1.0, 0.12)
# octagonal bay not modeled: rotated box read as diagonal slab in render3, removed on iteration
b.chimney(-4.5, 0, h=8.7); b.chimney(5.5, 0.5, h=8.4)   # two rectangular chimneys
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/powell/79003719/sculpt.py", "iterations": 3,
   "gaps": ["FOOTPRINT MISMATCH: 16.9x5.5m polygon too shallow for 10-room house + wraparound porch + octagonal bay; bay not modeled",
            "half-timbering represented by stucco trim color only", "brick garage (contributing) not matched footprint, not modeled",
            "dormer/front gable approximated with planar slopes; footprint held (see independentReview)"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["two stories and a basement, surmounted by a cross gable roof",
     "bungalow style with an incompassing porch on two sides",
     "front dormer is lighted by three double hung four-over-one sash windows forming a horizontal window band",
     "rectangular brick columns", "two rectangular chimneys"]},
 "form": {"stories": 2, "roof": "cross-gable, shingle, front dormer", "material": "brick, granite foundation, stucco half-timbered gables"},
 "heights": {"eaveM": 4.55, "totalM": 8.7, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination stories/photo (Overture height null)"},
 **stats}
meta["independentReview"] = {'verdict': 'held', 'held': True, 'footprintMismatch': True, 'footprintAssessment': 'HELD - footprint cannot be whole house: axis-aligned 16.9x5.5m/93m2 strip vs 10-room 2-story bungalow + wraparound porch + octagonal/semi-octagonal bays; depth roughly half a plausible house, address evidence 215 Clagett St vs nomination 801 Milwaukee Ave, Microsoft ML only. Partial/wrong polygon; do not publish until rematched.', 'fixes': ['eave lowered 5.4->4.55m so upper story reads in roof/dormer, not blank brick 2nd story', 'front dormer enlarged with gabled half-timber cap + 3-window band', 'porch roof/piers reduced', 'octagonal bay attempted then removed (read as slab); bay remains unmodeled'], 'remaining': ['true depth/porch wrap/bays/garage unrecoverable from strip polygon']}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)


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
