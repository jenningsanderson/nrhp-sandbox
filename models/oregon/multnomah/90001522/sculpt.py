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
 {'gersId':'58e1e869-7a8c-4c25-94f8-f2fd4fc8914b','version':1,
  'outline':[[-122.6870612,45.5833319],[-122.6871819,45.5833319],[-122.687182,45.583195],[-122.6870614,45.583195],[-122.6870612,45.5833319]]},
]
footprints.use(FOOTPRINTS, name='Kenton Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="90001522"; AZ=115
# Text+photos viewed: 1910 3-story wood-frame cast-stone (rock-face street
# elevations, smooth side/rear), skim-coated mustard-yellow by 1990; ground
# storefronts on Denver Ave (east, 15.1m edge) with wood cornice over them,
# 7 bays of 1/1 double-hung above (photo), smooth cast-stone lintels, large
# wood/sheetmetal cornice on five consoles at Denver elevation only (none on
# McClellan/south), iron fire escape center of Denver elevation, asphalt roof.
b=B(REF, wall=(0.70,0.58,0.36), roof=(0.25,0.24,0.23), trim=(0.82,0.74,0.58), accent=(0.16,0.16,0.17))
b.walls(12.0)
band(b,0,0.7,"stone",0.06)
# east (Denver) edge3: 4 storefront bays, 7 windows x2 upper floors
panels(b,3,4,0.3,3.6,w=2.6,mat="glass")
for h0,h1 in [(5.0,7.3),(8.6,10.9)]: panels(b,3,7,h0,h1,w=1.05)
# south (McClellan) edge2: 4 bays upper, plain ground openings; north/west sparse
for h0,h1 in [(5.0,7.3),(8.6,10.9)]: panels(b,2,4,h0,h1,w=1.05)
panels(b,2,3,0.3,3.2,w=1.4)
for gx in (-3.4,-0.9,1.6): b.box("glass",gx,-9.32,0.35,3.15,1.5,0.22)
for idx,n in [(0,4),(1,6)]:
    for h0,h1 in [(5.0,7.3),(8.6,10.9)]: panels(b,idx,n,h0,h1,w=1.0)
# wood cornice over storefronts (east+south) and belt at floor lines east
def edge_slab(idx,h,depth=0.45,mat="trim",thick=0.32):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    mx,my=(a[0]+c[0])/2+n[0]*depth/2,(a[1]+c[1])/2+n[1]*depth/2
    b.box(mat,mx,my,h-thick,h,L,depth,yaw=yaw)
edge_slab(3,4.15,0.5); edge_slab(2,4.15,0.4)
edge_slab(3,7.85,0.18,thick=0.22)
# large cornice on five consoles, Denver elevation only
edge_slab(3,12.55,0.85,thick=0.55); edge_slab(3,11.95,0.45,thick=0.3)
a,c=b.edges()[3]; n,L=b.outward(a,c)
for k in range(5):
    t=(k+0.5)/5; x=a[0]+(c[0]-a[0])*t+n[0]*0.35; y=a[1]+(c[1]-a[1])*t+n[1]*0.35
    b.box("trim",x,y,11.25,12.0,0.35,0.7,yaw=math.atan2(c[1]-a[1],c[0]-a[0]))
# plain parapet elsewhere, flat asphalt roof
# INDEP REVIEW: segmented solid roof cap (single slab + far-wall painter sort
# read as open tray/triangle in render2). NOTE footprint itself is only
# 9.4x15.1m vs nomination 100x155ft/15,500sqft parcel -> HELD for rematch.
for _x in (-4.4,-2.2,0.0,2.2):
    for _y in (-7.6,-5.0,-2.4,0.2,2.8,5.2):
        b.box("roof",_x,_y,11.95,12.25,2.25,2.65)
# iron fire escape center east: two platforms + diagonal stair hint
for h in (4.9,8.5):
    b.box("accent",4.35,-1.5,h,h+0.10,0.85,2.7)
    b.box("accent",4.95,-1.5,h+0.12,h+1.0,0.08,3.4)
b.box("accent",4.45,-1.5,0.2,4.9,0.1,0.1)
finish(b,12.0,12.8,
 ["Text S7: 1910 three-story wood-framed cast-stone building with basement; rock-face cast stone at street elevations, smooth at rear/side, later skim-coated and painted mustard yellow; storefronts on Denver Ave ground floor, hotel rooms above; 1/1 double-hung windows with smooth cast-stone lintels; wood cornice over storefronts; large wood/sheetmetal cornice on five consoles at Denver elevation, none on McClellan; iron fire escape center of Denver elevation; asphalt roof",
  "Photos viewed (18pp): east elevation 7 upper bays x2 floors over 4 storefront bays, projecting cornice, central fire escape; south elevation plainer, no cornice; cast-stone block detail"],
 ["Cast-stone block coursing/rock face not modelled (flat mustard skim-coat colour from text); storefront sash simplified; skylight (1924, text) omitted - not visible in photos",
  "Render1: east 7-bay facade + cornice consoles read well; roof parapet tray and south ground openings covered in painter render - flat roof raised over parapet, south openings made prouder, fire-escape platforms slimmed for render2"],
 az=AZ,height_note="Overture heightM 12.8/3 floors adopted as cornice top; eave 12.0 from photo proportions")
