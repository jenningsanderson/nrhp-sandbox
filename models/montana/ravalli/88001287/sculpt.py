"""VFW Club, Hamilton (1937). Text: "one and one half story, wood frame building
with a moderate to steep pitched gable roof with its axis perpendicular to
Adirondac"; "concrete foundation, seven riser concrete stoop"; "Classical engaged
portico motif over a double metal front door"; "triple vertical mullion 1/1 double
hungs"; wood shingle siding; "shingled gable end with a pair of small rectangular
vents"; square brick chimney center rear; metal lean-to rear. Photo p.1: dark
shingled long hall, steep south gable front, raised entry+steps right of center,
triple window left of door, 3 triple windows long side, lean-to far rear.
FOOTPRINT verified independent review 2026-12-24: 380m2 L = main rectangle
13.9x24.1m (335m2) + NW tab 6.7x7.7m. Main rectangle is plausible hall size but
total exceeds 1937 hall alone; tab is lean-to/addition mass. footprintMismatch
true (merged mass), main hall rooted in main rectangle, tab lowered.
Render2: gable end roof-material, vents on roof slope, tiny porch slab, no steps.
Fixed: wall-material gable, portico pediment+columns+steps, triple windows."""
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
 {'gersId':'7ea887c8-ee42-49cf-8ed2-fd8814a2930c','version':2,
  'outline':[[-114.171933,46.2551409],[-114.1720204,46.2551398],[-114.1720185,46.255071],[-114.171936,46.255072],[-114.1719317,46.2549082],[-114.1717516,46.2549104],[-114.1717572,46.2551264],[-114.1719325,46.2551242],[-114.171933,46.2551409]]},
]
footprints.use(FOOTPRINTS, name='VFW Club')
from _independent_review_helpers import *
ROOT=_REPO
REF="88001287"; EAVE=4.1; TOTAL=8.6; AZ=315
b=B(REF,wall=(0.36,0.30,0.25),roof=(0.34,0.33,0.32),trim=(0.85,0.82,0.76),accent=(0.50,0.30,0.22))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.29,0.28,0.27)
b.walls(0.9,0,mat="stone"); b.walls(2.6,0.9)              # raised concrete foundation; tab height
b.box("wall",5.45,-5.85,2.6,4.1,13.9,24.1)                # main hall upper walls
gable(b,5.45,-5.85,[0,1],24.1,13.9,4.1,8.6,overhang=0.25)  # steep gable, axis N-S
# NW lean-to tab: shed roof, lower
b.quad("roof",b.P([-8.5,7.9],3.3),b.P([-1.3,7.9],3.3),b.P([-1.3,0.0],2.6),b.P([-8.5,0.0],2.6))
# front (south, y=-17.9): triple window left, double door right-of-center, single right
openings(b,[-1.5,-17.95],[12.4,-17.75],[0.14,0.20,0.26],1.5,3.2,w=0.55,normal=[0,-1])
opening(b,[-1.5,-17.95],[12.4,-17.75],0.82,1.5,3.2,w=0.8,normal=[0,-1])
opening(b,[-1.5,-17.95],[12.4,-17.75],0.58,0.9,3.2,w=1.5,mat="door",normal=[0,-1])
# engaged portico: pediment, columns, 7-riser stoop (photo)
for dx in [-1.1,1.1]:
    b.box("trim",6.6+dx,-18.55,0.9,3.7,0.28,0.28)
b.tri("trim",b.P([5.2,-18.6],3.7),b.P([8.0,-18.6],3.7),b.P([6.6,-18.6],4.55))
b.quad("roof",b.P([5.2,-18.6],3.7),b.P([6.6,-18.6],4.55),b.P([6.6,-17.8],4.55),b.P([5.2,-17.8],3.7))
b.quad("roof",b.P([6.6,-18.6],4.55),b.P([8.0,-18.6],3.7),b.P([8.0,-17.8],3.7),b.P([6.6,-17.8],4.55))
steps(b,6.6,-18.7,[0,-1],width=2.4,top_h=0.9,n=5)
# gable vents pair, in wall gable (not roof slope)
openings(b,[3.5,-18.0],[9.7,-17.85],[0.35,0.65],5.7,6.4,w=0.55,normal=[0,-1])
# long sides: 3 triple-window groups each
for a,c,n in [([-1.55,-17.9],[-1.8,0.2],[-1,0]),([12.4,-17.7],[12.0,6.2],[1,0])]:
    for gc in [0.22,0.5,0.78]:
        openings(b,a,c,[gc-0.035,gc,gc+0.035],1.5,3.2,w=0.55,normal=n)
openings(b,[-8.3,7.7],[-1.6,7.8],[0.3,0.7],1.3,2.4,w=0.8,normal=[0,1])
b.box("brick",5.45,3.5,7.2,9.3,0.85,0.85)   # square brick chimney, center rear
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "1.5 story steep gable eave 4.1m ridge 8.6m, raised foundation 0.9m; Overture 5.13m between eave and ridge",
 [("wood shingle siding, dark weathered","nomination text","Exterior siding is wood shingle"),
  ("shingle roof, grey","photo p.1","steep pitched gable roof"),
  ("concrete foundation/stoop","nomination text","seven riser concrete stoop"),
  ("brick chimney","nomination text","square soft fired brick chimney")],
 ["Footprint 380m2 includes NW lean-to/addition tab beyond 1937 hall; tab lowered, main rectangle retained",
  "Classical portico simplified to pediment+columns; metal lean-to siding not distinguished",
  "Basement access shed on left side not separately modeled"],
 True,"380m2 L: main 13.9x24.1m rectangle plausible hall, NW tab is extra lean-to/addition mass beyond 1937 hall",
 "fixed",["Wall-material south gable with vents in gable, true steep gable roof",
          "Portico pediment, columns, double door and stoop steps",
          "Triple-window groups front and both long sides; NW tab lowered with shed roof"],AZ)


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
