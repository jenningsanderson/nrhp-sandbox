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
 {'gersId':'77a416cc-1720-4d15-851d-d57cd5bf8329','version':1,
  'outline':[[-122.6821318,45.5165695],[-122.6821459,45.5165732],[-122.6821781,45.5165135],[-122.6821709,45.5165116],[-122.6822321,45.5163981],[-122.6822399,45.5164002],[-122.6822788,45.5163281],[-122.6821838,45.516303],[-122.6821806,45.516309],[-122.6820086,45.5162634],[-122.6820109,45.516259],[-122.6819215,45.5162353],[-122.6818834,45.5163057],[-122.6818222,45.5164192],[-122.68179,45.5164789],[-122.6818795,45.5165026],[-122.6820515,45.5165482],[-122.6821318,45.5165695]]},
]
footprints.use(FOOTPRINTS, name='First Congregational Church')
REF="75001594"; AZ=180  # indep: front elevation, window+doors between towers as photo
# Evidence: First Congregational Portland, Venetian/Italian Gothic (Ruskin),
# basaltic rock broken ashlar + Tenino sandstone trim, 94x98ft, auditorium
# 92x92 Greek Cross, ceiling 35ft, ornate stone/sheet-metal tower, smaller
# NW/SE corner towers removed 1940, central tower damaged 1962. Photos:
# dark stone church, very tall square tower right w/ arched belfry openings
# + domed/ogee cap, smaller domed tower left, steep gable front w/ huge
# arched stained window, triple arched entrance doors, rose/tracery.
b=B(REF,wall=(0.46,0.43,0.40),roof=(0.33,0.32,0.32),trim=(0.78,0.70,0.58),accent=(0.50,0.46,0.40))
b.colors["stained"]=(0.40,0.32,0.48)
cx,cy=b.cx,b.cy; orig=list(b.pts); yaw=math.radians(-21)
b.walls(11.5,mat="wall"); band(b,11.5,12.1,"trim",0.2)
# Greek-cross roofs: two steep gables crossing, rotated to footprint
gable_prism(b,cx,cy,30,20,11.8,16.2,axis="x",over=0.3,yaw=yaw)
gable_prism(b,cx,cy,20,30,11.8,16.2,axis="y",over=0.3,yaw=yaw)
# front (north) elevation: huge arched stained window + triple doors e15/e16
panels(b,15,1,4.6,11.0,w=5.6,mat="stained",arch=True)  # indep: huge arched front window enlarged
panels(b,15,5,0.1,3.6,w=1.3,mat="stained",arch=True)  # indep: flanking base arcade arches in photo
panels(b,15,3,0.1,3.8,w=1.5,doors={0,1,2},arch=True)
panels(b,8,4,4.2,9.2,w=1.5,mat="stained",arch=True)
panels(b,12,4,4.2,9.2,w=1.5,mat="stained",arch=True)
panels(b,3,3,4.2,9.2,w=1.5,mat="stained",arch=True)
# tall main tower NE corner: stone shaft, arched belfry, domed cap
tx,ty=cx+16.5,cy+7.5
b.box("wall",tx,ty,0,24,6.4,6.4,yaw=yaw); b.box("trim",tx,ty,23.6,24.4,7.0,7.0,yaw=yaw)
for dx,dy,yy in [(0,-3.3,0),(0,3.3,0),(-3.3,0,math.pi/2),(3.3,0,math.pi/2)]:
 panel_at(b,tx+dx,ty+dy,yy+yaw,18.5,23.2,w=2.2,mat="stained",arch=True)
 panel_at(b,tx+dx*0.98,ty+dy*0.98,yy+yaw,12.5,16.5,w=1.4,arch=True)
for _i in range(6): prism(b,tx,ty,3.6*(1-0.13*_i),24.4+0.8*_i,25.3+0.8*_i,mat="accent",n=16)  # indep: 6-tier dome, was cauliflower 3-tier
b.box("accent",tx,ty,29.0,29.5,0.25,0.25)
for dx,dy in [(-3,-3),(3,-3),(-3,3),(3,3)]:  # corner pinnacles
 pyramid(b,tx+dx,ty+dy,0.9,0.9,24.2,26.4,mat="trim")
# smaller domed tower NW (photo left; text says smaller towers removed 1940,
# photo shows domed turret surviving in view - keep, flagged)
sx,sy=cx-8.5,cy+12.5
b.box("wall",sx,sy,0,15.5,5.2,5.2,yaw=yaw)
for dx,dy,yy in [(0,-2.7,0),(-2.7,0,math.pi/2),(2.7,0,math.pi/2)]:
 panel_at(b,sx+dx,sy+dy,yy+yaw,10.5,14.6,w=1.6,mat="stained",arch=True)
for _i in range(6): prism(b,sx,sy,3.1*(1-0.13*_i),15.5+0.8*_i,16.4+0.8*_i,mat="accent",n=16)
b.box("accent",sx,sy,20.1,20.6,0.25,0.25)
finish(REF,AZ,b,11.8,29.5,
 ["Text: Venetian Gothic basalt broken ashlar + Tenino sandstone trim, 94x98ft Greek Cross auditorium, ornate stone/sheet-metal tower","Photos viewed: tall square tower w/ arched belfry + domed cap right, smaller domed tower left, steep front gable, huge arched stained window, triple arched doors"],
 ["Text says smaller NW/SE towers removed 1940 but nomination photos show domed turret; modelled as photographed, flagged","Carved ornament/tracery simplified"],
 "Footprint bbox 38.1x37.4m rotated -21deg, area 846m2 vs text 94x98ft=855m2: good; towers at footprint corners")
