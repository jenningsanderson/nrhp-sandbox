"""El Capitan Lodge, Lake Como. Text: "single-story, wood frame and log building,
approximately 60 x 24 ft with projecting central front-facing gable-roofed portion
to the south"; "22 x 12 ft deck ... log railing"; "T-shaped gable design with wide
overhanging eaves"; "green asphalt shingles"; "large river stone chimney ... north";
"nearly continuous band" of casements south, French door center; raised on posts
over crawlspace. Photos pp.1,3: dark log, raised open deck with log rail + stairs,
central south gable, casement band.
FOOTPRINT MISMATCH verified independent review 2026-12-24: matched footprint
28m2 (5.7x4.8m) vs nomination 60x24ft=18.3x7.3m=134m2 -- about one-fifth the
area. It cannot be the whole lodge; match needs review. Model stays rooted in
the matched footprint (do not invent a larger one) and is HELD.
Render2 errors fixed within footprint: porch roof over deck (deck is open),
oversized chimney tower, walls to ground (lodge is raised on posts)."""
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
 {'gersId':'b04da4e4-4898-45c8-bf12-676c8cabee4d','version':4,
  'outline':[[-114.2456386,46.0656364],[-114.2457113,46.0656477],[-114.2457249,46.0656052],[-114.2456523,46.065594],[-114.2456386,46.0656364]]},
]
footprints.use(FOOTPRINTS, name='El Capitan Lodge')
from _independent_review_helpers import *
ROOT=_REPO
REF="90001792"; EAVE=3.9; TOTAL=5.6; AZ=315
b=B(REF,wall=(0.40,0.29,0.19),roof=(0.20,0.32,0.24),trim=(0.55,0.42,0.30),accent=(0.50,0.48,0.45))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.17,0.27,0.20)
# raised on posts: walls start at deck level 0.9m, posts below
b.walls(EAVE,0.9)
for x,y in [(-3.4,-2.4),(0,-3.0),(2.2,-2.6),(-2.6,2.2),(2.2,1.2)]:
    b.box("trim",x,y,0,0.95,0.22,0.22)
gable(b,-0.4,-0.3,[0.98,-0.22],6.2,5.2,EAVE,TOTAL,overhang=0.55)   # wide eaves
gable(b,-0.4,-2.2,[0.22,0.98],2.6,3.4,3.7,5.2,overhang=0.4)        # central south gable
# open raised deck south: platform, log rail, posts, stairs -- NO porch roof
porch_seg(b,[-3.9,-2.15],[1.55,-3.35],[-0.22,-1],depth=1.9,h=0.9,posts=4,roof=False,deck_h=0.9,post_mat="trim",deck_mat="trim",skirt=False)
rail_seg(b,[-4.3,-4.0],[1.15,-5.2],0.9,1.85,mat="trim",posts=6)
steps(b,-2.6,-4.6,[-0.22,-1],width=1.1,top_h=0.9,n=4,mat="trim")
# casement band + French door south; singles elsewhere
openings(b,[-4.0,-2.1],[1.6,-3.3],[0.14,0.32,0.68,0.86],1.7,3.1,w=0.75,normal=[-0.22,-1])
opening(b,[-4.0,-2.1],[1.6,-3.3],0.5,0.9,3.1,w=0.95,mat="door",normal=[-0.22,-1])
openings(b,[2.7,1.4],[-2.9,2.6],[0.35,0.7],1.7,3.0,w=0.75,normal=[0,1])
opening(b,[1.6,-3.3],[2.7,1.4],0.5,1.7,3.0,w=0.75,normal=[1,0])
opening(b,[-2.9,2.6],[-4.0,-2.1],0.5,1.7,3.0,w=0.75,normal=[-1,0])
b.box("stone",-0.6,1.9,3.6,5.9,0.75,0.75)   # river-stone chimney, north
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "Single story raised on posts; deck 0.9m, eave 3.9m, ridge 5.6m; Overture 3.63m near eave",
 [("log / log siding walls, dark brown","nomination text","east end ... of log construction"),
  ("green asphalt shingle roof","nomination text","roof is sheathed with green asphalt shingles"),
  ("river stone chimney","nomination text","large river stone chimney rises above the roof on the north side"),
  ("log deck","nomination text","deck, supported by log posts ... log railing")],
 ["FOOTPRINT MISMATCH: 28m2 matched footprint vs 60x24ft (134m2) nomination -- match needs review, model HELD",
  "T-plan, full 22x12ft deck and 60ft length cannot fit matched footprint; features shown at footprint scale only",
  "Exposed rafter tails and log coursing not modeled"],
 True,"28m2 (5.7x4.8m) vs nomination 60x24ft=134m2; footprint is ~1/5 of lodge, likely partial/wrong building",
 "held",["Removed porch roof: open raised deck with log rail, posts, stairs",
         "Walls raised on posts over crawlspace; central south cross-gable added",
         "Stone chimney reduced to plausible size; casement band + French door"],AZ)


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
