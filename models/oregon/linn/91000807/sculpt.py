# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys,math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from _or4_helpers import *
import footprints
FOOTPRINTS=[
 {'gersId':'282a47b1-6637-4611-8b73-c50b1da981e4','version':2,
  'outline':[[-122.9848014,44.3953731],[-122.9846137,44.3953724],[-122.9846127,44.3955238],[-122.9846636,44.395524],[-122.9846635,44.395547],[-122.9847681,44.3955474],[-122.9847682,44.3955263],[-122.984854,44.3955266],[-122.9848548,44.3954116],[-122.9848012,44.3954114],[-122.9848014,44.3953731]]},
]
footprints.use(FOOTPRINTS, name='First Baptist Church of Brownsville')
REF="91000807"; AZ=20  # indep: tower+front gable as photo
# Evidence: Brownsville Baptist 1906-07, Late Gothic Revival wood frame,
# weatherboard + shingle, cross-gabled steeply pitched wood-shingle roof,
# full ground-level basement (vertical shiplap), asymmetrically placed bell
# tower tucked into corner of front/left wings, 3 sections ~50ft, arched +
# round windows w/ colored glass/tracery on 3 elevations + tower, shingled
# jettied gable tops w/ 3 louvered attic arches, lancet tracery windows w/
# segmented hood molds, small gable porch rear. Photos: white church,
# steep dark roofs, tall spire tower centre-front, round windows in gables.
b=B(REF,wall=(0.92,0.90,0.85),roof=(0.28,0.25,0.23),trim=(0.96,0.95,0.90),accent=(0.55,0.52,0.48))
b.colors["shingle"]=(0.78,0.74,0.68)
cx,cy=b.cx,b.cy
# main nave E-W + transept N-S (cross gable), inside footprint
nave=rect(cx+0.5,cy-2.5,18,12); setpts(b,nave)
b.walls(2.2,mat="accent"); b.walls(6.4,2.0,mat="wall")
gable_prism(b,cx+0.5,cy-2.5,18,12,6.4,10.6,axis="x",over=0.4,gable_mat="shingle")
panels(b,0,4,2.8,5.6,w=1.1,arch=True); panels(b,2,4,2.8,5.6,w=1.1,arch=True)
panels(b,3,2,2.8,5.6,w=1.1,arch=True)  # indep: door_at made 5.6m-tall door; doors separate below
tr=rect(cx+2,cy+1,9,17); setpts(b,tr)
b.walls(2.2,mat="accent"); b.walls(6.4,2.0,mat="wall")
gable_prism(b,cx+2,cy+1,9,17,6.4,10.6,axis="y",over=0.4,gable_mat="shingle")
panels(b,2,2,2.8,5.6,w=1.2,arch=True); panels(b,0,2,2.8,5.6,w=1.2,arch=True)
# round gable windows + louvered attic arches
for gx,gy,yaw in [(cx+9.6,cy-2.5,math.pi/2),(cx-8.6,cy-2.5,math.pi/2),(cx+2,cy+9.6,0),(cx+2,cy-7.6,0)]:
 panel_at(b,gx,gy,yaw,7.3,8.9,w=1.45,mat="glass",arch=True)  # indep: round gable windows enlarged
# bell tower at front-left wing corner: 3 sections to ~15.2m incl spire
tx,ty=cx-4.9,cy-7.0
b.box("wall",tx,ty,0,6.8,3.6,3.6); b.box("shingle",tx,ty,6.8,11.1,3.3,3.3)  # indep: 3rd tower section taller
b.box("trim",tx,ty,11.1,11.45,3.9,3.9)
pyramid(b,tx,ty,2.9,2.9,11.4,15.7,mat="roof")  # indep: spire narrower/steeper
b.box("accent",tx,ty,15.1,15.9,0.14,0.14)
for dx,dy,yaw in [(0,-1.75,0),(0,1.75,0),(-1.75,0,math.pi/2),(1.75,0,math.pi/2)]:
 panel_at(b,tx+dx,ty+dy,yaw,7.6,9.9,w=1.0,arch=True)   # belfry lancets
 panel_at(b,tx+dx*1.03,ty+dy*1.03,yaw,4.6,5.6,w=0.9,arch=True)  # round-ish window
panel_at(b,tx,ty-1.85,0,0.1,2.9,w=1.3,mat="door",arch=True)
# small gable porch rear (north)
b.box("wall",cx+6,cy+6.5,0,2.6,2.4,2.0); gable_prism(b,cx+6,cy+6.5,2.6,2.2,2.6,3.6,axis="y",over=0.25)
finish(REF,AZ,b,6.4,15.9,
 ["Text: Gothic Revival wood frame, cross-gabled steep shingle roof, ground basement shiplap, asymmetric 3-section bell tower ~50ft in wing corner, arched/round tracery windows, shingled jettied gable tops","Photos viewed: white weatherboard, dark steep cross gables, tall spire, round gable windows, arched belfry"],
 ["Overture height 3.7m contradicted by tower ~50ft text; modelled 15.9m","Tracery/hood molds simplified to arched panels"],
 "Footprint 19.3x19.3m area 328m2 with north bump; nave+transept composed inside, tower at SW notch corner")
