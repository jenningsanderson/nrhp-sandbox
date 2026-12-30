"""Haverfield Hospital, Hardin. Text: "1.5-story, cross-shaped ... stucco";
"centrally located front porch, top of the cross, low-pitched gable roof"; "arms
of the cross have a gable-on-hip roof, rear ... gable roof"; porch "massive
square, stuccoed piers", enclosed six-light sash; paired 9/1 first floor, paired
1/1 basement; "shed-roof dormer with four single-light windows along each wing";
south rear "three poured concrete buttresses"; stuccoed chimney east wing.
Photos: front facing north, central gable porch+steps, low wings; rear buttresses
tapered, window band above. Cross footprint 489m2 matches plan; nurses cottage
(contributing #2) not in footprint.
Independent review 2026-12-24: render2 one hip roof over whole cross, porch slab,
dormer boxes on eaves, buttress boxes. Fixed with intersecting N-S + E-W
gable-on-hip roofs, enclosed porch piers/steps, shed dormers, tapered buttresses."""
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
 {'gersId':'4df7ab9f-66e3-4068-a661-975fed883c89','version':4,
  'outline':[[-107.6145645,45.731067],[-107.6145647,45.7309809],[-107.6144172,45.7309807],[-107.614417,45.7310631],[-107.614343,45.731063],[-107.6143427,45.7311753],[-107.6144247,45.7311754],[-107.6144246,45.7312091],[-107.614592,45.7312094],[-107.6145922,45.7311663],[-107.6147048,45.7311665],[-107.6147051,45.7310672],[-107.6145645,45.731067]]},
]
footprints.use(FOOTPRINTS, name='Haverfield Hospital')
from _independent_review_helpers import *
ROOT=_REPO
REF="91000376"; EAVE=3.9; TOTAL=6.4; AZ=225
b=B(REF,wall=(0.89,0.86,0.79),roof=(0.40,0.36,0.32),trim=(0.94,0.92,0.86),accent=(0.45,0.40,0.35))
b.colors['brick']=(0.52,0.30,0.22); b.colors['roof2']=(0.35,0.31,0.28)
b.walls(0.7,0,mat="stone"); b.walls(EAVE,0.7)
gable(b,0.3,-1.3,[0,1],25.3,11.5,EAVE,TOTAL,overhang=0.55)          # front/rear axis
gable(b,-0.9,1.1,[1,0],28.2,11.0,EAVE,TOTAL,overhang=0.55,hip_ends=2.6)  # cross arms gable-on-hip
# enclosed front porch (north, y=11.3): piers, sash band, door, steps, guardrails
for x in [-5.6,5.9]:
    b.box("wall",x,11.55,0,3.9,0.85,0.85)
openings(b,[-6.2,11.35],[6.8,11.35],[0.14,0.28,0.72,0.86],1.2,3.1,w=1.15,normal=[0,1])
opening(b,[-6.2,11.35],[6.8,11.35],0.5,0.7,3.1,w=1.05,mat="door",normal=[0,1])
steps(b,0.3,11.6,[0,1],width=2.2,top_h=0.7,n=4)
for x in [-1.15,1.75]:
    b.box("wall",x,12.15,0,1.25,0.35,1.3)
# wing fronts (north faces of E/W arms): paired windows + basement pairs
for a,c in [([-15.0,6.65],[-6.2,6.65]),([6.8,7.65],[13.2,7.65])]:
    openings(b,a,c,[0.28,0.72],1.2,3.0,w=1.15,normal=[0,1])
    openings(b,a,c,[0.28,0.72],0.15,0.65,w=0.95,normal=[0,1])
# shed dormers on north slopes of each wing, 4 lights each
for cx,cy in [(-10.6,5.2),(10.0,6.2)]:
    b.box("wall",cx,cy,4.15,5.35,4.6,1.1)
    b.quad("roof",b.P([cx-2.5,cy-0.7],5.75),b.P([cx+2.5,cy-0.7],5.75),
           b.P([cx+2.5,cy+0.75],5.35),b.P([cx-2.5,cy+0.75],5.35))
    openings(b,[cx-2.3,cy+0.58],[cx+2.3,cy+0.58],[0.14,0.38,0.62,0.86],4.35,5.15,w=0.65,normal=[0,1])
# wing gable ends + side/rear openings
openings(b,[-15.05,-4.4],[-15.05,6.6],[0.35,0.65],1.2,3.0,w=0.9,normal=[-1,0])
openings(b,[13.25,-4.9],[13.25,7.6],[0.35,0.65],1.2,3.0,w=0.9,normal=[1,0])
openings(b,[-4.1,-14.05],[7.4,-14.05],[0.16,0.3,0.44,0.58,0.72,0.86],2.2,3.5,w=0.8,normal=[0,-1])
openings(b,[-4.1,-14.05],[7.4,-14.05],[0.3,0.7],0.5,1.3,w=0.7,normal=[0,-1])
# three tapered concrete buttresses, south rear (photo p.3)
for x in [-1.8,1.65,5.1]:
    b.tri("stone",b.P([x-0.45,-14.0],0),b.P([x+0.45,-14.0],0),b.P([x,-15.3],0))
    b.quad("stone",b.P([x-0.45,-14.0],0),b.P([x,-15.3],0),b.P([x,-14.15],3.6),b.P([x-0.45,-14.0],3.6))
    b.quad("stone",b.P([x,-15.3],0),b.P([x+0.45,-14.0],0),b.P([x+0.45,-14.0],3.6),b.P([x,-14.15],3.6))
b.box("wall",10.0,-0.6,5.0,7.1,0.9,0.9)   # stuccoed chimney, east wing south of ridge
finish(b,REF,ROOT,record,EAVE,TOTAL,
 "1.5 story Craftsman low-pitched roofs eave 3.9m ridge 6.4m; Overture 4.68m near eave",
 [("stucco walls, light","nomination text","stucco finish throughout"),
  ("asphalt shingle roof","nomination text","asphalt shingles throughout"),
  ("concrete foundation/buttresses","nomination text","three poured concrete buttresses")],
 ["Gable-on-hip approximated by intersecting gables with hip ends; valley flashing not modeled",
  "Nurses cottage (contributing #2) not in matched footprint, excluded",
  "Craftsman brackets/rafter tails and porch sash subdivision simplified"],
 False,"489m2 cross footprint matches cross-shaped plan in text/photos; no mismatch found",
 "fixed",["Intersecting front/rear and cross-arm roofs replacing single hip over cross",
          "Enclosed front porch with massive piers, sash band, steps and guardrails",
          "Shed dormers with 4 lights per wing; tapered rear buttresses; east chimney"],AZ)

# Package fix (2026-12-29): legacy county_package finder checks
# candidate.gltf in this dir first; without it, it fell through to the
# first models-by-gers/*.gltf in the county (wrong building) or failed.
# Copy this building's own model there; geometry unchanged.
import shutil as _shutil
_shutil.copyfile(_REPO / 'models/montana/by-gers/4df7ab9f-66e3-4068-a661-975fed883c89/model.gltf',
                 _Path(__file__).resolve().parent / 'candidate.gltf')
