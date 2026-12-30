"""John Stout House, Hamilton. Text: "two-story, wood frame building with a broad
gable"; "wall dormers with complete eave return"; clapboard; "pairs of 1/1 double
hungs with decorative shutters"; "narrow double hung window in the prominent gable
end"; "porch is an L-wrap across the front with a hip roof ... turned wood
columns"; asphalt shingles; east "two story angle bay with a gable dormer";
lean-to rear; outbuildings barn/shed/garage (non-contributing). Photo p.1: white
2st gable-front, dark shutters, wrap porch, NO chimney visible.
FOOTPRINT OVERSIZE verified independent review 2026-12-24: 343m2, 17.6x33.5m
merged polygon vs single house (photo proportions ~9-11m front). Render2 stretched
one roof over all 33m, gable window on roof slope, invented chimney.
Fix: 2st gable-front main mass over northern portion only; southern merged
footprint as low 1st lean-to/outbuilding mass, labeled inferred; wrap porch
front+east; shutters; chimney removed. Match/mass split needs review: HELD."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _batch2_builder import B,record
import footprints
FOOTPRINTS=[
 {'gersId':'58d18cca-e7f0-424d-aa71-374a950ad787','version':2,
  'outline':[[-114.1535974,46.2367466],[-114.1538115,46.2367315],[-114.1537832,46.2365396],[-114.153812,46.2365376],[-114.1537982,46.2364439],[-114.153695,46.2364512],[-114.153715,46.2365872],[-114.1536597,46.2365911],[-114.1536683,46.2366495],[-114.153584,46.2366555],[-114.1535974,46.2367466]]},
]
footprints.use(FOOTPRINTS, name='Stout, John, House')
from _independent_review_helpers import *
ROOT=_REPO
REF="88001290"; EAVE=6.0; TOTAL=9.0; AZ=135
b=B(REF,wall=(0.90,0.88,0.83),roof=(0.32,0.31,0.30),trim=(0.96,0.94,0.90),accent=(0.15,0.17,0.16))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.27,0.26,0.25)
b.box("wall",-3.2,-9.0,0,3.0,8.4,17.0,yaw=-0.05)     # low southern merged mass
b.box("wall",-1.0,8.0,0,6.0,11.0,13.0,yaw=-0.06)     # main 2st block, north
gable(b,-1.0,8.0,[0.06,1],13.0,11.0,6.0,9.0,overhang=0.18)  # broad gable, ridge N-S
gable(b,-3.2,-9.0,[0.05,1],17.0,8.4,3.0,4.4)        # southern lean-to/outbuilding mass (inferred)
# L-wrap porch: north front + east return, posts, hip-ish shed roofs
porch_seg(b,[-6.1,14.85],[4.9,14.2],[-0.06,1],depth=2.0,h=2.9,posts=6)
porch_seg(b,[4.6,14.0],[5.2,5.2],[1,0],depth=2.0,h=2.9,posts=4)
# front: paired windows with dark shutters, door, narrow gable window + shutters
for t in [0.22,0.38,0.68,0.84]:
    opening(b,[-6.1,14.9],[4.9,14.24],t,3.9,5.5,w=0.85,normal=[0,1])
    for dt in [-0.045,0.045]:
        opening(b,[-6.1,14.9],[4.9,14.24],t+dt,3.9,5.5,w=0.32,mat="accent",normal=[0,1])
openings(b,[-6.1,14.9],[4.9,14.24],[0.25,0.78],1.0,2.6,w=1.0,normal=[0,1])
opening(b,[-6.1,14.9],[4.9,14.24],0.52,0,2.6,w=1.0,mat="door",normal=[0,1])
opening(b,[-3.0,14.72],[1.0,14.48],0.5,6.7,8.0,w=0.65,normal=[0,1])
for dt in [-0.14,0.14]:
    opening(b,[-3.0,14.72],[1.0,14.48],0.5+dt,6.7,8.0,w=0.3,mat="accent",normal=[0,1])
# east angle bay 2st + gable dormer above; side windows; wall dormers
b.box("wall",5.1,8.0,0,6.0,1.6,4.2); gable(b,5.4,8.0,[1,0],2.0,4.6,6.0,7.2,overhang=0.2)
openings(b,[5.95,6.2],[5.95,9.8],[0.3,0.7],1.0,2.6,w=0.8,normal=[1,0])
openings(b,[5.95,6.2],[5.95,9.8],[0.3,0.7],3.9,5.5,w=0.8,normal=[1,0])
openings(b,[-6.6,13.5],[-6.0,2.0],[0.25,0.55,0.85],1.0,2.6,w=0.9,normal=[-1,0])
openings(b,[-6.6,13.5],[-6.0,2.0],[0.25,0.55,0.85],3.9,5.5,w=0.9,normal=[-1,0])
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "Main block 2 stories eave 6.0m ridge 9.0m; southern merged mass 1-story; Overture 3.92m partial, not used",
 [("clapboard, painted light","nomination text","clapboard siding with 4 inch exposure"),
  ("asphalt shingle roof","nomination text","Roof material is asphalt shingles"),
  ("dark shutters","nomination text","pairs of 1/1 double hungs with decorative shutters")],
 ["FOOTPRINT OVERSIZE: 343m2/33.5m merged polygon vs single house; main/southern mass split inferred, needs match review",
  "Southern mass is lean-to/outbuildings in footprint, not historic house; proportions inferred from photo",
  "Turned columns/brackets simplified to posts; no chimney in text/photo, none modeled"],
 True,"343m2, 17.6x33.5m merged house+outbuildings polygon; house alone is a fraction of it",
 "held",["Main 2st gable-front mass over north portion; southern footprint lowered to 1st mass",
         "Removed invented chimney; gable window moved into gable with shutters",
         "L-wrap porch front+east on posts; paired shuttered windows; east angle bay+dormer"],AZ)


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
