#!/usr/bin/env python3
"""1411 Fourth Avenue Building (1929) — manual bespoke sculpt.
Evidence: S7 read (15-story steel frame, cut grey stone, Moderne/Art Deco,
L plan wings on Fourth Ave (E) + Union St (S), light court at interior NW
juncture, 2-story retail base + cornice, 11-story shaft to sub-cornice at
13th, 2-story parapet cap, corner bays 2-wide SE/SW + 3-wide NE flanking
recessed central bays, unbroken piers tapering to fluted spires above roof,
deeply recessed spandrels, cream terra-cotta frieze band between 14th/15th,
mock balconies below 14th, Celtic panels on 2nd floor, entry portal NE corner)
+ Photos p.1 viewed (Union St south elevation, Fourth Ave east facade,
looking NW). Footprint 34x35m square fills the light court: L wings sculpted
inside it, court left empty (mismatch flagged in index).
Local: x W->E along Union (az58), y S->N; south y=-17.5, east x=17."""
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
 {'gersId':'aec822d6-2b05-4ccc-8702-c4f3159be039','version':1,
  'outline':[[-122.3362596,47.6095222],[-122.3366462,47.6093611],[-122.3363989,47.6090921],[-122.3360131,47.6092535],[-122.3362596,47.6095222]]},
]
footprints.use(FOOTPRINTS)
REF="91000633"; GERS="aec822d6-2b05-4ccc-8702-c4f3159be039"
f=Frame(GERS,58)
# L massing: south wing + east wing, NW court empty
f.walls_rect(-17,17,-17.5,-0.5,55.5,sides=("s","w","n"))          # south wing
f.walls_rect(0.5,17,-0.5,17.5,55.5,sides=("e","n","w"))           # east wing
f.flat_roof(-17,17,-17.5,-0.5,55.5); f.flat_roof(0.5,17,-0.5,17.5,55.5)
f.box("wall",4,13,4,13,55.5,57.6)                                  # penthouse (inferred)
S=[[-17,-17.5],[17,-17.5]]; E=[[17,-17.5],[17,17.5]]
W=[[-17,17.5-18],[-17,-17.5]]; N=[[17,17.5],[0.5,17.5]]
courtN=[[-17,-0.5],[0.5,-0.5]]; courtW=[[0.5,17.5],[0.5,-0.5]]
# base / shaft / cap cornices + terra-cotta band (trim = cream terra cotta)
for a,b in (S,E):
    f.strip(a,b,7.3,7.9,"trim",0.18); f.strip(a,b,43.8,44.4,"trim",0.18)
    f.strip(a,b,48.7,49.5,"trim",0.14); f.strip(a,b,52.6,53.3,"trim",0.16)
    f.strip(a,b,54.9,55.5,"wall",0.22)
shaft=[9.2+3.35*i for i in range(11)]        # floors 3-13 window centres
cap=[46.6,50.6]                              # floors 14-15
south_x=[-15,-12.4,-8,-4,0,4,8,12.4,15]     # corner bays 2-wide, recessed centre
east_y=[-15,-12.4,-8,-4,0,4,8,11.2,13.6,16] # SE 2-wide, centre, NE 3-wide
for x in south_x:
    t=(x+17)/34
    f.rect(S[0],S[1],t,2.0,0.4,4.4,mullions=2)          # ground display windows
    f.rect(S[0],S[1],t,1.3,5.0,6.9)                     # 2nd floor, Celtic panels between
    for h in shaft: f.rect(S[0],S[1],t,1.55,h-1.05,h+1.05)
    for h in cap: f.rect(S[0],S[1],t,1.25,h-1.1,h+1.1)
    f.rect(S[0],S[1],t,1.7,44.9,45.5,mat="trim",trim=False)  # mock balcony 14th
for y in east_y:
    t=(y+17.5)/35
    f.rect(E[0],E[1],t,2.0,0.4,4.4,mullions=2)
    f.rect(E[0],E[1],t,1.3,5.0,6.9)
    for h in shaft: f.rect(E[0],E[1],t,1.55,h-1.05,h+1.05)
    for h in cap: f.rect(E[0],E[1],t,1.25,h-1.1,h+1.1)
    f.rect(E[0],E[1],t,1.7,44.9,45.5,mat="trim",trim=False)
# unbroken centre piers (stone) + fluted spires above parapet
for x in (-10,-6,-2,2,6,10):
    f.box("wall",x-0.45,x+0.45,-17.85,-17.45,7.9,53.3)
    f.cylinder(x,-17.65,53.3,57.4,0.58,mat="wall",seg=8,r_top=0.05)
for y in (-10,-6,-2,2,6,9.6):
    f.box("wall",16.45,16.85,y-0.45,y+0.45,7.9,53.3)
    f.cylinder(16.65,y,53.3,57.4,0.58,mat="wall",seg=8,r_top=0.05)
# recessed spandrel panels between shaft floors, centre bays
for h in shaft[:-1]:
    f.strip([-10,-17.5],[10,-17.5],h+1.15,h+2.2,"accent",0.05)
    f.strip([17,-10],[17,9.6],h+1.15,h+2.2,"accent",0.05)
# entry portal NE corner (east face, north end) + steps
f.arch(E[0],E[1],(14.8+17.5)/35,2.6,0.0,5.2,keystone=True)
f.door(E[0],E[1],(14.8+17.5)/35,1.9,0.0,3.6,double=True,transom=True)
f.steps(E[0],E[1],(14.8+17.5)/35,3.0,0.45,3)
# court + end elevations: plain office windows (unseen, inferred rhythm)
for t in (0.15,0.35,0.55,0.75,0.92):
    for h in shaft[::2]+cap: f.rect(courtN[0],courtN[1],t,1.2,h-1,h+1)
    for h in shaft[::2]+cap: f.rect(courtW[0],courtW[1],t,1.2,h-1,h+1)
for t in (0.3,0.55,0.8):
    for h in shaft[::3]: f.rect([-17,-17.5],[-17,-0.5],t,1.2,h-1,h+1)
    for h in shaft[::3]: f.rect(N[0],N[1],t,1.2,h-1,h+1)
f.finish(REF,"1411 Fourth Avenue Building",GERS,(0.70,0.68,0.63),(0.34,0.33,0.32),
         (0.16,0.18,0.20),55.5,57.4,
         "15 stories; Overture height 55.5m to parapet, pier spires to 57.4m inferred from photo/text",
         texture="ashlar")
