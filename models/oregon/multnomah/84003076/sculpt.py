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
 {'gersId':'656d7d90-a4a4-415d-bfe8-e06abb20c5a3','version':2,
  'outline':[[-122.688273,45.5217528],[-122.688137,45.522006],[-122.688467,45.5220946],[-122.6885528,45.5219323],[-122.6885819,45.52194],[-122.6886317,45.5218475],[-122.688273,45.5217528]]},
]
footprints.use(FOOTPRINTS, name='Commodore Hotel')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="84003076"; AZ=35
# Text/photos: 1927 Art Deco reinforced concrete, 4-story (base + 3 hotel
# floors), 100x100ft quarter block, U-shaped upper plan (footprint NW notch),
# south main facade 7 equal bays, east 7 bays, rounded belt course above
# base w/ pendant cast-stone ornaments, large pilasters defining bays w/
# sculpted birds, frieze diamond-flower band above 4th floor, pilasters
# extend through frieze, buttressed by volutes, capped with balls, corner
# diagonal bird, storefronts/lobby base, paired centre windows, canopy.
b=B(REF, wall=(0.78,0.72,0.64), roof=(0.42,0.40,0.38), trim=(0.86,0.81,0.73), accent=(0.62,0.55,0.46))
b.walls(15.9,mat="wall")
band(b,4.45,4.95,"trim",0.16)           # rounded belt above base
band(b,14.15,15.05,"accent",0.13)       # cast-stone frieze band
band(b,15.55,16.05,"trim",0.15)         # parapet cap
# flat roof as offset-polygon fan at parapet level (render1 fan artifact reduced by parapet band)
_c=[b.cx,15.98,-b.cy]
for _i in range(len(b.pts)):
    _a,_bb=b.pts[_i],b.pts[(_i+1)%len(b.pts)]
    b.tri("roof",_c,b.P(_bb,15.98),b.P(_a,15.98))
# windows: south e5 + east e0, 7 bays x 3 upper floors; base storefronts
for idx in (5,0):
    panels(b,idx,7,0.35,3.9,w=2.1)
    for h0 in (5.6,8.9,12.2):
        panels(b,idx,7,h0,h0+2.15,w=1.25)
# paired centre windows south (extra narrow pair) + lobby entry + canopy
a,c=b.edges()[5]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
b.box("door",mx+n[0]*0.22,my+n[1]*0.22,0.05,3.6,2.2,0.2,yaw=yaw)
b.box("accent",mx+n[0]*1.05,my+n[1]*1.05,3.55,3.8,4.6,2.1,yaw=yaw)  # canopy
# pilaster fins between bays, south+east, through frieze, ball caps
for idx in (5,0):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(8):
        t=k/7; x,y=a[0]+(c[0]-a[0])*t+n[0]*0.30,a[1]+(c[1]-a[1])*t+n[1]*0.30
        # indep review: flush wide pilaster strips (photos 1-2), was protruding sticks w/ chimney caps
        x,y=a[0]+(c[0]-a[0])*t+n[0]*0.10,a[1]+(c[1]-a[1])*t+n[1]*0.10
        b.box("trim",x,y,4.9,16.2,0.95,0.30,yaw=yaw)        # large pilaster
        b.box("accent",x+n[0]*0.10,y+n[1]*0.10,5.15,6.15,0.55,0.28,yaw=yaw)  # bird block
        prism(b,x,y,0.30,16.2,16.75,mat="trim",n=10)       # ball cap (approx)
        b.box("accent",x,y,3.75,4.45,0.5,0.45,yaw=yaw)      # pendant below belt
# secondary elevations: regular casement rows west/north notch
for idx,cnt in [(1,8),(2,5),(4,4)]:
    for h0 in (5.6,8.9,12.2):
        panels(b,idx,cnt,h0,h0+2.0,w=1.05)
    panels(b,idx,cnt,1.0,3.4,w=1.1)
# fire escape east, 2nd bay from right (text): dark stacked balconies
a,c=b.edges()[0]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
b.colors["iron"]=(0.16,0.16,0.17)
for h0 in (5.4,8.7,12.0):
    x,y=a[0]+(c[0]-a[0])*0.78+n[0]*0.48,a[1]+(c[1]-a[1])*0.78+n[1]*0.48
    b.box("iron",x,y,h0,h0+0.08,1.85,0.85,yaw=yaw)  # indep review: deck tight to facade
    b.box("iron",x+n[0]*0.42,y+n[1]*0.42,h0+0.92,h0+1.0,1.85,0.06,yaw=yaw)  # top rail only, was solid slab
    b.box("iron",x+n[0]*0.42,y+n[1]*0.42,h0+0.45,h0+0.51,1.85,0.05,yaw=yaw)
finish(b,15.9,16.75,
 ["Text S.7: 1927 Art Deco concrete 4-story 100x100ft, U-plan, south+east 7-bay facades, rounded belt w/ pendants, bay pilasters w/ sculpted birds, diamond frieze, pilasters through frieze w/ volutes+ball caps, lobby/storefront base, paired centre windows, east fire escape",
  "Photos viewed: SE corner 7-bay elevations, vertical pilaster fins, ball-capped parapet piers, storefront base"],
 ["Sculpted birds/volutes approximated as accent blocks; ball caps as low prisms; neon canopy/signage not modelled",
  "Overture floors=5 vs text 4-story+base; modelled per text"],
 az=AZ, height_note="Overture heightM 17.71; parapet 16.05, pilaster ball caps 16.95, close to heightM")
