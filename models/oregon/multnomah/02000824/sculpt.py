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
 {'gersId':'546e0c9d-64d7-42c8-a061-6d9730c2572c','version':1,
  'outline':[[-122.6788443,45.5222791],[-122.6786753,45.5225889],[-122.6789633,45.522592],[-122.6790287,45.5223285],[-122.6788443,45.5222791]]},
]
footprints.use(FOOTPRINTS, name='Balfour--Gutherie Building')
from _oregon_helpers import panels, band
from _oregon_finish import finish
REF="02000824"; AZ=200
# Evidence: 1913 Morris Whitehouse, 2-story (+basement, designed for future
# 3rd/4th) trapezoidal plan from grid collision: east party wall 120ft blank,
# south Oak 50ft/3 bays entry in bay by east wall, west Park 98ft/6 bays,
# north Ankeny 71ft/4 bays secondary entry; ~34ft overall (37 north grade);
# reinforced concrete clad cut sandstone: plinth 3-6ft, 13 sandstone columns
# to entablature girding 3 street facades, large wood double-hung windows
# nearly filling bays, concrete spandrel panels between stories, built-up
# flat roof behind 6ft+ parapet; Oak pediment removed 1957 (slant soffit),
# Ankeny pediment retained in text description. Photos: SW + NW corners.
b=B(REF,wall=(0.74,0.66,0.53),roof=(0.30,0.28,0.26),trim=(0.84,0.78,0.65),accent=(0.45,0.42,0.38))
b.colors["stone"]=(0.62,0.55,0.44)
b.walls(9.7,mat="wall")
band(b,0,1.25,"stone",0.12)            # sandstone plinth
band(b,4.65,5.35,"accent",0.06)        # concrete spandrel panels
band(b,8.85,9.55,"trim",0.20)          # entablature
band(b,9.55,9.95,"trim",0.34)          # INDEP iter3: projecting cornice (photo)
band(b,9.95,10.35,"trim",0.16)         # parapet above cornice
_pts=b._offset(0.05); _c=[b.cx,10.28,-b.cy]  # INDEP: deck near parapet top, not tray
for _i in range(len(_pts)):
    _a,_d=_pts[_i],_pts[(_i+1)%len(_pts)]; b.tri("roof",_c,b.P(_d,10.28),b.P(_a,10.28))
# bays: west edge2 6, north edge1 4, south edge3 3; large windows 2 tiers
for idx,count in [(2,6),(1,4),(3,3)]:
    a,c=b.edges()[idx]; L=math.hypot(c[0]-a[0],c[1]-a[1]); w=L/count*0.60
    panels(b,idx,count,1.55,4.55,w=w)
    panels(b,idx,count,5.45,8.70,w=w)
# sandstone columns/pilasters at bay divisions on 3 street facades
for idx,count in [(2,6),(1,4),(3,3)]:
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(count+1):
        t=k/count; x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        b.box("trim",x+n[0]*0.16,y+n[1]*0.16,1.25,8.85,0.95,0.34,yaw=yaw)  # INDEP wider stone columns
        b.box("trim",x+n[0]*0.15,y+n[1]*0.15,8.35,8.85,0.85,0.32,yaw=yaw)  # capital
        b.box("trim",x+n[0]*0.15,y+n[1]*0.15,1.25,1.75,0.85,0.32,yaw=yaw)  # base
# entries: south (Oak) eastmost bay, slant soffit (pediment removed);
# north (Ankeny) eastmost bay with pediment. doors over window panels
panels(b,3,1,0.05,3.4,w=1.9,doors=(0,),ts=[0.84])
panels(b,1,1,0.05,3.4,w=1.9,doors=(0,),ts=[0.13])
a,c=b.edges()[3]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=a[0]+(c[0]-a[0])*0.84; y=a[1]+(c[1]-a[1])*0.84
b.box("accent",x+n[0]*0.45,y+n[1]*0.45,3.45,4.35,2.6,0.9,yaw=yaw)  # slant soffit block
a,c=b.edges()[1]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
x=a[0]+(c[0]-a[0])*0.13; y=a[1]+(c[1]-a[1])*0.13
cs,sn=math.cos(yaw),math.sin(yaw)
p=lambda dx,h:[x+dx*cs+n[0]*0.35,h,-(y+dx*sn+n[1]*0.35)]
b.tri("trim",p(-1.5,3.6),p(1.5,3.6),p(0,4.5))  # Ankeny pediment
# window mullions (wood double-hung subdivision, photo detail)
for idx,count in [(2,6),(1,4),(3,3)]:
    a,c=b.edges()[idx]; n,L=b.outward(a,c); yaw=math.atan2(c[1]-a[1],c[0]-a[0])
    for k in range(count):
        t=(k+1)/(count+1); x=a[0]+(c[0]-a[0])*t; y=a[1]+(c[1]-a[1])*t
        for h0,h1 in [(1.55,4.55),(5.45,8.70)]:
            for _f in (-1/6,1/6):  # INDEP iter3: 3 lights per bay (photos)
                _dx,_dy=math.cos(yaw)*_f*L/count*0.60,math.sin(yaw)*_f*L/count*0.60
                b.box("accent",x+_dx+n[0]*0.18,y+_dy+n[1]*0.18,h0,h1,0.07,0.08,yaw=yaw)
            b.box("accent",x+n[0]*0.18,y+n[1]*0.18,(h0+h1)/2-0.04,(h0+h1)/2+0.04,L/count*0.60,0.08,yaw=yaw)
for idx,count in [(2,6),(1,4),(3,3)]:  # INDEP: light spandrel insets between tiers
    panels(b,idx,count,4.72,5.28,w=1.6,mat="trim")
# basement daylight windows west/north
panels(b,2,6,0.35,1.05,w=1.1); panels(b,1,4,0.35,1.05,w=1.1)
finish(b,9.75,10.4,
 ["Text: 1913 2-story trapezoidal sandstone-clad concrete, east party wall blank 120ft, Oak south 3 bays, Park west 6 bays, Ankeny north 4 bays, entries in east-adjacent bays; plinth, 13 columns to entablature on 3 facades, large windows filling bays, concrete spandrels, built-up flat roof/parapet, ~34ft overall; Oak pediment removed/slant soffit",
  "Photos viewed: SW/NW corners, entry detail, window/column detail, interiors"],
 ["Render1: flat-roof fan read as sloped dark roof - replaced with parapet band + flat deck, added window mullions. Column count distributed by bay divisions (13 total in text, corners shared); window mullion subdivision simplified",
  "Grade change (plinth 3ft SE to 6ft NW) shown as uniform plinth; north height 37ft noted not modelled as slope"],
 az=AZ,height_note="Text ~34ft=10.4m overall adopted over Overture 9.4m; eave/entablature 9.75m")
