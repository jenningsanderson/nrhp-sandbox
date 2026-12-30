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
 {'gersId':'edf14c65-4e5f-4688-99bc-a0b31fcf019a','version':1,
  'outline':[[-122.6854595,45.5185298],[-122.6857952,45.518619],[-122.6858825,45.5184578],[-122.6858936,45.5184372],[-122.6858413,45.5184233],[-122.6858678,45.5183743],[-122.685605,45.5183045],[-122.6855507,45.5184047],[-122.6855324,45.5183998],[-122.6855148,45.5184323],[-122.6854857,45.5184246],[-122.6854608,45.5184706],[-122.6854877,45.5184778],[-122.6854595,45.5185298]]},
]
footprints.use(FOOTPRINTS, name='First Unitarian Church of Portland')
REF="78002315"; AZ=112
# Evidence: First Unitarian Portland 1924 Jamieson Parker, Georgian Colonial
# patterned on Christ Church Philadelphia/Alexandria, red brick + cast stone
# trim, load-bearing brick sanctuary/Parish Hall, slate wood-truss roof,
# flat-roof later additions, steeple brick/cast stone to belfry + wood-frame
# copper-sheathed spire, portico w/ pediment lettering + frieze, north/east
# street facades, SW wing remodelled/expanded 1955. Photo 1974 east+north:
# brick church, columned pedimented portico front, tall tiered steeple
# behind portico, long side elevation w/ tall round-arched windows, slate
# gable roof, cast-stone quoins/cornice.
b=B(REF,wall=(0.58,0.32,0.26),roof=(0.32,0.34,0.36),trim=(0.90,0.86,0.76),accent=(0.70,0.64,0.54))
cx,cy=b.cx,b.cy; orig=list(b.pts); yaw=math.radians(-21)
b.walls(9.2,mat="wall"); band(b,9.2,9.8,"trim",0.22)  # cast-stone cornice
gable_prism(b,cx-2,cy+1,30,19,9.6,14.2,axis="x",over=0.35,yaw=yaw)  # slate roof
# tall round-arched side windows e0 (north long) + e5 (south long)
panels(b,0,6,2.4,8.2,w=1.7,arch=True); panels(b,5,5,2.4,8.2,w=1.7,arch=True)
panels(b,1,3,2.4,8.2,w=1.5,arch=True)
# cast-stone quoins at footprint corners
for p in [orig[0],orig[1],orig[6],orig[12]]:
 for i in range(6): b.box("trim",p[0],p[1],0.4+i*1.5,1.0+i*1.5,0.55,0.55)  # indep: quoins subtler, were white studs
# columned pedimented portico, east front (rel +x)
px,py=cx+14.5,cy+3
b.box("trim",px,py,7.6,8.3,3.4,11,yaw=yaw)
gable_prism(b,px,py,3.6,11.4,8.3,10.6,axis="x",over=0.25,gable_mat="trim",yaw=yaw)
cs,sn=math.cos(yaw),math.sin(yaw)
for k in range(4):
 ly=-4.5+k*3; lx=1.4
 b.box("trim",px+lx*cs-ly*sn,py+lx*sn+ly*cs,0,7.6,0.55,0.55)  # columns
panel_at(b,px-1.8,py,yaw+math.pi/2,0.1,4.4,w=2.2,mat="door",arch=True)
# tiered steeple behind portico: brick base, belfry, copper spire
tx,ty=cx+11,cy+3.5
b.box("wall",tx,ty,0,15,5.4,5.4,yaw=yaw); b.box("trim",tx,ty,14.6,15.4,6.1,6.1,yaw=yaw)
b.box("trim",tx,ty,15.4,19.6,3.9,3.9,yaw=yaw)  # belfry stage (indep: narrower)
for dx,dy,yy in [(0,-2.2,0),(0,2.2,0),(-2.2,0,math.pi/2),(2.2,0,math.pi/2)]:
 panel_at(b,tx+dx*0.92,ty+dy*0.92,yy+yaw,16.0,19.0,w=1.4,arch=True)
b.box("trim",tx,ty,19.6,20.2,4.6,4.6,yaw=yaw)
pyramid(b,tx,ty,3.5,3.5,20.2,31.0,mat="accent",yaw=yaw)  # indep: needle copper spire as photo, was squat pyramid
b.box("trim",tx,ty,30.3,31.4,0.14,0.14)
for dx,dy in [(-2.3,-2.3),(2.3,-2.3),(-2.3,2.3),(2.3,2.3)]:
 b.box("trim",tx+dx,ty+dy,15.2,17.0,0.45,0.45)  # corner urns/pinnacles
# SW parish wing flat roof (1955 expansion, harmonious)
wx,wy=cx-13,cy-7; w=rect(wx,wy,13,11,yaw); setpts(b,w)
b.walls(6.8,mat="wall"); slab(b,wx,wy,13.5,11.5,6.85,yaw=yaw); panels(b,0,4,1.6,5.2,w=1.2,arch=True)
finish(REF,AZ,b,9.6,31.4,
 ["Text: Georgian Colonial red brick + cast stone, slate roof, brick/cast-stone steeple to belfry + copper spire, pedimented portico, north/east street facades, SW wing 1955","Photo viewed east+north 1974: columned portico, tiered steeple, long arched-window side elevation, slate gable"],
 ["Steeple height not in text excerpt; proportioned from photo (~31m)","Pediment lettering/frieze simplified"],
 "Footprint bbox 33.9x34.8m rotated -21deg area 735m2 incl SW wing; composed inside")
