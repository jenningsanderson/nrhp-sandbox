#!/usr/bin/env python3
"""DeBorgia Schoolhouse (79001405) — manual bespoke model.
Evidence (nomination): "two-story wood framed building of a rectangular floor
plan. The exterior is sheathed with clapboard siding and the windows are a
double-hung sashed type. The roof is hipped"; "front facade has a centered
double door with a glass transom ... flanked by a window on either side. There
are also two windows on the second story of the front"; "side walls have four
windows on the second floor and none on the first"; "roof has a dormer on the
front hip that contains a louvred roof vent"; "rectangular hipped roof has a
two foot eave and is covered with a standing seam metal roofing".
Photo #1 (May 1979, front) viewed: tall white clapboard 2-story block, hipped
metal roof, centered gabled louvred dormer on front hip, double door with
transom and placards, tall dark-trimmed windows, concrete steps.
Overture height 3.67m contradicts 2 stories; eave from stories/photo."""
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
 {'gersId':'a4082654-87aa-4f66-b25c-523428e43352','version':4,
  'outline':[[-115.348032,47.3804843],[-115.3478953,47.3804867],[-115.3479011,47.3806409],[-115.3480378,47.3806386],[-115.348032,47.3804843]]},
]
footprints.use(FOOTPRINTS, name='DeBorgia Schoolhouse')
ROOT = _REPO
REF = "79001405"; rec = record(REF)
b = B(REF, wall=(0.90,0.88,0.83), roof=(0.55,0.54,0.50), trim=(0.35,0.32,0.28), accent=(0.3,0.28,0.25))
FRONT, EAST, BACK, WEST = 0, 1, 2, 3   # front = short south edge
b.walls(0.4, 0, "stone")
b.walls(6.7, 0.3)                       # two-story clapboard
b.gable_roof(6.7, 9.2, hip=True)        # hipped standing-seam metal roof, wide eave
b.face_openings(FRONT, 3, 0.6, 2.9, w=1.15, door_at=1)  # centered double door flanked by windows
b.face_openings(FRONT, 2, 4.1, 6.0, w=1.0)              # two second-story front windows
for e in (EAST, WEST):
    b.face_openings(e, 4, 4.1, 6.0, w=1.0)              # four second-floor side windows, none on first
b.face_openings(BACK, 2, 4.1, 6.0, w=1.0)
b.face_openings(BACK, 2, 1.2, 3.0, w=1.0)  # back openings undocumented; no invented door
# centered louvred dormer on front hip
a, c = b.edges()[FRONT]; n, L = b.outward(a, c)
mid = [(a[0]+c[0])/2, (a[1]+c[1])/2]
dx, dy = mid[0]-n[0]*1.35, mid[1]-n[1]*1.35
b.box("wall", dx, dy, 6.85, 8.65, 2.0, 1.9)  # tall dormer cheeks (photo), was low box on hip
# gabled dormer cap: two slopes + front board gable triangle (front edge ~E-W)
_fy=dy+n[1]*1.0; _by=dy-n[1]*1.05
for _s in (-1,1):
    b.quad("roof",b.P([dx+_s*1.15,_fy],8.65),b.P([dx+_s*1.15,_by],8.65),b.P([dx,_by],9.65),b.P([dx,_fy],9.65))
b.tri("wall",b.P([dx-1.0,_fy],8.65),b.P([dx+1.0,_fy],8.65),b.P([dx,_fy],9.6))
b.box("accent", dx, _fy+n[1]*0.06, 7.45, 8.6, 1.1, 0.12)  # large louvred vent face (photo)
b.porch(FRONT, width_frac=0.34, h=0.35, depth=1.1)      # concrete entry steps/platform (photo)
b.colors["brick"]=(0.55,0.45,0.40)
b.chimney(2.5, 5.5, h=9.6)

def opening_at(edge,t,w,h0,h1,mat="glass"):
    a,c=b.edges()[edge]; n,L=b.outward(a,c); d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
    for scale,mm,off in [(1.22,"trim",0.045),(1.0,mat,0.07)]:
        cx=a[0]+(c[0]-a[0])*t+n[0]*off; cy=a[1]+(c[1]-a[1])*t+n[1]*off
        pts=[(cx+d[0]*u*scale,cy+d[1]*u*scale,h) for u,h in [(-w/2,h0),(w/2,h0),(w/2,h1),(-w/2,h1)]]
        b.quad(mm,b.P(pts[0][:2],pts[0][2]),b.P(pts[1][:2],pts[1][2]),b.P(pts[2][:2],pts[2][2]),b.P(pts[3][:2],pts[3][2]))
opening_at(EAST,0.16,0.75,1.1,2.5,"trim")  # small boarded 1st-floor side window in photo (text says none; photo wins, labeled)
out = ROOT/"models/montana/by-gers"/rec["match"]["gers"]/"model.gltf"
stats = b.write(out)
meta = {"gersId": rec["match"]["gers"],
 "nrhp": {"ref": REF, "name": rec["name"], "address": rec["address"], "city": rec["city"], "county": rec["county"], "url": rec["nrhpUrl"]},
 "match": {"distanceM": rec["match"]["distanceM"], "evidence": rec["match"]["evidence"], "road": (rec["match"].get("addr") or [None,None,None])[2], "sources": rec["match"]["sources"]},
 "bestModel": {"manual": True, "method": "manual-bespoke-sculpted", "script": f"models/montana/mineral/79001405/sculpt.py", "iterations": 3,
   "gaps": ["placards NO.7/PUBLIC SCHOOL/1908 above door not modeled", "dormer gable approximated with planar slopes",
            "photo shows one small boarded first-floor side window contradicting text 'none on the first'; modeled per photo, conflict labeled"],
   "footprintMismatch": False},
 "materials": {"text": rec["nominationTextUrl"], "photos": rec["nominationPhotosUrl"], "asset": rec["nrhpUrl"],
   "evidence": ["two-story wood framed building ... sheathed with clapboard siding ... The roof is hipped",
     "front facade has a centered double door with a glass transom",
     "side walls have four windows on the second floor and none on the first",
     "dormer on the front hip that contains a louvred roof vent", "standing seam metal roofing"]},
 "form": {"stories": 2, "roof": "hipped, standing-seam metal, front louvred dormer", "material": "white clapboard wood frame"},
 "heights": {"eaveM": 6.7, "totalM": 9.6, "overtureHeightM": rec["match"]["heightM"], "heightSource": "nomination stories/photo (Overture 3.67m contradicts 2 stories)"},
 **stats}
meta["independentReview"] = {'verdict': 'fixed', 'held': False, 'footprintMismatch': False, 'footprintAssessment': 'No mismatch flag: 10.3x17.1m rectangle, front/side proportions and 2-story hip form consistent with photo; nomination gives no dimensions to contradict it. Distance 11.9m noted.', 'fixes': ['dormer rebuilt tall with gabled cap + front gable triangle + large louver vent (was low flat box sunk in hip)', 'boarded 1st-floor side window modeled per photo, text conflict labeled (was omitted)', 'removed invented back door', 'chimney colored (was white)'], 'remaining': ['placards unmodeled', 'back openings undocumented']}
(out.parent/"metadata.json").write_text(json.dumps(meta, indent=1))
print(REF, stats)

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
        _repo / "models/montana/by-gers/a4082654-87aa-4f66-b25c-523428e43352/model.gltf",
        _here.parent / "models-by-gers/a4082654-87aa-4f66-b25c-523428e43352.gltf",
        _repo / "public/models/montana/79001405.gltf",
        _here / "model.gltf",
        _here / "79001405.gltf",
        _here / "a4082654-87aa-4f66-b25c-523428e43352.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 79001405 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 79001405 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
