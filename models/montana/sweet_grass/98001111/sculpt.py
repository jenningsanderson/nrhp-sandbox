"""Harrison Ranch House, Greycliff. Text: "one-and-one-half story Folk Victorian
gable front and wing"; "bay window facing south"; "one story wing ... full-width
porch facing south tucked into the L shaped plan"; "Roofs have a moderate 8:12
pitch"; "narrow gable roofed wall dormer projects from the west side"; "four-inch
wood clapboard"; "Three brick chimneys"; sandstone foundation. Photos pp.1,3:
white clapboard, tall gable-front block west with south bay, lower wing east with
screened porch, west dormer, chimneys on ridges. Footprint L 13.0x14.5m, 151m2.
Independent review 2026-12-24: render2 was single-height extrusion under a
hip-like fan roof, floating porch slab, dormer a white box. Rebuilt as stepped
1.5st block / 1st wing / 1st north addition with true gables."""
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
 {'gersId':'68eba67a-988a-4dd2-8618-1f8bd32758f0','version':4,
  'outline':[[-109.7829765,45.7875492],[-109.7830408,45.7875484],[-109.7830423,45.7876053],[-109.7831415,45.7876041],[-109.7831382,45.7874743],[-109.7829746,45.7874763],[-109.7829765,45.7875492]]},
]
footprints.use(FOOTPRINTS, name='Harrison, Waborn (Wabe) and Sarah E., Ranch House')
from _independent_review_helpers import *
ROOT=_REPO
REF="98001111"; EAVE=4.8; TOTAL=7.2; AZ=315
b=B(REF,wall=(0.88,0.86,0.80),roof=(0.42,0.38,0.33),trim=(0.95,0.93,0.88),accent=(0.45,0.25,0.18))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.36,0.32,0.28)
b.walls(0.5,0,mat="stone"); b.walls(3.1,0.5)          # foundation; 1st wing/addition
b.box("wall",-4.3,-3.0,3.1,4.8,6.6,9.2)               # 1.5st block upper, west
gable(b,-4.3,-3.0,[0,1],9.2,6.6,4.8,7.2)              # gable-front ridge N-S
gable(b,2.1,-3.45,[1,0],6.4,8.1,3.1,5.0)              # east wing ridge E-W
gable(b,-3.95,3.65,[0,1],6.3,7.7,3.1,5.3)             # north addition
b.box("wall",-4.3,-8.0,0,2.9,2.7,1.1); pyramid(b,-4.3,-8.0,3.1,1.5,2.9,3.9)  # south bay
openings(b,[-5.6,-8.55],[-3.0,-8.55],[0.28,0.72],0.9,2.5,w=0.85,normal=[0,-1])
opening(b,[-5.6,-7.6],[-3.0,-7.6],0.5,4.9,6.1,w=0.8,normal=[0,-1])
porch_seg(b,[-0.8,-7.55],[5.0,-7.45],[0,-1],depth=1.7,h=2.65,posts=5)  # screened porch
openings(b,[-0.8,-7.55],[5.0,-7.45],[0.2,0.5,0.8],0.9,2.4,w=0.95,normal=[0,-1],door_t=0.2)
opening(b,[5.2,-7.5],[5.0,0.6],0.5,0.9,2.4,w=0.95,normal=[1,0])
openings(b,[-7.6,-7.6],[-7.8,6.7],[0.18,0.42,0.72],0.9,2.4,w=0.9,normal=[-1,0])
openings(b,[-7.8,6.7],[-0.1,6.8],[0.3,0.7],0.9,2.4,w=0.9,normal=[0,1])
b.box("wall",-7.85,-0.6,3.4,5.2,0.9,1.5); gable(b,-7.85,-0.6,[1,0],1.3,1.7,5.2,5.9,overhang=0.15)
opening(b,[-8.3,-1.3],[-8.3,0.1],0.5,3.8,5.0,w=0.7,normal=[-1,0])     # west dormer
for x,y,h in [(-4.3,-0.5,7.9),(2.1,-3.45,5.7),(-3.95,4.6,6.0)]:
    b.box("brick",x,y,h-1.7,h,0.65,0.65)
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "1.5-story block eave 4.8m, 8:12 ridge 7.2m; wing/addition 1-story eave 3.1m; no Overture height",
 [("clapboard walls, painted light","nomination text","four-inch wood clapboard"),
  ("wood shingle roof (main), asphalt wing","nomination text","Roofing on the one-and-one-half story portion is wood shingle"),
  ("sandstone foundation","nomination text","rests on a sandstone foundation"),
  ("brick chimneys x3","nomination text","Three brick chimneys project from the ridge")],
 ["Bay/porch extents inferred from photos; porch screening as posts+roof, no screen mesh",
  "Root cellar (contributing structure) west of house not in footprint, not modeled",
  "North addition east porch simplified"],
 False,"151m2 L footprint matches gable-front-and-wing + north addition plan; no mismatch found",
 "fixed",["Stepped 1.5st/1st/1st masses replacing single-height extrusion",
          "True N-S and E-W gables replacing hip-like fan roof",
          "South bay+pyramid cap, porch on posts, west gable dormer, ridge chimneys"],AZ)

# 2026-12-29 county-package redo (98001111 — Harrison, Waborn (Wabe) and Sarah E., Ranch House): finish() above writes this
# building to a by-gers/models-by-gers path the legacy package lookup does
# not select (it would take the first county models-by-gers/*.gltf, i.e.
# another building, or fail). Also write this sculpt's own final geometry
# as candidate.gltf beside sculpt.py. Geometry and quality verdict are
# unchanged; legacy single-stage, no fabricated stages 1-2.
b.write(Path(__file__).parent / "candidate.gltf")
