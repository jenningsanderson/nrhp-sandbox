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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'63902120-3620-4eae-8f6a-93b3a37f1828','version':1,
  'outline':[[-124.2143103,43.3678605],[-124.2146272,43.3678605],[-124.2146272,43.3677221],[-124.2142273,43.3677221],[-124.2142273,43.3678123],[-124.2142301,43.3678275],[-124.2142377,43.3678368],[-124.2142453,43.367844],[-124.214255,43.3678502],[-124.2142709,43.3678568],[-124.2142885,43.3678592],[-124.2143103,43.3678605]]},
]
footprints.use(FOOTPRINTS, name='Coos Bay National Bank Building')
from _oregon_helpers import T
from _oregon_tranche1_helpers import prism,cone
from _oregon_finish import finish
REF="89001868";AZ=145
# Text+photos: 1923 Greek Classical bank 50x100, stucco concrete, partial
# rotunda rounded corner paired Ionic columns 3 bays, entablature/attic
# acroteria, Roman arch entry, tripartite upper, north 4 bays/east 1.
b=B(REF,wall=(0.88,0.84,0.74),roof=(0.42,0.40,0.36),trim=(0.96,0.93,0.86),accent=(0.58,0.50,0.40))
b.colors.update({"glass":(0.34,0.43,0.46),"marble":(0.90,0.88,0.84)})
t=T(b,-8.5,-3.8,0)
t.walls(0,0,30.5,15.2,9.6,mat="wall");t.slab(0,0,29.5,14.2,9.9,mat="roof",thick=0.3)
for h0,h1 in [(4.7,5.05),(8.55,9.05),(9.25,10.05)]:
 t.box(0,7.78,h0,h1,31.0,0.42,"trim");t.box(15.43,0,h0,h1,0.42,15.7,"trim")
# rotunda NE
p=t.pt(13.2,5.2);prism(b,p[0],p[1],4.6,0,9.6,mat="wall",n=14);prism(b,p[0],p[1],4.85,9.55,10.05,mat="trim",n=14)
for ang in (-55,-20,20,55):
 import math;x=13.2+4.75*math.sin(math.radians(ang));y=5.2+4.75*math.cos(math.radians(ang))
 t.box(x,y,0.7,8.55,0.62,0.62,"trim");t.box(x,y,8.15,8.65,0.9,0.9,"trim")
t.panel(16.55,8.45,1,1,0.05,4.35,w=2.0,arch=True,mat="door")
t.panel(16.55,8.45,1,1,5.55,8.15,w=2.3)
for x in (-11,-5.5,0,5.5):
 t.panel(x,7.6,0,1,0.65,4.35,w=2.5,arch=True);t.panel(x,7.6,0,1,5.55,8.15,w=2.4)
for y in (-3.5,1.5):
 t.panel(15.25,y,1,0,0.65,4.35,w=2.4,arch=True);t.panel(15.25,y,1,0,5.55,8.15,w=2.3)
for x in (-14.8,10.8):t.box(x,7.75,0.7,9.0,0.9,0.45,"trim")
finish(b,9.6,10.05,["Text Sec.7 + photos: Greek Classical rotunda Ionic columns entablature/attic, arched entry, north/east bays"],["Lost low dome not restored; acroteria simplified","Render1->2 iteration in README.md"],az=AZ,height_note="2 stories attic 10.05m; queue height null")
