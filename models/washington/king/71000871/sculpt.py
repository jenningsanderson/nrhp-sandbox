#!/usr/bin/env python3
"""Alaska Trade Building (1909-10, ex Union Record) — manual bespoke sculpt.
Evidence: S7 read (reinforced steel/concrete + brick commercial building,
5 stories on alley / at least 3 on First Ave due slope, brick facade with
later glass/plastic squares over lower floors since removed/planned) +
Photos pp.1,3 viewed (First Ave front: 4-story brick block, storefront
ground floor, large windows between brick piers, arched top-floor windows,
bracketed cornice/parapet; caption 'four story structure on left').
Footprint clean 18.4x33.7m rectangle. Overture height 25.7m rejected:
incompatible with 4-5 stories in photos/text; parapet 16.2m from photo
proportion. Local x SE->NW along First Ave front (az131), y SW(alley)->NE;
front y=11.1, alley y=-22.6."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys; from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'1937ce64-3968-4712-9137-511870a26d86','version':1,
  'outline':[[-122.3420606,47.6105889],[-122.3420739,47.6105967],[-122.3423691,47.6103681],[-122.3421842,47.6102596],[-122.342074,47.6103449],[-122.341889,47.6104882],[-122.3419815,47.6105425],[-122.3420484,47.6105818],[-122.3420606,47.6105889]]},
]
footprints.use(FOOTPRINTS)
REF="71000871"; GERS="1937ce64-3968-4712-9137-511870a26d86"
f=Frame(GERS,131)
X0,X1,Y0,Y1=-8.6,9.8,-22.6,11.1
PAR=16.2
f.walls_rect(X0,X1,Y0,Y1,PAR)
f.flat_roof(X0,X1,Y0,Y1,PAR)
f.box("wall",-5,4,-20,-12,PAR,17.6)      # rear penthouse/stair bulkhead (inferred)
F=[[X0,Y1],[X1,Y1]]; SE=[[X1,Y1],[X1,Y0]]; NW=[[X0,Y0],[X0,Y1]]; AL=[[X1,Y0],[X0,Y0]]
# cornice + sign band + parapet cap, front and sides
for a,b in (F,SE,NW):
    f.strip(a,b,15.55,16.2,"trim",0.26); f.strip(a,b,4.55,5.05,"trim",0.14)
bays=[-5.2,0.6,6.4]
for x in bays:
    t=(x-X0)/(X1-X0)
    f.rect(F[0],F[1],t,3.6,0.35,4.35,mullions=3)            # storefront
    for h0,h1 in ((5.7,8.6),(9.4,12.3)):
        f.rect(F[0],F[1],t,3.3,h0,h1,mullions=3)
    f.arch(F[0],F[1],t,3.3,12.9,15.25)                      # arched top floor
for x in (-8.2,-2.3,3.5,9.3):                               # brick piers
    f.box("wall",x-0.4,x+0.4,Y1-0.05,Y1+0.26,0,15.35)
f.door(F[0],F[1],(0.6-X0)/(X1-X0),1.8,0.0,3.2,double=True,transom=True)
# long side elevations: regular industrial windows between piers
for y in range(-19,10,5):
    for h0,h1 in ((5.7,8.6),(9.4,12.3),(12.9,15.1)):
        f.rect(SE[0],SE[1],(Y1-y)/(Y1-Y0),2.6,h0,h1,mullions=3)
        f.rect(NW[0],NW[1],(y-Y0)/(Y1-Y0),2.6,h0,h1,mullions=3)
    f.rect(SE[0],SE[1],(Y1-y)/(Y1-Y0),2.2,1.2,3.8,mullions=2)
# alley elevation: 5-level exposure, loading doors + windows
for x in (-5.2,0.6,6.4):
    t=(X1-x)/(X1-X0)
    f.door(AL[0],AL[1],t,3.0,0.0,3.8,double=True,transom=False)
    for h0,h1 in ((4.6,7.2),(8.2,10.9),(11.8,14.6)):
        f.rect(AL[0],AL[1],t,2.8,h0,h1,mullions=3)
f.strip(AL[0],AL[1],15.35,16.2,"trim",0.2)
f.finish(REF,"Alaska Trade Building",GERS,(0.52,0.34,0.27),(0.34,0.32,0.30),
         (0.17,0.20,0.23),16.2,17.6,
         "4 stories First Ave / 5 alley; parapet 16.2m photo proportion, Overture height 25.7m rejected",
         texture="brick")
