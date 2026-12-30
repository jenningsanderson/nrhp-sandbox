#!/usr/bin/env python3
"""Trask Hall, Deer Lodge (82003178) — manual bespoke model.
Evidence (nomination): "two story, brick classroom building erected in 1878 ...
central block measuring 55'6\" x 24'8\" (six bays by three) with a wing to the
south measuring 35'6\" x 28'8\" (three bays by three). The building is 62' high
when measured from the ground to the top of the louvered cupola which is set on
the west end of the main ridgeline. The hipped roof is covered in wood shingles";
"basement is of coursed rough cut granite ... water table ranges from three feet
above the ground line on the east side to almost five feet on the northwest";
"first and second story ceilings are twelve feet in height"; "windows on the main
two floors are 4/4 double hung wooden sash"; chimneys removed, stub remains east.
Photos #1 (west facade) and #2 (south/east) viewed: tall red-brick 2-story block
on granite basement, hipped shingle roof, louvered cupola with pyramidal cap and
finial at west end of ridge, regular tall windows, entry steps west.
Heights: eave ~10.4m (basement+2x12ft ceilings), ridge ~13.2m, cupola top
62ft=18.9m. FOOTPRINT MISMATCH: polygon 524m2 vs nomination blocks ~220m2."""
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
 {'gersId':'945bd021-f6f6-4340-82a7-98951cbbb04c','version':5,
  'outline':[[-112.7318105,46.3944335],[-112.7319335,46.3944355],[-112.7319375,46.3942795],[-112.7315725,46.3942755],[-112.7315685,46.3944285],[-112.7316685,46.3944305],[-112.7316675,46.3944685],[-112.7318095,46.3944705],[-112.7318105,46.3944335]]},
]
footprints.use(FOOTPRINTS, name='Trask Hall')
ROOT = _REPO
REF = "82003178"; rec = record(REF)
b = B(REF, wall=(0.52,0.30,0.22), roof=(0.36,0.32,0.28), trim=(0.80,0.76,0.68), accent=(0.28,0.24,0.2))
b.walls(1.4, 0, "stone")               # coursed granite basement
b.walls(9.6, 1.2)                      # basement + two 12ft-ceiling stories
b.walls(9.78, 9.2, "trim", b._offset(0.13))  # corbelled cornice band
b.gable_roof(9.6, 13.9, hip=True)      # steep hipped shingle roof (photos)     # hipped wood-shingle roof
# tall 4/4 windows, two floors, bays scaled to each facade; basement windows
for e, cnt in [(1,3),(2,7),(3,5),(6,4),(0,3),(4,3)]:  # west facade 3 bays (photo #1)
    b.face_openings(e, cnt, 6.0, 8.8, w=1.05)
    b.face_openings(e, cnt, 2.4, 5.2, w=1.05, door_at=(cnt//2 if e == 1 else None))
    b.face_openings(e, cnt, 0.45, 1.15, w=0.8)
b.porch(1, width_frac=0.22, h=0.4, depth=1.6)   # west entry steps/platform
# louvered cupola at west end of main ridgeline, top at 62ft = 18.9m
_ux,_uy=b.cx-9.0,b.cy+0.5
b.box("trim", _ux,_uy, 12.6, 14.1, 1.9, 1.9)    # cupola base above roof only (was ground tower)
b.box("accent", _ux,_uy, 14.1, 15.7, 1.65, 1.65)  # louvered band
b.box("trim", _ux,_uy, 15.7, 16.05, 2.15, 2.15)   # cornice cap
_apex=[_ux,17.9,-_uy]; _cs=[[_ux-1.05,_uy-1.05],[_ux+1.05,_uy-1.05],[_ux+1.05,_uy+1.05],[_ux-1.05,_uy+1.05]]
for _i in range(4): b.tri("roof",b.P(_cs[_i],16.05),b.P(_cs[(_i+1)%4],16.05),_apex)
b.box("accent", _ux,_uy, 17.9, 18.9, 0.12, 0.12)  # finial to nomination 62ft
b.chimney(10.5, -4, h=13.8)                     # remaining east chimney stub
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/powell/82003178/sculpt.py", "iterations": 3,
   "gaps": ["FOOTPRINT MISMATCH: polygon 524m2 / 28.3x21.6m vs nomination central block 55'6\"x24'8\" + south wing 35'6\"x28'8\" (~220m2)",
            "bay counts scaled to oversized footprint, not nomination 6x3 / 3x3", "corbelling simplified to trim band"],
   "footprintMismatch": True},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["two story, brick classroom building erected in 1878",
     "62' high ... to the top of the louvered cupola which is set on the west end of the main ridgeline",
     "hipped roof is covered in wood shingles", "basement is of coursed rough cut granite",
     "first and second story ceilings are twelve feet in height"]},
 "form": {"stories": 2, "roof": "hipped wood shingle with louvered cupola", "material": "red brick, granite basement"},
 "heights": {"eaveM": 9.6, "totalM": 18.9, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination 62ft to cupola top (18.9m) + finial; Overture 6.89m is main-block underestimate"},
 **stats}
meta["independentReview"] = {'verdict': 'held', 'held': True, 'footprintMismatch': True, 'footprintAssessment': "HELD - footprint clearly oversized/merged: 524m2, 28.3x21.6m L-polygon vs nomination central block 55'6x24'8 + south wing 35'6x28'8 (~220m2); address evidence 803 Fifth St vs nomination 703 5th Ave, 12.1m from NRHP point. Likely merged adjacent/addition mass in OSM/ML. Single-hip model on it misrepresents two-block hall; do not publish until rematched/split.", 'fixes': ['cupola rebuilt above roof only, smaller louvered shaft+cap+finial to 62ft (was 2.6m ground-to-16.2m tower)', 'eave 10.4->9.6m (basement+2x12ft ceilings), hip steepened ridge 13.9m', 'west facade corrected to 3 bays (photo #1)'], 'remaining': ['two-block massing/bay counts (6x3 + 3x3) unrecoverable on merged polygon']}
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
