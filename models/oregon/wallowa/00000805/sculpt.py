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
 {'gersId':'943d760c-b397-4539-84fd-71f441f0467a','version':2,
  'outline':[[-117.2767447,45.4251872],[-117.2771264,45.4251881],[-117.2771275,45.4249617],[-117.2767458,45.4249608],[-117.2767447,45.4251872]]},
]
footprints.use(FOOTPRINTS, name='Wallowa County Courthouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="00000805"; AZ=215
# INDEPENDENT REVIEW: nomination Text read (Sec.7) + Photos pp.1-10
# viewed. 92x76ft Bowlby stone, W facade, 2st+attic+raised basement,
# paired segmental windows, white cornice, medium hip roof + lesser
# upper hip, TWO gabled projections each on W/E flanking entries w/
# semicircular windows+diamond shingles, hip projections N/S, small
# dormers, 14x14ft W tower, open beveled cupola, top 65ft, 3 chimneys,
# ca.1960 shed additions E/N. Footprint matches -> publishable.
b=B(REF, wall=(0.52,0.48,0.42), roof=(0.30,0.29,0.28), trim=(0.92,0.90,0.85), accent=(0.62,0.55,0.46))
b.colors["brick"]=(0.55,0.34,0.28)
cx,cy=b.cx,b.cy  # -3,-2.5
b.walls(1.2,0,"accent")            # raised basement plinth
b.walls(10.6,1.2,"wall")           # stone stories, footprint-rooted
band(b,10.6,11.25,"trim",0.22)     # white decorative cornice
b.gable_roof(11.25,14.9,hip=True)  # medium hip roof (ridge below cupola base)
b.box("roof",cx,cy,14.45,14.85,15.0,6.5)  # lesser-pitched upper hip section
# paired segmental-arch windows, 2 floors, all facades
for idx,count in ((0,7),(1,5),(2,7),(3,5)):
    panels(b,idx,count,2.2,5.4,w=1.05,arch=True)
    panels(b,idx,count,6.6,9.8,w=1.05,arch=True)
    panels(b,idx,count,0.25,1.05,w=0.8)
# west entry arch + steps (edge1 centre), east rear door
b.box("door",-18.05,cy,0.4,4.6,0.22,2.2,yaw=math.pi/2)
b.box("trim",-18.0,cy,4.6,5.5,0.2,1.6,yaw=math.pi/2)
for i in range(3): b.box("accent",-18.5-i*0.55,cy,0,0.45-i*0.13,0.6,3.6)
# gabled projections: TWO each on W/E flanking entries (Sec.7), semicircular
# windows in diamond-shingle gablets; N/S projections are hip-roofed, not gabled
for (x,y,yaw) in ((-17.95,cy-7,math.pi/2),(-17.95,cy+7,math.pi/2),
                  (11.95,cy-7,math.pi/2),(11.95,cy+7,math.pi/2)):
    b.tri("accent",[x,11.2,-(y-3.1)],[x,11.2,-(y+3.1)],[x,13.7,-y])
    sgn=-1 if x<0 else 1
    b.box("glass",x+sgn*0.14,y,11.65,12.95,0.16,1.85,yaw=math.pi/2)
    b.box("trim",x+sgn*0.14,y,12.95,13.35,0.15,1.15,yaw=math.pi/2)
for (x,y) in ((cx,10.15),(cx,-15.15)):  # N/S hip-roofed projections
    b.box("wall",x,y,10.6,11.9,7.5,1.1)
    b.box("roof",x,y,11.9,12.25,8.0,1.5)
    b.box("glass",x,y+(0.6 if y>0 else -0.6),11.0,11.8,1.7,0.15)
# COURT HOUSE sign panel above W entry + date panel below cupola
b.box("trim",-18.02,cy,5.6,6.35,0.16,3.4,yaw=math.pi/2)
# dormers, 14x14ft W tower, open beveled cupola, top 65ft, 3 chimneys,
# ca.1960 shed additions E/N. Footprint matches -> publishable.
b=B(REF, wall=(0.52,0.48,0.42), roof=(0.30,0.29,0.28), trim=(0.92,0.90,0.85), accent=(0.62,0.55,0.46))
b.colors["brick"]=(0.55,0.34,0.28)
cx,cy=b.cx,b.cy  # -3,-2.5
b.walls(1.2,0,"accent")            # raised basement plinth
b.walls(10.6,1.2,"wall")           # stone stories, footprint-rooted
band(b,10.6,11.25,"trim",0.22)     # white decorative cornice
b.gable_roof(11.25,14.9,hip=True)  # medium hip roof (ridge below cupola base)
b.box("roof",cx,cy,14.45,14.85,15.0,6.5)  # lesser-pitched upper hip section
# paired segmental-arch windows, 2 floors, all facades
for idx,count in ((0,7),(1,5),(2,7),(3,5)):
    panels(b,idx,count,2.2,5.4,w=1.05,arch=True)
    panels(b,idx,count,6.6,9.8,w=1.05,arch=True)
    panels(b,idx,count,0.25,1.05,w=0.8)
# west entry arch + steps (edge1 centre), east rear door
b.box("door",-18.05,cy,0.4,4.6,0.22,2.2,yaw=math.pi/2)
b.box("trim",-18.0,cy,4.6,5.5,0.2,1.6,yaw=math.pi/2)
for i in range(3): b.box("accent",-18.5-i*0.55,cy,0,0.45-i*0.13,0.6,3.6)
# gable projections W/E + N/S: diamond-shingle triangle, semicircular window
for (x,y,yaw) in ((-17.9,cy,math.pi/2),(11.9,cy,math.pi/2),(cx,10.05,0),(cx,-15.05,0)):
    dx,dy=math.cos(yaw),math.sin(yaw)
    # triangle in facade plane
    px,py=-dy,dx
    b.tri("accent",[x+px*4.2,11.2,-(y+py*4.2)],[x-px*4.2,11.2,-(y-py*4.2)],[x,13.9,-y])
    b.box("glass",x+dx*0.12,y+dy*0.12,11.7,13.1,1.9,0.16,yaw=yaw)
    b.box("trim",x+dx*0.1,y+dy*0.1,13.1,13.55,1.2,0.14,yaw=yaw)
# dormers flanking projections on N/S slopes
for x in (cx-9,cx+9):
    dormer(b,x,8.4,11.7,w=1.0,d=1.2,h=1.05,yaw=0)
    dormer(b,x,-13.4,11.7,w=1.0,d=1.2,h=1.05,yaw=math.pi)
# west tower 14x14ft + OPEN beveled-corner cupola, pyramid cap, finial
b.box("wall",-15.9,cy,0,14.0,4.4,4.6)
b.box("trim",-15.9,cy,14.0,14.45,5.0,5.2)
b.box("glass",-18.18,cy,12.3,13.6,0.16,1.9,yaw=math.pi/2)  # semicircular tower window
for dx,dy in ((-2.05,-2.25),(2.05,-2.25),(-2.05,2.25),(2.05,2.25)):
    b.box("trim",-15.9+dx,cy+dy,14.45,17.1,0.42,0.42)      # open cupola posts
b.box("door",-15.9,cy,15.2,16.4,1.1,1.1)                   # fire-alarm horn mass
b.box("trim",-15.9,cy,17.1,17.45,5.2,5.4)
_cs=[(-18.5,cy-2.7),(-13.3,cy-2.7),(-13.3,cy+2.7),(-18.5,cy+2.7)]
for _i in range(4):
    _a,_c=_cs[_i],_cs[(_i+1)%4]; b.tri("roof",[_a[0],17.45,-_a[1]],[_c[0],17.45,-_c[1]],[-15.9,19.55,-cy])
prism(b,-15.9,cy,0.16,19.55,19.85,mat="trim",n=8)          # ball finial
# ca.1960 shed additions: E south of entry, N at NW corner (Sec.7)
b.colors["shed"]=(0.78,0.74,0.66)
b.box("shed",12.55,cy-6.2,0,2.55,1.5,5.4); b.box("roof",12.55,cy-6.2,2.55,2.8,1.8,5.7)
b.box("shed",-13.2,10.75,0,2.55,4.7,1.5);  b.box("roof",-13.2,10.75,2.55,2.8,5.0,1.8)
# 3 brick chimneys (centre + 2 east gable)
b.box("brick",cx,cy,14.3,16.1,0.85,0.85)
for y in (cy-7,cy+7): b.box("brick",10.2,y,12.6,14.5,0.85,0.85)  # on E gable roofs
MATS=[{"kind":"nominationText","cache":f"conflation/oregon/cache/{REF}-Text.pdf","note":"independent review: read Sec.7"},
 {"kind":"nominationPhotos","cache":f"conflation/oregon/cache/{REF}-Photos.pdf","note":"independent review: viewed pp.1-10 (photos 1-5 + captions)"}]
finish(b,11.25,19.85,
 ["Nomination Sec.7: 92x76ft Bowlby stone, W facade, paired segmental windows, white cornice, medium hip + lesser upper hip, 2 gabled projections each W/E w/ semicircular windows+diamond shingles, hip projections N/S, dormers, 14x14ft tower, open beveled cupola top 65ft, 3 chimneys",
  "Nomination photos 1-5 viewed: west front + tower/cupola, N/E/S elevations, COURT HOUSE entry arch"],
 ["Dormer count/placement approximate; paired-window rhythm simplified to even bays",
  "Shed additions modelled at documented E/N locations, simplified"],
 materials=MATS,held=False,az=AZ,
 height_note="Cupola top 19.85m = documented 65ft; Overture heightM 9.72 is eave-scale only")
