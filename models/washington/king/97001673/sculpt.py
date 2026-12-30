#!/usr/bin/env python3
"""Agen Warehouse (1910, +2 floors 1911, penthouse 1986) — manual sculpt.
Evidence: S7 read (6-story brick warehouse, Western Ave + Seneca St principal
facades, 11 equal bays Seneca / 7 unequal bays Western (3 + narrow centre +
3), brick piers/pilasters with herringbone capitals, decorative brick/tile
spandrels with diamond tile panels, Roman-brick flat-arch ground storefronts,
cast-concrete arched Western entry portal with corbel keystone + Agen shields,
1910 corbel-table cornice now at 4th floor, floor heights 19.5/12/14.25/
10.5/10.5/10.5ft, simple Alaskan Way loading-dock facade, set-back stucco
penthouse + roof deck 1986, awnings at street level) + Photos pp.1,3,5
viewed (Western front, Seneca/Western corner, rear viaduct corner).
Local x W->E along Seneca (az58), y S->N; Seneca y=-25, Western x=18.3."""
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
 {'gersId':'1d7ac88b-9c70-46ff-8e44-0881919c95e2','version':1,
  'outline':[[-122.3388346,47.6057023],[-122.339086,47.6059689],[-122.3390953,47.6059651],[-122.3392582,47.6058975],[-122.339402,47.6058384],[-122.3395554,47.6057735],[-122.3393107,47.6055028],[-122.3388346,47.6057023]]},
]
footprints.use(FOOTPRINTS)
REF="97001673"; GERS="1d7ac88b-9c70-46ff-8e44-0881919c95e2"
f=Frame(GERS,58)
X0,X1,Y0,Y1=-23.6,18.3,-25.0,10.1
PAR=23.6
f.walls_rect(X0,X1,Y0,Y1,PAR)
f.flat_roof(X0,X1,Y0,Y1,PAR)
# set-back penthouse (1986 stucco, mimics pilaster rhythm)
f.box("roof",-19,14,-20,5,PAR,26.7); f.flat_roof(-19.2,14.2,-20.2,5.2,26.85)
for x in range(-17,14,4): f.rect([-19,-20],[14,-20],(x+19)/33,2.2,24.3,26.1,mullions=2)
for y in range(-17,5,5): f.rect([14,-20],[14,5],(y+20)/25,2.2,24.3,26.1,mullions=2)
# floor bands from S7 floor heights (ft->m cumulative)
bands=[(0,5.94),(5.94,9.60),(9.60,13.94),(13.94,17.14),(17.14,20.34),(20.34,23.54)]
S=[[X0,Y0],[X1,Y0]]; E=[[X1,Y0],[X1,Y1]]; N=[[X1,Y1],[X0,Y1]]; W=[[X0,Y1],[X0,Y0]]
seneca=[-21.5+3.8*i for i in range(11)]            # 11 equal bays
western=[-21,-16,-11,-7.45,-3.9,1.1,6.1]           # 3 + narrow centre + 3
for x in seneca:
    t=(x-X0)/(X1-X0)
    f.arch(S[0],S[1],t,2.5,0.3,5.3)                # Roman flat-arch storefront
    for h0,h1 in bands[1:]:
        f.rect(S[0],S[1],t,2.3,h0+0.75,h1-0.55,mullions=3)
        f.rect(S[0],S[1],t,2.3,h0+0.12,h0+0.68,mat="trim",trim=False,mullions=0)  # tile spandrel
for y in western:
    t=(y-Y0)/(Y1-Y0); w=1.3 if abs(y+7.45)<0.1 else 2.4
    if abs(y+7.45)>0.1: f.arch(E[0],E[1],t,2.5,0.3,5.3)
    for h0,h1 in bands[1:]:
        f.rect(E[0],E[1],t,w,h0+0.75,h1-0.55,mullions=3)
        f.rect(E[0],E[1],t,w,h0+0.12,h0+0.68,mat="trim",trim=False,mullions=0)
# brick piers between bays, principal facades
for x in [-23.3+3.8*i for i in range(12)]:
    f.box("wall",x-0.42,x+0.42,Y0-0.28,Y0+0.05,0,PAR)
for y in (-23.5,-18.5,-13.5,-9.2,-5.7,-1.4,3.6,8.6):
    f.box("wall",X1-0.05,X1+0.28,y-0.42,y+0.42,0,PAR)
# 1910 corbel cornice at 4th floor + top corbel/parapet bands
for a,b in (S,E):
    f.strip(a,b,16.75,17.2,"wall",0.30); f.strip(a,b,22.95,23.6,"wall",0.30)
    f.strip(a,b,5.55,5.95,"trim",0.16)
# Western entry portal: cast-concrete arch, keystone, Agen shields, awnings
f.arch(E[0],E[1],(-7.45-Y0)/(Y1-Y0),3.1,0.0,5.6,mat="trim",keystone=True)
f.door(E[0],E[1],(-7.45-Y0)/(Y1-Y0),2.0,0.0,3.4,double=True,transom=True)
for y in (-10.6,-4.3): f.disc(E[0],E[1],(y-Y0)/(Y1-Y0),0.95,4.6,mat="trim",ring=True)
for y in (-21,-16,-11,-3.9,1.1,6.1):
    f.box("accent",X1,X1+1.15,y-1.5,y+1.5,4.35,4.55)
for x in seneca[::2]:
    f.box("accent",x-1.5,x+1.5,Y0-1.15,Y0,4.35,4.55)
# north + Alaskan Way (west) simple facades, loading docks + canopies
for x in range(-20,17,5):
    for h0,h1 in bands[1:]: f.rect(N[0],N[1],(X1-x)/(X1-X0),2.0,h0+0.8,h1-0.6,mullions=2)
for y in range(-20,9,6):
    for h0,h1 in bands[2:]: f.rect(W[0],W[1],(Y1-y)/(Y1-Y0),2.0,h0+0.8,h1-0.6,mullions=2)
for y in (-16,-4,6):
    f.door(W[0],W[1],(Y1-y)/(Y1-Y0),3.2,0.9,4.6,double=True,transom=False)
    f.box("roof",X0-1.7,X0,y-2.2,y+2.2,5.0,5.2)
f.finish(REF,"Agen Warehouse",GERS,(0.50,0.30,0.24),(0.32,0.30,0.29),
         (0.14,0.24,0.22),23.6,26.85,
         "6 floors, S7 floor heights sum 23.5m to parapet; penthouse to 26.85, Overture height 25.9m",
         texture="brick")
