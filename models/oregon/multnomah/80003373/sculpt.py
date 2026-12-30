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
 {'gersId':'55147615-4a6f-43c4-b67c-470c07365ceb','version':1,
  'outline':[[-122.6612059,45.5214344],[-122.6612071,45.5212944],[-122.6608892,45.5212931],[-122.6608886,45.5213633],[-122.660888,45.5214331],[-122.6610469,45.5214338],[-122.6612059,45.5214344]]},
]
footprints.use(FOOTPRINTS, name='Osborn Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="80003373"; AZ=125
# Evidence: 1893 Osborn Hotel, 50x85ft rectangle (footprint 15.5x24.9m matches),
# 3 stories+full basement+low attic, load-bearing brick, Italianate/Second Empire,
# stucco pilasters, slanted corner bay (belvedere removed), pent-roof cornice
# between 1st/upper, string cornices, pent-roofed upper cornice on coved scroll
# brackets, segmental 2nd windows w/ hood moulds+keyblocks, square 3rd windows,
# built-up asphalt sloping roof to rear, brick chimneys N parapet, fire escapes
# front+north. Photos 1of7 NE view, 2of7 south, 3of7 north cornice detail.
b=B(REF, wall=(0.74,0.64,0.53), roof=(0.42,0.38,0.34), trim=(0.52,0.44,0.36), accent=(0.25,0.22,0.20))
b.colors["glass"]=(0.20,0.26,0.30)
EAVE=11.9
b.walls(EAVE)
band(b,4.15,4.65,"trim",0.22)          # pent cornice over ground floor
band(b,5.35,5.55,"trim",0.10); band(b,8.15,8.35,"trim",0.10)  # string cornices
band(b,8.65,8.82,"trim",0.08)
band(b,EAVE,12.65,"trim",0.38)         # bracketed upper cornice
# mansardic parapet / pent roof sloping in to flat built-up roof
b.box("roof",0,-2.2,13.35,13.55,23.6,14.4)  # flat built-up roof inset behind parapet
for i in range(len(b.pts)):
    a,c=b.edges()[i]; n,L=b.outward(a,c)
    a2=[a[0]-n[0]*0.75,a[1]-n[1]*0.75]; c2=[c[0]-n[0]*0.75,c[1]-n[1]*0.75]
    b.quad("roof",b.P(a,12.65),b.P(c,12.65),b.P(c2,13.5),b.P(a2,13.5))  # mansardic pent parapet slope
# pilasters on east+north principal elevations
# independent review: text = three bays bounded by pilasters per elevation,
# not four fins per half-edge (render2 read as vertical fins)
for idx,ts in ((2,(0.03,0.68)),(3,(0.35,)),(4,(0.03,0.67)),(5,(0.33,0.97))):  # 3-bay divisions E+N
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in ts:
        x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t
        b.box("trim",x+n[0]*0.06,y+n[1]*0.06,4.65,EAVE,0.62,0.14,yaw=yaw)
# openings: east (2,3) 3 bays each half; north (4,5) long elevation
for idx,cnt in ((2,3),(3,3),(4,5),(5,5)):
    panels(b,idx,cnt,0.45,3.45,w=1.30)                    # storefronts
    panels(b,idx,cnt,5.95,7.95,w=0.95,arch=True)         # segmental 2nd
    panels(b,idx,cnt,9.15,11.05,w=0.90)                  # square 3rd
# south (1) plainer, west (0) rear sparse
panels(b,1,6,5.95,7.95,w=0.95,arch=True); panels(b,1,6,9.15,11.05,w=0.90)
panels(b,1,4,0.6,3.4,w=1.4)
panels(b,0,3,5.95,7.95,w=0.95,arch=True); panels(b,0,3,9.15,11.05,w=0.90)
# slanted NE corner bay, belvedere removed (photo: chamfered corner windows)
b.box("wall",11.95,5.05,4.65,EAVE,1.65,1.65,yaw=math.pi/4)
b.box("glass",12.98,6.08,5.95,7.95,0.9,0.18,yaw=math.pi/4)  # proud of bay diagonal face (was buried)
b.box("glass",12.98,6.08,9.15,11.05,0.9,0.18,yaw=math.pi/4)
# fire escapes front(east)+north: platforms/rails (photo 1)
for idx in (3,4):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    mx,my=(a[0]+c[0])/2+n[0]*0.75,(a[1]+c[1])/2+n[1]*0.75
    for h in (5.5,8.7):
        b.box("accent",mx,my,h,h+0.07,4.2,1.15,yaw=yaw)
        # open rail: top+mid rails and posts, not a solid slab (render2)
        for rh in (h+0.55,h+1.02):
            b.box("accent",mx+n[0]*0.6,my+n[1]*0.6,rh,rh+0.06,4.6,0.06,yaw=yaw)
        for dt in (-2.1,-1.05,0,1.05,2.1):
            d=[(c[0]-a[0])/L,(c[1]-a[1])/L]
            b.box("accent",mx+n[0]*0.6+d[0]*dt,my+n[1]*0.6+d[1]*dt,h,h+1.05,0.07,0.07,yaw=yaw)
# brick chimneys at north parapet
for x in (-8.5,-1.0,6.5): b.box("brick",x,4.9,12.4,14.3,0.9,0.9)
finish(b,EAVE,14.3,
 ["Text Sec7: 50x85ft rectangle 3 stories+basement+low attic (footprint 15.5x24.9m matches); load-bearing brick Italianate/Second Empire; stucco pilasters; slanted corner bay, belvedere removed; pent cornice between 1st/upper; string cornices; pent-roofed upper cornice on coved scroll brackets; segmental 2nd windows hood moulds/keyblocks; square 3rd; asphalt roof sloping rear; N parapet chimneys; fire escapes front+north",
  "Photos viewed (7): NE corner view storefronts+corner bay+fire escape, south elevation plain with billboard, north cornice bracket detail, interiors"],
 ["Ground-floor storefronts altered (text) - modelled as generic storefront openings, original segmental sash lost",
  "Overture heightM 16.2 exceeds 3-story+parapet form in photos/text; modelled total 14.3 to chimney, eave 11.9 - lidar height unexplained, flagged",
  "Belvedere omitted as removed before nomination; corner bay simplified"],
 az=AZ,height_note="Eave 11.9/parapet 13.55 from 3 stories+low attic in text/photos; Overture heightM 16.2 conflicts, not adopted")
