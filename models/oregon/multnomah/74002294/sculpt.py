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
 {'gersId':'f9ce0e32-372b-4d60-a36c-dd9b5d80090c','version':2,
  'outline':[[-122.6840708,45.5211976],[-122.6844922,45.5213088],[-122.6846077,45.5210941],[-122.68455,45.5210789],[-122.6841863,45.5209828],[-122.6841939,45.5209687],[-122.6842012,45.5209552],[-122.6841486,45.5209413],[-122.6841361,45.520938],[-122.6841286,45.520952],[-122.6840272,45.5211405],[-122.6840121,45.5211366],[-122.6839831,45.5211906],[-122.6840632,45.5212118],[-122.6840708,45.5211976]]},
]
footprints.use(FOOTPRINTS, name='First Presbyterian Church of Portland')
REF="74002294"; AZ=120
# Evidence: First Presbyterian Portland 1886-90, Richardsonian High Victorian
# Gothic, 85x140ft, rusticated bichrome black basalt (weathered grey) +
# Bellingham Bay sandstone trim, 185ft spire NE corner (Alder/12th), gable-
# roofed auditorium + low narthex south, arched pedimented door in tower
# base, arched door in small gabled pavilion west narthex, dormer pavilion
# under great south arched tracery/stained window, rose windows in gabled
# roof dormers, transverse gable arched tracery window west, porte-cochere
# SE corner, copper spire sheathing 1929. Photos: dark stone, huge steep
# spire, steep slate roofs, arched windows.
b=B(REF,wall=(0.42,0.40,0.38),roof=(0.27,0.26,0.26),trim=(0.80,0.72,0.60),accent=(0.55,0.50,0.44))
b.colors["stained"]=(0.40,0.34,0.50); b.colors["copper"]=(0.38,0.42,0.40)  # indep: copper-sheathed spire distinct from slate roof
cx,cy=b.cx,b.cy; yaw=math.radians(-21); cs,sn=math.cos(yaw),math.sin(yaw)
def L(x,y): return (cx+x*cs-y*sn, cy+x*sn+y*cs)
# auditorium long block (local x = long axis), steep gable
ax,ay=L(-4,0); aud=rect(ax,ay,34,22,yaw); setpts(b,aud)
b.walls(11,mat="wall"); band(b,11,11.6,"trim",0.18)
gable_prism(b,ax,ay,34,22,11.3,18.5,axis="x",over=0.35,yaw=yaw)
for sgn in (-1,1):
 for k in range(5):
  px,py=L(-17+k*6.5,sgn*11.2); panel_at(b,px,py,yaw,3.6,9.4,w=1.7,mat="stained",arch=True)
# transverse gable west end + great arched window
wx,wy=L(-19,0); tr=rect(wx,wy,8,24,yaw); setpts(b,tr); b.walls(11,mat="wall")
gable_prism(b,wx,wy,8,24,11.3,17.5,axis="y",over=0.3,yaw=yaw)
px,py=L(-23.2,0); panel_at(b,px,py,yaw+math.pi/2,4.0,10.4,w=3.4,mat="stained",arch=True)
# low narthex south-east end + gabled pavilion door
nx,ny=L(15,-6); nar=rect(nx,ny,12,14,yaw); setpts(b,nar); b.walls(6.5,mat="wall")
gable_prism(b,nx,ny,12,14,6.5,10,axis="x",over=0.3,yaw=yaw)
px,py=L(15,-13.2); panel_at(b,px,py,yaw,0.1,3.8,w=1.7,mat="door",arch=True)
px,py=L(15,-12.6); panel_at(b,px,py,yaw,4.4,9.4,w=3.6,mat="stained",arch=True)  # indep: great south arched window enlarged
# NE tower + 185ft (56.4m) spire
tx,ty=L(17,9)
b.box("wall",tx,ty,0,24,7,7,yaw=yaw); b.box("trim",tx,ty,23.6,24.5,7.7,7.7,yaw=yaw)
for dx,dy,yy in [(0,-3.6,0),(0,3.6,0),(-3.6,0,math.pi/2),(3.6,0,math.pi/2)]:
 panel_at(b,tx+dx,ty+dy,yy+yaw,17.5,23,w=1.9,mat="stained",arch=True)
 panel_at(b,tx+dx*0.97,ty+dy*0.97,yy+yaw,8,13,w=1.3,arch=True)
pyramid(b,tx,ty,7.4,7.4,24.5,55.6,mat="copper",yaw=yaw)  # copper-sheathed spire
b.box("trim",tx,ty,55.4,56.4,0.16,0.16)
for dx,dy in [(-3.4,-3.4),(3.4,-3.4),(-3.4,3.4),(3.4,3.4)]:
 pyramid(b,tx+dx,ty+dy,0.9,0.9,24.3,27,mat="trim")
px,py=L(17,5.2); panel_at(b,px,py,yaw,0.1,4.2,w=1.8,mat="door",arch=True)  # tower-base door
# rose-window gabled dormers on roof slopes
for k in range(3):
 for sgn in (-1,1):
  px,py=L(-13+k*9,sgn*7.5)
  b.box("wall",px,py,13.2,15.6,2.2,2.0,yaw=yaw)
  pyramid(b,px,py,2.6,2.4,15.6,17.2,mat="roof",yaw=yaw)
  panel_at(b,px,py+sgn*1.05,yaw,13.7,15.2,w=1.0,mat="stained",arch=True)
# porte-cochere SE
px,py=L(21,-11); b.box("roof",px,py,3.4,3.8,6,5,yaw=yaw)
for dx,dy in [(-2.6,-2.1),(2.6,-2.1),(-2.6,2.1),(2.6,2.1)]:
 b.box("trim",px+dx,py+dy,0,3.4,0.35,0.35)
finish(REF,AZ,b,11.3,56.4,
 ["Text: High Victorian Gothic basalt+sandstone 85x140ft, 185ft NE spire, gable auditorium + low south narthex, tower-base arched door, great south arched stained window, rose dormers, SE porte-cochere","Photos viewed: dark rusticated stone, dominant steep spire, steep roofs, arched tracery windows"],
 ["Overture height 15.8m is roof-ish; spire modelled to text 185ft","Rustication/tracery simplified"],
 "Footprint bbox 48.7x41m rotated -21deg area 1070m2 vs text 85x140ft=1106m2: good")
