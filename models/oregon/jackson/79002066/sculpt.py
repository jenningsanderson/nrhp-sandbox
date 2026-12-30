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
 {'gersId':'f0480356-c995-4fdb-bb33-6c5a4b64156a','version':3,
  'outline':[[-122.7127054,42.1949603],[-122.7126929,42.1949733],[-122.712683,42.1949901],[-122.7126804,42.19501],[-122.7126831,42.1950305],[-122.7126968,42.1950522],[-122.7127127,42.195067],[-122.7128164,42.1951197],[-122.7128226,42.1951118],[-122.7128659,42.1951348],[-122.7128615,42.1951395],[-122.7129027,42.1951614],[-122.7129288,42.1951334],[-122.7129215,42.1951295],[-122.7129794,42.1950678],[-122.7129897,42.1950721],[-122.713015,42.1950413],[-122.7129745,42.1950199],[-122.7129692,42.1950245],[-122.7128315,42.194946],[-122.712806,42.1949366],[-122.7127765,42.1949346],[-122.7127475,42.1949401],[-122.7127221,42.1949499],[-122.7127054,42.1949603]]},
]
footprints.use(FOOTPRINTS, name='First Baptist Church')
REF="79002066"; AZ=300  # indep: street facade w/ stained panels+door as photo (was apse/rear)
# Evidence: First Baptist Ashland, spare Mission Style, stucco over wood,
# 55x85ft rectangular, rounded apse/rotunda SE end (31x21ft upper, 7 windows;
# lower 55x30, 7 stained windows, 7-sided concrete foundation), 3 corner
# towers ~15x15ft at street corners, main corner tower arched doorways both
# sides, no steeple, shaped/square-topped gabled parapets both street sides,
# central stained-glass panels in arched recesses (2 rows of 3 Hargadine),
# round-arched tower windows, small balconies under 3rd-floor tower windows
# (removed), shingle roof, poured-concrete foundation w/ Norman buttresses
# rising to 2nd floor. Photos c.1911 + 1979: stucco mass, corner tower w/
# pyramidal cap+finial, shaped parapets, big stained panels, arched doors.
b=B(REF,wall=(0.84,0.78,0.68),roof=(0.30,0.26,0.22),trim=(0.92,0.88,0.78),accent=(0.60,0.55,0.48))
b.colors["stained"]=(0.35,0.30,0.45)
cx,cy=b.cx,b.cy; orig=list(b.pts)
b.walls(2.6,mat="accent")                  # concrete foundation/buttress zone
b.walls(8.6,2.4,mat="wall")                # stucco upper
band(b,8.6,9.15,"wall",0.18)               # parapet
# roof behind parapet, ridge NW-SE (long axis)
gable_prism(b,cx-2,cy+1,22,15,8.8,9.7,axis="x",over=0.2,yaw=math.radians(-35))  # indep: roof behind parapet, lower
# apse SE: rounded prism + semicircular sloping roof
prism(b,cx+8.5,cy-4.5,5.2,0,7.6,mat="wall",n=16)
dome(b,cx+8.5,cy-4.5,5.4,7.6,9.6,mat="roof")
for k in range(7):
 ang=math.radians(-80+k*27)
 panel_at(b,cx+8.5+5.25*math.cos(ang),cy-4.5+5.25*math.sin(ang),ang+math.pi/2,3.4,6.4,w=0.85,mat="stained",arch=True)
# three street-corner towers w/ pyramidal caps + finials (photo)
for tx,ty,th in [(-13.5,2.5,12.2),(-5.5,11.5,11.2),(-1.5,-9.5,11.2)]:
 b.box("wall",cx+tx,cy+ty,0,th,4.6,4.6,yaw=math.radians(-35))
 pyramid(b,cx+tx,cy+ty,4.4,4.4,th,th+1.6,mat="roof",yaw=math.radians(-35))  # indep: small pyramidal cap as photo
 b.box("accent",cx+tx,cy+ty,th+1.5,th+2.3,0.18,0.18)
 panel_at(b,cx+tx-1.8,cy+ty-1.8,math.radians(-35),5.6,8.2,w=1.1,arch=True)
 b.box("accent",cx+tx-2.1,cy+ty-2.1,5.2,5.55,1.7,0.5,yaw=math.radians(-35))  # balcony slab
# shaped parapet gables + stained panels on street elevations e18 (SW) e6/e10 (NE)
panels(b,18,3,3.2,7.6,w=2.6,mat="stained",arch=True)
panels(b,6,2,3.2,7.6,w=2.6,mat="stained",arch=True)
panels(b,13,2,3.2,6.8,w=1.2,arch=True)
panels(b,18,1,0.1,2.9,w=1.5,door_at=0,arch=True)
for px,py in [(-6,-7.5),(1,7.5),(-9,8.5)]:
 b.box("wall",cx+px,cy+py,8.8,10.9,4.2,0.55,yaw=math.radians(-35))  # indep: shaped parapet taller/wider, reads on facade
 b.box("wall",cx+px,cy+py,10.9,11.5,2.0,0.55,yaw=math.radians(-35))
 # round oculus in parapet (photo)
 b.box("glass",cx+px-0.4,cy+py-0.4,9.5,10.2,0.7,0.2,yaw=math.radians(-35))
finish(REF,AZ,b,8.6,15.1,
 ["Text: Mission stucco 55x85ft, SE rounded apse w/ 7+7 windows, 3 corner towers 15x15ft, shaped parapets, stained panels in arched recesses, concrete buttressed foundation, shingle roof, no steeple","Photos viewed c.1911/1979: corner tower pyramidal cap+finial, parapet gables w/ oculus, large stained panels, arched doors, balconies"],
 ["Tower plan positions approximated within footprint corners; apse roof simplified dome for semicircular slope"],
 "Footprint 27.6x25.1m rotated, area 388m2 vs text 55x85ft (435m2); apse arc present in footprint east edge, towers composed inside")
