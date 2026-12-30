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
 {'gersId':'4497c044-e128-4511-8b73-53cedea42372','version':1,
  'outline':[[-123.3456134,43.2069507],[-123.3458286,43.2070333],[-123.3459219,43.2069042],[-123.3459306,43.2068616],[-123.3459041,43.2068321],[-123.3457924,43.2067891],[-123.3457421,43.2067939],[-123.3457051,43.2068238],[-123.3456134,43.2069507]]},
]
footprints.use(FOOTPRINTS, name='First Presbyterian Church of Roseburg')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="88001162"; AZ=145  # north/Lane facade + NE tower, photo 2 viewpoint
# Text/photos: 1909 Late Gothic Revival, red brick + grey concrete string
# courses/sills/headmoldings, 2-story rectangular 58x70ft, hip roof, rounded
# SE/SW corners (footprint chamfers e3/e6), cross-axial parapet gables,
# 3-story NE bell tower (main Lane St entrance, louvered lancet belfry,
# battlements, corner buttresses w/ weatherings), 2-story east stair tower
# battlemented, pointed-arch stained glass (purple/red/blue), pier buttresses,
# bull's-eye windows over E/N entrances, concrete watertable belt.
b=B(REF, wall=(0.55,0.28,0.22), roof=(0.30,0.28,0.27), trim=(0.62,0.60,0.56), accent=(0.48,0.24,0.19))
b.colors["glass"]=(0.30,0.30,0.48)  # indep review: mute purple; b.colors["brick"]=(0.55,0.28,0.22)
b.walls(0.9,mat="trim")                 # cement-plaster foundation/watertable
b.walls(7.8,0.85,mat="wall")
band(b,0.85,1.25,"trim",0.12)           # watertable belt
band(b,4.1,4.4,"trim",0.10)             # string course
band(b,7.45,7.85,"trim",0.14)           # corbelled eaves course
b.gable_roof(7.8,9.7,hip=True)  # render1: ridge lowered, hip read as plateau         # hip roof (text)
# tall pointed-arch stained windows on principal elevations
panels(b,0,4,1.9,6.9,w=1.35,arch=True)  # north (Lane)
panels(b,7,3,1.9,6.9,w=1.35,arch=True)  # east (Jackson)
panels(b,1,4,1.9,6.9,w=1.25,arch=True)  # west
panels(b,4,3,1.9,6.9,w=1.25,arch=True)  # south
# pier buttresses between bays, north+east
for idx in (0,7):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for t in (0.3,0.5,0.7):  # indep review: between window bays (was overlapping), stepped+attached
        x,y=a[0]+(c[0]-a[0])*t+n[0]*0.18,a[1]+(c[1]-a[1])*t+n[1]*0.18
        b.box("accent",x,y,0,3.4,1.15,0.85,yaw=yaw)
        b.box("trim",x,y,3.4,3.68,1.25,0.95,yaw=yaw)   # weathering
        x2,y2=a[0]+(c[0]-a[0])*t+n[0]*0.10,a[1]+(c[1]-a[1])*t+n[1]*0.10
        b.box("accent",x2,y2,3.68,6.7,0.95,0.62,yaw=yaw)
        b.box("trim",x2,y2,6.7,7.0,1.05,0.72,yaw=yaw)
# cross-axial parapet gables: north + east centres
for idx in (0,7):
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    mx,my=(a[0]+c[0])/2+n[0]*0.16,(a[1]+c[1])/2+n[1]*0.16
    # indep review: parapet gable in wall plane rising through eave (photos 1,3), was small dormer on roof slope
    b.box("wall",mx,my,6.6,9.1,5.4,0.6,yaw=yaw)
    cs,sn=math.cos(yaw),math.sin(yaw)
    p=lambda dx,h:[mx+dx*cs,h,-(my+dx*sn)]
    b.tri("wall",p(-2.7,9.1),p(2.7,9.1),p(0,10.7))
    b.box("trim",mx+n[0]*0.18,my+n[1]*0.18,7.9,8.7,0.95,0.35,yaw=yaw)  # bull's-eye surround
    b.box("glass",mx+n[0]*0.30,my+n[1]*0.30,8.05,8.55,0.62,0.2,yaw=yaw)
# NE bell tower at east vertex, aligned to north edge; battlements, lancets
tx,ty=12.6,7.0; yaw=math.atan2(9.1,-17.5)
b.box("wall",tx,ty,0,12.4,5.2,5.2,yaw=yaw)
b.box("trim",tx,ty,8.6,9.0,5.5,5.5,yaw=yaw)   # midwall course
b.box("wall",tx,ty,12.4,13.0,5.5,5.5,yaw=yaw)
for k in range(8):                              # battlements
    ang=yaw+k*math.pi/4
    b.box("wall",tx+2.55*math.cos(ang),ty+2.55*math.sin(ang),13.0,13.75,0.85,0.5,yaw=ang)
for dx,dy in [(2.65,0),(-2.65,0),(0,2.65),(0,-2.65)]:  # louvered lancet belfry
    cs,sn=math.cos(yaw),math.sin(yaw)
    x,y=tx+dx*cs-dy*sn,ty+dx*sn+dy*cs
    b.box("accent",x,y,9.6,12.1,1.15,0.18,yaw=yaw+(0 if dy else math.pi/2))
b.box("door",tx+1.9,ty+1.9,0.05,3.1,1.5,0.2,yaw=yaw+math.pi/4)  # Lane entrance
# east stair tower, 2-story battlemented, mid-east edge
a,c=b.edges()[7]; n,L=b.outward(a,c); yaw7=math.atan2(c[1]-a[1],c[0]-a[0])
sx,sy=(a[0]+c[0])/2+n[0]*0.6,(a[1]+c[1])/2+n[1]*0.6
b.box("wall",sx,sy,0,9.6,3.7,3.7,yaw=yaw7)
b.box("trim",sx,sy,6.4,6.75,3.95,3.95,yaw=yaw7)
for k in range(8):
    ang=yaw7+k*math.pi/4
    b.box("wall",sx+1.8*math.cos(ang),sy+1.8*math.sin(ang),9.6,10.25,0.7,0.42,yaw=ang)
b.box("glass",sx+n[0]*1.9,sy+n[1]*1.9,3.2,6.1,1.1,0.18,yaw=yaw7)
finish(b,7.8,13.75,
 ["Text S.7: 1909 Late Gothic Revival red brick/grey concrete, 2-story 58x70ft hip roof, rounded SE/SW corners, cross-axial parapet gables, 3-story NE bell tower w/ battlements+louvered lancets+buttresses, 2-story east stair tower, pointed-arch stained glass, watertable belt, bull's-eyes",
  "Photos 1-4 viewed: brick massing, twin battlemented towers, large arched windows, parapet gables, low hip roof"],
 ["Tower plan positions approximated from footprint vertices/edges + photos; stained-glass leading not modelled",
  "Render1 check: tower/hip proportions vs photo"],
 az=AZ, height_note="No Overture height; eave 7.8/tower 13.75 from 2-story+3-story tower text and photo proportions")
