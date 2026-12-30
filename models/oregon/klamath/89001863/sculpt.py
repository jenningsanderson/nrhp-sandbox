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
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'20afedd2-932b-4ac3-a04f-92f0ace42631','version':2,
  'outline':[[-121.782079,42.223501],[-121.782118,42.223462],[-121.781986,42.22339],[-121.781816,42.223561],[-121.782073,42.2237],[-121.782147,42.223625],[-121.782079,42.223588],[-121.782135,42.223532],[-121.782079,42.223501]]},
]
footprints.use(FOOTPRINTS, name='Klamath Falls City Library, Old')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="89001863"; AZ=215
# Text+photos: 1926 Period Georgian library, 2 wings joining at NW entrance,
# ~75ft E/S elevations, 30ft wing ends, wire-cut orange-buff brick, flat roof,
# concrete entablature+parapet railing on 4 full-height Ionic pilaster columns
# at entry, 12-beside-12 casements w/ fanlights+scrolled keystones upper,
# smaller 1/1 lower, concrete porch/steps.
b=B(REF, wall=(0.72,0.52,0.34), roof=(0.35,0.33,0.30), trim=(0.72,0.64,0.53), accent=(0.55,0.42,0.30))
b.colors["stone"]=(0.75,0.72,0.66)
b.walls(1.0,mat="stone")             # concrete foundation/basement
b.walls(6.7,1.0,mat="wall")
band(b,6.35,7.05,"trim",0.22)        # concrete entablature/coping
b.flat_roof(7.05)
# upper fanlight windows + lower small, per text counts approx
for idx,n in [(3,7),(2,7),(1,5),(4,3),(0,2)]:
    panels(b,idx,n,3.55,5.95,w=1.35,arch=True)
    panels(b,idx,n,1.25,2.65,w=1.0)
# entrance portico at NW wing junction, edge6 outward NW
a,c=b.edges()[6]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
panels(b,6,1,0.05,3.3,w=1.4,arch=True,doors={0})
for t in (-0.38,-0.13,0.13,0.38):    # four Ionic columns
    x=mx+math.cos(yaw)*t*L+n[0]*2.05; y=my+math.sin(yaw)*t*L+n[1]*2.05
    prism(b,x,y,0.30,0.55,6.35,mat="trim",n=10)
    b.box("trim",x,y,6.35,6.75,0.85,0.85,yaw=yaw)   # volute capital block
b.box("trim",mx+n[0]*1.1,my+n[1]*1.1,6.55,7.25,L*0.98,2.3,yaw=yaw)  # entablature
for t in [i/10-0.45 for i in range(10)]:  # parapet railing balusters
    x=mx+math.cos(yaw)*t*L+n[0]*2.05; y=my+math.sin(yaw)*t*L+n[1]*2.05
    b.box("trim",x,y,7.25,7.95,0.13,0.13)
b.box("trim",mx+n[0]*2.05,my+n[1]*2.05,7.88,8.02,L*0.95,0.16,yaw=yaw)
for i in range(3):                   # porch steps
    b.box("stone",mx+n[0]*(1.5+i*0.45),my+n[1]*(1.5+i*0.45),0,0.55-i*0.16,3.6,0.9,yaw=yaw)
# INDEPENDENT REVIEW fix: arched windows flanking portico on inner notch
# faces e5/e7 were missing (outward() flips on concave L, so panels() would
# bury them); place with true exterior normals SW (e5) / NE (e7).
for idx,nrm in [(5,(-0.59,-0.81)),(7,(0.59,0.81))]:
    a,c=b.edges()[idx]; yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.30,0.70):
        x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        b.box("trim",x+nrm[0]*0.05,y+nrm[1]*0.05,3.46,6.04,1.57,0.14,yaw=yaw)
        b.box("glass",x+nrm[0]*0.10,y+nrm[1]*0.10,3.55,5.95,1.35,0.14,yaw=yaw)
        b.box("trim",x+nrm[0]*0.08,y+nrm[1]*0.08,5.95,6.30,1.0,0.16,yaw=yaw)
        b.box("glass",x+nrm[0]*0.11,y+nrm[1]*0.11,5.95,6.20,0.76,0.16,yaw=yaw)
        b.box("trim",x+nrm[0]*0.05,y+nrm[1]*0.05,1.16,2.74,1.22,0.14,yaw=yaw)
        b.box("glass",x+nrm[0]*0.10,y+nrm[1]*0.10,1.25,2.65,1.0,0.14,yaw=yaw)
finish(b,7.05,8.02,
 ["Text: 1926 Period Georgian, two wings joining at NW entrance, orange-buff brick, flat roof, concrete entablature+railing on 4 Ionic pilaster columns, fanlight casements upper (7 S, 7 E), small lower windows",
  "Photos viewed: NW facade/portico, S+E elevations, arched fanlight window detail, balustrade"],
 ["Leaded muntins/keystones simplified; railing only over portico (photo) not full parapet",
  "Wing-junction entrance placed on NW footprint edge6 per text facing NW"],
 az=AZ,height_note="Overture heightM 6.91 adopted ~entablature; portico railing to 8.02")
