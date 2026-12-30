# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'ec8fb6f9-5ccf-424f-a5b3-4a7822162822','version':1,
  'outline':[[-117.0321735,45.1627141],[-117.0322911,45.1627733],[-117.0323747,45.1626908],[-117.0322571,45.1626316],[-117.0321735,45.1627141]]},
]
footprints.use(FOOTPRINTS, name='Lick Creek Guard Station')
from _oregon_helpers import T
from _oregon_finish import finish
REF="86000844"; AZ=220
# Evidence (text read, photos viewed): Lick Creek Guard Station district,
# 5 contributing CCC buildings: Guard Station/Office #1031, Residence
# #1030, Garage #1515, Gas House #2505, Barn #2405. Office: rectangular
# 1.5-story wood frame, concrete foundation, wood-shingle medium gable
# roof, projecting eaves/exposed rafters, semilunate shiplap to eaves,
# vertical board-and-batten gable ends + porch pediment, 6/6 sash, main
# entry under offset gable porch on 2 peeled log posts, west gable end
# main facade, fieldstone interior chimney. Photo 11 (Office #1031,
# caption p12): light shiplap, pale board-batten gable, offset porch,
# dark shingle roof. Other photos: residence w/ stone end chimney,
# gambrel barn, garage, gas house.
# FOOTPRINT: single 11.3x11.2m square (129m2) for a 5-building district;
# queue evidence cannot assign it to a specific contributing building
# (square fits none of the rectangular cabins/barn well). Namesake
# Office modelled rooted in footprint; HELD for building assignment.
b=B(REF, wall=(0.66,0.59,0.49), roof=(0.40,0.34,0.28), trim=(0.80,0.74,0.64), accent=(0.45,0.36,0.27))
b.colors["glass"]=(0.26,0.33,0.37); b.colors["stone"]=(0.52,0.50,0.47)
# local frame along footprint diagonal NE; gable axis u, main facade -u (SW,
# text west gable end approximated to footprint orientation)
t=T(b, b.cx, b.cy, 45)
EAVE=3.1; RIDGE=5.3
t.box(0,0,0,0.4,10.6,7.6,mat="stone")                 # concrete foundation
t.walls(0,0,10.4,7.4,EAVE,h0=0.35,mat="wall")         # semilunate shiplap
t.gable(0,0,10.4,7.4,EAVE,RIDGE,axis="u",over=0.42,gable_mat="trim")
# Independent review: photo walls read as strong horizontal semilunate
# shiplap with pale vertical board-and-batten gables; render2 walls were
# blank tan. Add shiplap shadow bands on long sides + batten strips on
# both gable triangles and porch pediment.
for h in (0.85,1.35,1.85,2.35,2.85):
    t.box(0,3.72,h,h+0.07,10.4,0.06,mat="accent")
    t.box(0,-3.72,h,h+0.07,10.4,0.06,mat="accent")
for gu in (-5.22,5.22):
    for gv in (-2.4,-1.2,0.0,1.2,2.4):
        top=RIDGE-0.25-abs(gv)*0.55
        t.box(gu,gv,EAVE,top,0.07,0.14,mat="accent")
# windows 6/6: sides + gable ends (photo)
t.row("+v",0,0,10.4,7.4,3,1.1,2.5,w=0.8)
t.row("-v",0,0,10.4,7.4,3,1.1,2.5,w=0.8)
t.row("+u",0,0,10.4,7.4,2,1.05,2.55,w=0.9)
t.panel(-5.2,1.9,-1,0,1.05,2.55,w=0.9)                # main facade window
t.panel(-5.2,0,-1,0,3.55,4.45,w=0.75)                 # gable window
t.panel(5.2,0,1,0,3.55,4.45,w=0.75)
# offset gable porch on main facade: pediment, log posts, plank platform/steps
t.box(-5.95,-1.55,0.05,0.42,1.7,2.9,mat="accent")     # plank platform, grounded (indep. review: was floating slab)
for v in (-2.85,-0.25): t.box(-6.65,v,0.0,2.62,0.26,0.26,mat="accent")  # peeled log posts to ground
# porch gable roof (ridge along u) + board-batten pediment
b.quad("roof",t.P(-6.95,-3.25,2.62),t.P(-5.05,-3.25,2.95),t.P(-5.05,-1.55,3.75),t.P(-6.95,-1.55,3.42))
b.quad("roof",t.P(-5.05,0.15,2.95),t.P(-6.95,0.15,2.62),t.P(-6.95,-1.55,3.42),t.P(-5.05,-1.55,3.75))
b.tri("trim",t.P(-6.8,-3.05,2.62),t.P(-6.8,-0.05,2.62),t.P(-6.8,-1.55,3.42))
t.panel(-5.2,-1.55,-1,0,0.05,2.2,w=0.92,mat="door")   # entry under porch, offset
for i in range(3): t.box(-6.95-i*0.3,-1.55,0.0,0.36-i*0.11,0.32,1.5,mat="accent")  # 3 plank steps (text)
# fieldstone chimney, north slope below ridgeline (text)
t.box(1.8,1.15,RIDGE-1.5,RIDGE+0.55,0.75,0.75,mat="stone")
finish(b, EAVE, RIDGE+0.55,
 ["Text: district of 5 CCC buildings; Office #1031 rectangular 1.5-story wood frame, concrete foundation, wood-shingle medium gable projecting eaves, semilunate shiplap, board-batten gables/porch pediment, 6/6 sash, offset gable porch on 2 peeled log posts at west gable main facade, fieldstone chimney",
  "Photos viewed: Office (light shiplap, pale batten gable, offset porch, dark shingles), Residence w/ stone end chimney, gambrel Barn, Garage, Gas House - captions confirm identities"],
 ["HELD: single square 11.3x11.2m footprint for 5-building district cannot be assigned to a specific contributing building from queue evidence; namesake Office modelled rooted in footprint at cabin proportions (10.4x7.4m inside footprint)",
  "Other 4 contributing buildings not in this GERS packet",
  "Heights from 1.5-story text + photo proportion; no Overture height"],
 held=True, held_reason="district footprint unassigned to specific contributing building; verify which building GERS ec8fb6f9 represents before publishing",
 mismatch="129m2 square vs rectangular cabin/barn forms in text/photos",
 az=AZ, height_note="1.5 story text; Overture height null")
