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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'ca797e42-e80f-4fce-94b0-fb412911f23c','version':1,
  'outline':[[-122.683951,45.5155428],[-122.6839066,45.515531],[-122.6836042,45.5154505],[-122.6835847,45.5154454],[-122.6834461,45.5157013],[-122.683652,45.515756],[-122.6836576,45.5157457],[-122.6837094,45.5157595],[-122.6836972,45.515782],[-122.6837627,45.5157994],[-122.6837772,45.5157726],[-122.6838479,45.5156421],[-122.683891,45.5156536],[-122.683951,45.5155428]]},
]
footprints.use(FOOTPRINTS, name='St. James Lutheran Church')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="75001598"; AZ=15
# Text+photo viewed: Late Gothic Revival complex - 1891 chapel, 1908 main
# church coursed ashlar Tenino sandstone, belt course, large stained glass,
# NE tower REMOVED 1951 (absent), 1958 education wing concrete/marble+glass.
b=B(REF,wall=(0.52,0.44,0.36),roof=(0.30,0.27,0.25),trim=(0.68,0.60,0.50),accent=(0.75,0.72,0.66))
b.colors["stained"]=(0.40,0.50,0.58); b.colors["marble"]=(0.85,0.83,0.78)
b.walls(5.0)  # actual complex footprint, sandstone
band(b,2.6,2.95,"trim",0.12)  # carved belt course at eye level (text)
# main church: gable front to east/Park, ridge running west (photo)
yaw=math.atan2(0.36,-0.93)
b.box("wall",6.0,-5.5,0,6.8,20,17,yaw=yaw)  # gable face flush w/ east footprint edge (render1 recessed)
gable_prism(b,6.0,-5.5,20,17,6.8,12.2,axis="x",yaw=yaw)
# chapel (north end), smaller stone gable
b.box("wall",2.0,9.0,0,5.8,16,10,yaw=yaw); gable_prism(b,2.0,9.0,16,10,5.8,9.6,axis="x",yaw=yaw)
# 1958 education-office wing (south): flat roof, marble + full-height glass front
b.box("marble",-8.0,-15.0,0,7.4,15,9,yaw=-0.37); b.box("roof",-8.0,-15.0,7.4,7.7,15.4,9.4,yaw=-0.37)
for k in range(11):  # indep: glass is UPPER band only, marble base+entry below (photo)
    dx=-6.5+k*1.3; cs,sn=math.cos(-0.37),math.sin(-0.37)
    b.box("glass",-8.0+dx*cs-1.64,-15.0+dx*sn-4.23,3.9,7.0,1.05,0.16,yaw=-0.37)
b.box("door",-8.0-1.64,-15.0-4.23,0.2,3.4,3.2,0.18,yaw=-0.37)  # education entry in marble base
# great east stained window + lower paired windows + arched doors (photo)
fx,fy=15.3,-9.1
b.box("trim",fx,fy,4.2,10.6,0.25,3.6,yaw=-0.37); b.box("stained",fx+0.15,fy-0.05,4.5,10.3,0.25,3.0,yaw=-0.37)
for k in (-6.5,-4.8,-1.7,0,1.7,4.8,6.5):  # indep: 2+3+2 lower window row per east photo
    cs,sn=math.cos(-0.37),math.sin(-0.37)
    b.box("stained",fx-k*sn,fy+k*cs,1.7,3.3,0.2,0.85,yaw=-0.37)
b.box("trim",fx+8.2*0.36,fy+8.2*0.93,0,4.6,0.22,2.6,yaw=-0.37); b.box("door",fx+8.2*0.36+0.08,fy+8.2*0.93,0,4.3,0.25,2.2,yaw=-0.37)  # indep: tall arched north door
# buttress strips on gable front + cross at apex
for k in (-7.5,-4.5,4.5,7.5):
    cs,sn=math.cos(-0.37),math.sin(-0.37)
    b.box("trim",fx-k*sn+0.1,fy+k*cs,0,6.8,0.45,0.65,yaw=-0.37)
b.box("trim",fx,fy,11.9,13.8,0.34,0.34); b.box("trim",fx,fy,13.1,13.38,0.34,1.25)  # indep: larger apex cross
for k in (-7.5,7.5):  # gable-shoulder pinnacles per photo
    cs,sn=math.cos(-0.37),math.sin(-0.37); px,py=fx-k*sn,fy+k*cs
    b.box("trim",px,py,6.8,8.0,0.55,0.55); cone(b,px,py,0.42,8.0,8.9,mat="trim",n=4)
finish(b,6.8,13.8,
 ["Text: 1891 chapel + 1908 main church Late Gothic Revival, coursed ashlar Tenino sandstone, cut-stone surrounds, carved belt course, large east/north stained glass; NE tower removed 1951; 1958 education wing reinforced concrete/marble",
  "Photo viewed (looking west): stone gable front with great arched stained window, buttresses, cross apex, lower paired windows, arched door; flat glass/marble education wing to left; no tower"],
 ["Sub-volume split chapel/main/education inferred from footprint shape + photo; roof material not stated, dark inferred"],
 az=AZ,height_note="Overture heightM 10.1 approx eave/ridge scale; gable apex+cross estimated from photo")
