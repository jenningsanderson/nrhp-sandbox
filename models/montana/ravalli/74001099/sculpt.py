#!/usr/bin/env python3
"""Alta Ranger Station, Conner (74001099) — manual bespoke model.
Evidence (nomination continuation): "one room, one story log cabin, 14 x 16 with
dirt floor"; "four-pane windows on the south, north, and west sides"; "plank door
faces north"; "originally supported a sod roof which has since been covered by a
board-on-board roof"; "outside log corners ... inverted 'V' shaped saddle notch";
"placing a stone foundation under the building".
Photo (Aug 1966, looking southeast) viewed: small horizontal-log cabin, low-pitch
gable roof with wide overhangs and standing seams, plank door on long north wall
flanked by small four-pane windows, stone foundation.
FOOTPRINT MISMATCH: Overture polygon ~8.7x7.8m (67m2) vs nomination 14x16ft
(4.3x4.9m, 21m2) — roughly 3x area; cabin form sculpted on footprint, proportions
kept low/small-windowed per photo. Overture height 5.68m too tall for cabin."""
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
 {'gersId':'f875e5c3-948b-44b1-b458-60fba503b134','version':4,
  'outline':[[-114.2995325,45.6188584],[-114.2995841,45.6189277],[-114.2996727,45.6188954],[-114.299621,45.6188261],[-114.2995325,45.6188584]]},
]
footprints.use(FOOTPRINTS, name='Alta Ranger Station')
ROOT = _REPO
REF = "74001099"; rec = record(REF)
b = B(REF, wall=(0.50,0.40,0.30), roof=(0.55,0.52,0.47), trim=(0.60,0.52,0.42), accent=(0.25,0.2,0.15))
# edges: 0 NE long, 1 NW short, 2 SW long, 3 SE short (rotated square)
b.walls(0.45, 0, "stone")          # stone foundation
b.walls(2.45, 0.35)                # log walls, one story
b.gable_roof(2.45, 3.85)             # low-pitch board-on-board gable, wide overhang in builder

def opening_at(edge,t,w,h0,h1,mat="glass"):
    a,c=b.edges()[edge]; n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    for scale,mm,off in [(1.22,"trim",0.045),(1.0,mat,0.07)]:
        cx=a[0]+(c[0]-a[0])*t+n[0]*off; cy=a[1]+(c[1]-a[1])*t+n[1]*off
        pts=[(cx+d[0]*u*scale,cy+d[1]*u*scale,h) for u,h in [(-w/2,h0),(w/2,h0),(w/2,h1),(-w/2,h1)]]
        b.quad(mm,b.P(pts[0][:2],pts[0][2]),b.P(pts[1][:2],pts[1][2]),b.P(pts[2][:2],pts[2][2]),b.P(pts[3][:2],pts[3][2]))
opening_at(0,0.60,0.85,0.1,2.05,"door")  # north plank door (photo/text)
opening_at(0,0.34,0.7,1.05,1.85)          # north four-pane window (one, not flanking pair)
b.face_openings(2, 1, 1.0, 1.9, w=0.75)             # south window
b.face_openings(1, 1, 1.0, 1.9, w=0.75)             # west window
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/ravalli/74001099/sculpt.py", "iterations": 3,
   "gaps": ["FOOTPRINT MISMATCH: polygon 67m2 vs nomination 14x16ft cabin (21m2), ~3x area",
            "saddle-notch corners / mud chinking not modeled, color only", "small frame toilet on site not modeled"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["one room, one story log cabin, 14 x 16 with dirt floor", "four-pane windows on the south, north, and west sides",
     "plank door faces north", "covered by a board-on-board roof", "placing a stone foundation under the building"]},
 "form": {"stories": 1, "roof": "low-pitch gable, board-on-board", "material": "horizontal logs, mud chinking"},
 "heights": {"eaveM": 2.45, "totalM": 3.85, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination/photo cabin form (Overture 5.68m too tall)"},
 **stats}
meta["independentReview"] = {'verdict': 'fixed', 'held': False, 'footprintMismatch': True, 'footprintAssessment': 'Honest oversize, not clearly wrong building: NRHP point inside polygon (0m), rotated 8.7x7.8m/67m2 vs nomination 14x16ft/21m2 (~3x area, ~1.8x linear) - ML footprint inflated around isolated cabin. Model will read oversized on map; flag must stay.', 'fixes': ['north facade corrected to plank door + one four-pane window (was door flanked by pair; text/photo: one window per south/north/west)', 'eave/ridge 2.7/3.6->2.45/3.85m for cabin pitch/proportions', 'lighter weathered log/board roof colors'], 'remaining': ['footprint ~3x nomination area', 'saddle-notch/chinking color only', 'frame toilet unmodeled']}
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
