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
 {'gersId':'dd11d549-c4c0-4e6a-82c7-f19309bac595','version':1,
  'outline':[[-123.0926268,44.051542],[-123.0926264,44.0514012],[-123.0921879,44.0514019],[-123.0921883,44.0515426],[-123.0926268,44.051542]]},
]
footprints.use(FOOTPRINTS, name='Smeede Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="74001691"; AZ=-60
# Evidence: Smeede (Baker's) Hotel 1884-85, 3-story brick, 52ft front x 65ft
# deep, later extended rear/east through block (footprint 15.6 x 35.1m).
# Five-bay facade round-arch windows, radiating voussoirs/corbelled hoods;
# side elliptic arch heads; 2/2 sash; brick flues above side walls.
# 1892: stuccoed facade, cast-iron corner pilasters, elaborate metal cornice
# dentil course + bracketed pediment over central bay; sheet-metal canopy
# over front entrance; balcony centre (photo). Photo: pale stucco front,
# dark brick side, arched ground openings, HOTEL lettering (not modelled).
b=B(REF, wall=(0.50,0.34,0.28), roof=(0.32,0.30,0.28), trim=(0.88,0.84,0.76), accent=(0.35,0.33,0.30))
b.colors["glass"]=(0.20,0.26,0.30); b.colors["stone"]=(0.82,0.79,0.72)
b.walls(11.4)                                   # footprint-rooted brick block
a,c=b.edges()[0]; n,L=b.outward(a,c)            # west front (Willamette)
a2=[a[0]+n[0]*0.07,a[1]+n[1]*0.07]; c2=[c[0]+n[0]*0.07,c[1]+n[1]*0.07]
b.quad("stone",b.P(a2,0),b.P(c2,0),b.P(c2,11.4),b.P(a2,11.4))  # 1892 stucco facade
band(b,4.25,4.6,"trim",0.14)                    # belt above ground floor
band(b,11.4,12.05,"trim",0.28)                  # elaborate metal cornice/dentils
b.flat_roof(11.4,overhang=0.1)
panels(b,0,5,0.35,3.7,w=1.55,arch=True,doors=(2,))   # arched ground openings
panels(b,0,5,5.0,7.55,w=1.05,arch=True)              # 2nd: 5 round-arch bays
panels(b,0,5,8.35,10.9,w=1.05,arch=True)             # 3rd
for idx in (1,3):                               # side elevations, elliptic arches
    panels(b,idx,9,5.0,7.4,w=1.0,arch=True)
    panels(b,idx,9,8.35,10.75,w=1.0,arch=True)
    panels(b,idx,7,0.6,3.4,w=1.2,arch=True)
panels(b,2,4,5.0,7.4,w=1.0,arch=True); panels(b,2,4,8.35,10.75,w=1.0,arch=True)
for pt in (a,c):                                # cast-iron corner pilasters
    b.box("accent",pt[0]+n[0]*0.15,pt[1]+n[1]*0.15,0,11.4,0.5,0.5)
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
# bracketed pediment over central bay (triangle, west face)
b.tri("trim",[mx+n[0]*0.45,12.0,-(my-3.2+n[1]*0.45)],[mx+n[0]*0.45,12.0,-(my+3.2+n[1]*0.45)],[mx+n[0]*0.45,14.0,-(my+n[1]*0.45)])  # indep: pediment proud of cornice, photo scale
b.box("accent",mx+n[0]*1.0,my+n[1]*1.0,3.95,4.15,2.0,5.6)   # sheet-metal entrance canopy
b.box("accent",mx+n[0]*0.75,my+n[1]*0.75,4.62,4.78,1.5,3.4) # centre balcony slab
b.box("accent",mx+n[0]*1.45,my+n[1]*1.45,4.78,5.55,0.08,3.4) # balcony rail
for x in (-6,4,14):                             # brick flues above side walls
    b.box("wall",x,-9.0,11.0,12.35,0.7,0.7); b.box("wall",x,5.9,11.0,12.35,0.7,0.7)  # indep: flues smaller
finish(b,11.4,14.0,
 ["Text: 1884-85 3-story brick hotel 52ft front, extended rear through block; 5-bay round-arch facade, elliptic side arches, 2/2 sash, brick flues; 1892 stucco facade, cast-iron corner pilasters, dentil metal cornice + bracketed central pediment; entrance canopy",
  "Nomination photo viewed: pale stucco front vs dark brick side, tall arched bays, arched ground floor, centre balcony, pediment/cornice"],
 ["HOTEL/SMEEDE lettering and sign not modelled; rear extension fenestration inferred from side rhythm (text: 2nd/3rd side elevations exposed)"],
 az=AZ,height_note="No Overture height; 3 stories + cornice/pediment from text/photo proportions, eave 11.4 total 14.0")
