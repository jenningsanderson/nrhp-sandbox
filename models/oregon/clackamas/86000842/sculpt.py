# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0,str((_REPO / 'pipeline/manual')))
from footprint_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'71ed7745-6838-4465-a108-1b6fa30658d1','version':1,
  'outline':[[-121.9416479,45.3429598],[-121.9418791,45.3430205],[-121.9419425,45.3429011],[-121.941807,45.3428656],[-121.941821,45.3428393],[-121.9417252,45.3428142],[-121.9416479,45.3429598]]},
]
footprints.use(FOOTPRINTS, name='Zigzag Ranger Station')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="86000842"; AZ=35
# INDEPENDENT REVIEW: nomination Text+Photos cache read/viewed. Was substitute:
# district compound of ~20 Cascadian-rustic CCC buildings, 19 contributing;
# Ranger's Office 53x41ft two-story, board-and-batten lower/clapboard upper,
# gable roof no eaves, dormers both sides, stone chimney, front/back porches
# 10in posts curved braces stone floors; weatherboard/wood shingle/native stone.
# NOT photo-reviewed. HELD: one footprint cannot represent 19-building district
# and this polygon (299m2, irregular) does not match office dims (202m2) -
# building identity within compound not established.
b=B(REF,wall=(0.62,0.52,0.38),roof=(0.38,0.30,0.22),trim=(0.48,0.36,0.24),accent=(0.45,0.42,0.38))
b.colors["batten"]=(0.55,0.44,0.31); b.colors["stone"]=(0.50,0.47,0.42)
b.walls(2.9,mat="batten"); b.walls(5.4,2.85)      # batten lower / clapboard upper, 1.5-story scale (nom. Timber Office type, photo)
b.gable_roof(5.4,8.4,hip=False,axis=[math.cos(math.radians(160)),math.sin(math.radians(160))])
panels(b,0,5,0.9,2.6,w=1.0,doors=(2,)); panels(b,0,5,3.6,5.0,w=0.95)
panels(b,5,4,0.9,2.6,w=1.0); panels(b,5,4,3.6,5.0,w=0.95)
panels(b,1,3,0.9,2.6,w=0.95); panels(b,1,3,3.6,5.0,w=0.9)
# front porch along north edge0: shed roof, square posts, stone floor
b.porch(0,width_frac=0.72,h=3.0,depth=1.9)
for i,(a,c) in enumerate(b.edges()):
    if i==0:
        n,L=b.outward(a,c)
        for t in (0.2,0.5,0.8):
            b.box("trim",a[0]+(c[0]-a[0])*t+n[0]*1.75,a[1]+(c[1]-a[1])*t+n[1]*1.75,0,2.8,0.25,0.25)
# dormers both roof slopes + native-stone chimney
# shed dormer band on edge0 roof slope (nom./photo: two gabled dormers E facade
# of Timber Office) as one low band rooted on wall line, not floating boxes
a0,c0=b.edges()[0]; n0,L0=b.outward(a0,c0); yaw0=math.atan2(c0[1]-a0[1],c0[0]-a0[0])
for t0 in (0.35,0.62):
    x0,y0=a0[0]+(c0[0]-a0[0])*t0-n0[0]*1.15,a0[1]+(c0[1]-a0[1])*t0-n0[1]*1.15
    dormer(b,x0,y0,5.15,w=1.5,d=1.7,h=1.05,yaw=yaw0)
# exterior coursed-stone chimney offset on west facade (edge1) + interior brick
a1,c1=b.edges()[1]; n1,L1=b.outward(a1,c1)
b.box("stone",(a1[0]+c1[0])/2+n1[0]*0.45,(a1[1]+c1[1])/2+n1[1]*0.45,0,8.9,1.05,1.05)
b.colors["brick"]=(0.55,0.30,0.22); b.box("brick",b.cx+3.5,b.cy+0.5,6.5,9.0,0.7,0.7)
finish(b,5.4,9.0,
 ["Nomination Text+Photos read/viewed in independent review: district of 21 buildings (19 contributing + main office 1966), refined-rustic CCC; Timber Office #2003 800sqft 1.5-story batten lower/clapboard upper, high gable shake roof, intersecting gables, two E dormers, shed porch on squared timbers, exterior stone + interior brick chimneys. Footprint 299m2 matches no single listed building clearly (Timber Office ~74m2 floor, Main Office 3930sqft 1-story, Carpenter Shop 4000sqft)",
  "Modelled as office-type volume rooted in given footprint only"],
 ["HELD (preserved): district/complex - single footprint identity not established, 299m2 irregular vs any listed building, queue point 38m away; do not publish as Zigzag Ranger Station whole. Independent review: 1.5-story scale, dormer band, west stone chimney",
  "Colours from B&W photos/text, heights estimated; form is Timber-Office-type only, identity unproven"],
 materials=[{"kind":"nominationText","cache":"conflation/oregon/cache/86000842-Text.pdf"},{"kind":"nominationPhotos","cache":"conflation/oregon/cache/86000842-Photos.pdf"}],
 held=True,held_reason="District of 21 buildings/19 contributing; single footprint (299m2) identity unestablished vs listed buildings (Timber Office 800sqft etc.) - rematch/identify building before publishing",
 mismatch="footprint 299m2 vs Timber Office ~74m2 floor area; complex/district, one polygon only",
 az=AZ,height_note="Estimated 1.5-story eave 5.4/ridge 8.4, chimney 9.0; no Overture height")
