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
 {'gersId':'ed3f4f4b-5691-42a3-8d41-9284e433eb9a','version':2,
  'outline':[[-123.0356377,44.9385559],[-123.0351383,44.9384321],[-123.0349979,44.938716],[-123.0350696,44.9387338],[-123.0350599,44.9387533],[-123.0351016,44.9387637],[-123.0351108,44.9387451],[-123.0351802,44.9387622],[-123.0352522,44.938616],[-123.0353591,44.9386424],[-123.0353292,44.9387032],[-123.035337,44.9387051],[-123.0352836,44.9388141],[-123.0353026,44.9388188],[-123.0353074,44.9388295],[-123.0352863,44.9388717],[-123.0352665,44.9388667],[-123.0352454,44.9389088],[-123.0354046,44.9389487],[-123.0354002,44.9389574],[-123.0354779,44.9389768],[-123.0355049,44.9389227],[-123.0354684,44.9389136],[-123.0354886,44.9388732],[-123.0355006,44.9388683],[-123.0355208,44.9388732],[-123.0355784,44.938753],[-123.0355584,44.9387482],[-123.0355538,44.9387406],[-123.035582,44.9386832],[-123.0355748,44.9386815],[-123.0355918,44.9386469],[-123.0355983,44.9386485],[-123.0356218,44.9386009],[-123.0356162,44.9385995],[-123.0356377,44.9385559]]},
]
footprints.use(FOOTPRINTS, name='First Methodist Episcopal Church of Salem')
REF="83002162"; AZ=175  # indep: north facade wheel window+doors as engraving
# Evidence: First Methodist Salem 1871-78, brick Gothic Revival, ~66x107ft,
# axis N-S, principal facade north/State St, wheel window above single major
# entrance, cross-axial gable transepts E/W near midpoint, stair towers both
# sides of vestibule (NW street-corner tower larger, pinnacled louvered
# belfry w/ gables + spire cross 185ft above grade, diamond cedar/asbestos
# shingles), blind corbelled brick arcades at eaves, brick/wood trim;
# 1935 3-story brick Sunday School Temple 50x103ft rear wing at right angle;
# 1967 education/office addition east, harmonious brick. Photos: dark brick
# church, white/light tall spire, rose window north, steep roofs.
b=B(REF,wall=(0.48,0.30,0.24),roof=(0.30,0.28,0.27),trim=(0.88,0.84,0.74),accent=(0.62,0.58,0.52))
b.colors["spire"]=(0.82,0.80,0.75); b.colors["stained"]=(0.38,0.32,0.48)
cx,cy=b.cx,b.cy; yaw=math.radians(-19)
# church block NW portion, rotated frame: local x east, y north
chx,chy=cx-6,cy+4
church=rect(chx,chy,20,33,yaw); setpts(b,church)
b.walls(10.5,mat="wall"); band(b,10.5,11.1,"accent",0.18)
gable_prism(b,chx,chy,20,33,10.8,16.5,axis="y",over=0.35,yaw=yaw)
# transepts E/W
for sgn in (-1,1):
 tx=chx+sgn*10*math.cos(yaw); ty=chy+sgn*10*math.sin(yaw)
 tr=rect(tx,ty,7,16,yaw); setpts(b,tr); b.walls(9.5,mat="wall")
 gable_prism(b,tx,ty,7,16,9.5,14.5,axis="x",over=0.3,yaw=yaw)
# north front: wheel window + triple arched doors (local +y end)
cs,sn=math.cos(yaw),math.sin(yaw)
def L(x,y): return (chx+x*cs-y*sn, chy+x*sn+y*cs)
wx,wy=L(0,16.7)
# indep: true round wheel window (disc fan facing north) + cross mullions, was square panel
_cen=[wx,8.9,-wy]
for _i in range(16):
 _a1,_a2=2*math.pi*_i/16,2*math.pi*(_i+1)/16
 def _wp(a,r=2.15):
  _x,_y=L(r*math.cos(a),16.75); return [_x,8.9+r*math.sin(a),-_y]
 b.tri("stained",_cen,_wp(_a1),_wp(_a2))
b.box("trim",wx,wy,6.85,10.95,0.22,0.18,yaw=yaw); b.box("trim",wx,wy,8.79,9.01,4.3,0.18,yaw=yaw)
for dx in (-3.2,0,3.2):
 dx_,dy_=L(dx,16.7); panel_at(b,dx_,dy_,yaw,0.1,4.2,w=1.6,mat="door",arch=True)
for sgn in (-1,1):
 for k in range(4):
  px,py=L(sgn*10.2,-11+k*7); panel_at(b,px,py,yaw+math.pi/2,3.4,8.4,w=1.4,mat="stained",arch=True)
# NW tower + belfry + 185ft (56.4m) spire; NE stair tower smaller
tx,ty=L(-8.5,14.5)
b.box("wall",tx,ty,0,20,5.6,5.6,yaw=yaw); b.box("trim",tx,ty,19.6,20.4,6.2,6.2,yaw=yaw)
b.box("spire",tx,ty,20.4,27,4.6,4.6,yaw=yaw)  # louvered belfry
for dx,dy,yy in [(0,-2.4,0),(0,2.4,0),(-2.4,0,math.pi/2),(2.4,0,math.pi/2)]:
 panel_at(b,tx+dx,ty+dy,yy+yaw,21.2,26.2,w=1.5,arch=True)
pyramid(b,tx,ty,5.0,5.0,27,55.6,mat="spire",yaw=yaw)
b.box("trim",tx,ty,55.4,56.4,0.16,0.16); b.box("trim",tx,ty,55.9,56.05,0.9,0.14)
for dx,dy in [(-2.6,-2.6),(2.6,-2.6),(-2.6,2.6),(2.6,2.6)]:
 pyramid(b,tx+dx,ty+dy,0.8,0.8,20.2,22.6,mat="trim")
nx,ny=L(8.5,14.5)
b.box("wall",nx,ny,0,15,4.4,4.4,yaw=yaw); pyramid(b,nx,ny,4.8,4.8,15,20.5,mat="roof",yaw=yaw)
# Sunday School Temple rear (south) wing 3-story brick + east education wing
wx2,wy2=L(6,-24)
wing=rect(wx2,wy2,31,15,yaw); setpts(b,wing)
b.walls(10.5,mat="wall"); slab(b,wx2,wy2,31.6,15.6,10.55,yaw=yaw)
for f in range(3):
 panels(b,0,8,1.2+f*3.2,3.2+f*3.2,w=1.1,arch=True); panels(b,2,8,1.2+f*3.2,3.2+f*3.2,w=1.1,arch=True)
ex,ey=L(20,-6)
ed=rect(ex,ey,16,26,yaw); setpts(b,ed)
b.walls(9.5,mat="wall"); gable_prism(b,ex,ey,16,26,9.5,13.5,axis="y",over=0.3,yaw=yaw)
panels(b,3,5,2.0,7.5,w=1.2,arch=True)
finish(REF,AZ,b,10.8,56.4,
 ["Text: brick Gothic 66x107ft N-S, north facade wheel window, transepts, NW tower pinnacled belfry + spire cross 185ft, NE stair tower, corbelled eaves arcade, 1935 3-story Sunday School Temple rear wing, 1967 east addition","Photos viewed: brick church, light tall spire, rose window, steep gables, arched windows"],
 ["Complex footprint merges church+temple+education addition; all composed inside envelope, junctions simplified"],
 "Footprint 50.4x60.2m area 1538m2 is merged complex (church alone ~20x32.6m); NRHP point 7m from footprint, exact address+name evidence; not held - wings are documented parts")
