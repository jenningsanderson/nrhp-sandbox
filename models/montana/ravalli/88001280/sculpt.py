"""Allison-Reinkeh House, Hamilton. Text: "two story, wood frame ... Queen Anne";
south "small hip roof over a door" "projecting bay", triple 9/9 in south gable;
west wing "clipped gable", "brick chimney projects from the very center"; east
"two story angle bay", "steep pitched hip" over bay; north "large square bay",
"diamond patterned window" in gable, "one story, hip roof, entry porch"; south
greenhouse enclosure; clapboard, wood shingle roof. Photos pp.1,3: white
clapboard cross-gables, diamond north gable, angle bay, 2 chimneys, porches.
Footprint 128m2 rectangle 9.2x13.9m (bays inside it).
Independent review 2026-12-24: render2 single hip-like roof, angle bay a flat
protrusion with box cap, no cross-gable/diamond/greenhouse. Rebuilt with
intersecting N-S main + E-W cross gables, clipped west wing roof, hip-capped
angle bay, north square bay + diamond, both porches, greenhouse."""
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
 {'gersId':'6243868e-96c1-418d-80c5-069c794b058d','version':2,
  'outline':[[-114.1587843,46.2547968],[-114.1589037,46.2547894],[-114.1588874,46.254664],[-114.1587681,46.2546715],[-114.1587843,46.2547968]]},
]
footprints.use(FOOTPRINTS, name='Allison--Reinkeh House')
from _independent_review_helpers import *
ROOT=_REPO
REF="88001280"; EAVE=6.0; TOTAL=9.4; AZ=315
b=B(REF,wall=(0.90,0.88,0.82),roof=(0.46,0.40,0.34),trim=(0.96,0.94,0.90),accent=(0.50,0.28,0.20))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.39,0.34,0.29)
b.walls(0.5,0,mat="stone"); b.walls(EAVE,0.5)
# main ridge N-S (slight footprint tilt), cross-gable E-W at north, clipped west wing
gable(b,0.2,-1.2,[-0.09,1],14.2,7.6,6.0,9.4)
gable(b,-0.6,3.6,[1,0.09],9.6,6.8,6.0,8.9)
gable(b,-2.6,-4.6,[1,0],5.0,5.6,5.8,7.6,hip_ends=1.4)   # west clipped-gable wing
# east two-story angle bay + steep hip cap
b.box("wall",4.35,0.4,0,6.0,1.7,4.4,yaw=0.09); pyramid(b,4.35,0.4,2.1,4.8,6.0,7.8,yaw=0.09)
openings(b,[5.25,-1.6],[5.05,2.4],[0.3,0.7],1.0,2.6,w=0.85,normal=[1,0])
openings(b,[5.25,-1.6],[5.05,2.4],[0.3,0.7],3.9,5.5,w=0.85,normal=[1,0])
# north square bay + diamond gable window
b.box("wall",0.4,6.15,0,6.0,4.2,1.3)
openings(b,[-1.7,6.85],[2.5,6.85],[0.25,0.5,0.75],1.0,2.6,w=0.8,normal=[0,1])
openings(b,[-1.7,6.85],[2.5,6.85],[0.35,0.65],3.9,5.5,w=0.85,normal=[0,1])
b.quad("glass",b.P([0.4,6.95],7.15),b.P([0.85,6.95],7.6),b.P([0.4,6.95],8.05),b.P([-0.05,6.95],7.6))
# porches: north entry (hip-ish shed on posts), south door porch, greenhouse SE
porch_seg(b,[-4.6,5.3],[-2.2,5.5],[-0.3,1],depth=1.6,h=2.8,posts=3)
opening(b,[-4.6,5.3],[-2.2,5.5],0.5,0,2.5,w=0.95,mat="door",normal=[-0.3,1])
porch_seg(b,[-2.6,-8.55],[-0.2,-8.4],[0,-1],depth=1.5,h=2.8,posts=3)
opening(b,[-2.6,-8.55],[-0.2,-8.4],0.5,0,2.5,w=0.95,mat="door",normal=[0,-1])
b.box("wall",2.9,-8.35,0,2.5,3.2,1.5); b.box("roof",2.9,-8.35,2.5,2.8,3.4,1.7)  # greenhouse
openings(b,[1.5,-9.15],[4.3,-9.0],[0.2,0.5,0.8],0.7,2.3,w=0.7,normal=[0,-1])
# facades: 2 floors; south triple gable window
for a,c,n in [([-4.8,-8.8],[4.4,-8.0],[0,-1]),([-6.0,5.1],[-4.8,-8.8],[-1,0]),
              ([4.4,-8.0],[3.2,5.9],[1,0])]:
    openings(b,a,c,[0.22,0.5,0.78],1.0,2.6,w=0.9,normal=n)
    openings(b,a,c,[0.22,0.5,0.78],3.9,5.5,w=0.9,normal=n)
openings(b,[-2.2,-8.65],[2.2,-8.25],[0.32,0.5,0.68],6.9,8.2,w=0.55,normal=[0,-1])
for x,y,h in [(-0.6,-0.6,10.1),(1.8,3.4,9.7)]:
    b.box("brick",x,y,h-1.8,h,0.7,0.7)
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "2 stories + attic cross-gables; eave 6.0m ridge 9.4m; Overture 4.60m below 2-story eave, not used",
 [("clapboard, painted light","nomination text","Siding is 3in exposure clapboard"),
  ("wood shingle roof","nomination text","The roof has been done with wood shingles"),
  ("rubble stone foundation","nomination text","rubble stone foundation"),
  ("brick chimneys","nomination text","A very old brick chimney projects from the very center of the roof")],
 ["Rectangle footprint contains bays/porches; cross-plan wall articulation inside it simplified",
  "Greenhouse as glass box; imbricated shingle band and spindlework not modeled",
  "Diamond window as flat diamond quad in north gable"],
 False,"128m2 rectangle plausible for 2-story house with bays inside footprint; no oversize/undersize evidence",
 "fixed",["Intersecting main + cross gables and clipped west wing replacing single hip-like roof",
          "Hip-capped east angle bay, north square bay with diamond gable window",
          "North/south porches on posts and south greenhouse"],AZ)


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
