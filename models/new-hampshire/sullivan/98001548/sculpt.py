#!/usr/bin/env python3
"""Meriden Town Hall (98001548), 110 Main St., Plainfield (Meriden Village).
Evidence read/viewed: NPS nomination Section 7 + all 3 Photos (1997).
1895 Colonial Revival, two-story frame, three bays by five, clapboards,
42x72 ft rectangular plan, brick foundation, slate hip roof, two interior
brick chimneys near front (southwest) elevation. Front symmetrical: wide
one-bay central 1901 entry porch, peaked/clapboard-gable roof, plain side
balustrades, short stairs, recessed double-leaf doors; 2 ground + 3 upper
2/2 sash, molded heads, louvered blinds. NW side: four tall 6/6 sash evenly
spaced centrally plus a 2/2 pair (ground+upper) adjacent to front corner.
SE side matched NW until 1995 lower 2/2 converted to accessible door.
Rear 12x16 ft ell/woodshed/machine shed is outside the Overture footprint
and is not modelled (flagged in README); porch projects beyond footprint
front as documented. Rear elevation unseen in photos: left plain.
MATCH: confident. Top candidate 161cd7d3 'Plainfield Town Hall' score 47.3
(margin >32), dist 8.9 m, 300.3 m2, 13.55x22.22 m = nomination 42x72 ft
within survey tolerance. No candidate rejected/reassigned; next candidates
are 25-296 m away, unnamed or Kimball Union dormitories (Densmore/Bryant).
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.55 m at 144.4 deg (+u = northwest side), v depth 22.22 m,
front (southwest) facade at +v, rear (northeast) at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98001548"; NAME="Meriden Town Hall"; GERS="161cd7d3-04a1-4275-937a-a052e0a851f3"
ANG=144.4; EAVE=7.1; TOTAL=10.3; W=13.55; D=22.22
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.36, 0.38, 0.4, 1]; ACCENT=[0.12, 0.15, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-72.260875475,43.548344475)
FOOTPRINTS=[
 {'gersId': '161cd7d3-04a1-4275-937a-a052e0a851f3', 'version': 2, 'outline': [[-72.2607263, 43.5483901], [-72.2608629, 43.5484615], [-72.2610246, 43.5482988], [-72.2608881, 43.5482275], [-72.2607263, 43.5483901]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000041ed5cbdaf1052c09f7994a531c64540580f4efab11052c0bcce86fc33c64540e51c86a0b41052c0d037b3a72ec64540995a0064b21052c049a297512cc6454041ed5cbdaf1052c09f7994a531c64540",-72.260875475,43.548344475)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
NW=((W2,D2),(W2,-D2)); SE=((-W2,-D2),(-W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing: footprint-rooted main block, slate hip, porch volume, chimneys
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.2,over=0.45)
    s.box(-2.3,2.3,D2,13.6,0,0.65,mat='trim')  # porch deck
    s.roof_gable(-2.5,2.5,10.95,13.8,3.45,4.6,axis="v",over=0.15)
    s.chimney(-2.6,7.6,8.6,11.3,w=0.85,mat='accent')
    s.chimney(2.6,7.6,8.6,11.3,w=0.85,mat='accent')
    # Openings: front 3 upper + 2 ground 2/2 sash with louvered blinds, double door
    for u in (-4.2,0.0,4.2):
        s.win(F,(u+W2)/W,1.05,4.35,6.35)
        for du in (-0.82,0.82):
            s.box(u+du-0.26,u+du+0.26,D2,D2+0.09,4.35,6.35,mat='accent')
    for u in (-4.2,4.2):
        s.win(F,(u+W2)/W,1.05,1.15,3.15)
        for du in (-0.82,0.82):
            s.box(u+du-0.26,u+du+0.26,D2,D2+0.09,1.15,3.15,mat='accent')
    s.win(F,0.5,1.7,0.65,3.05,'door')
    # Sides: four tall 6/6 sash each; front-corner 2/2 pair NW, door+upper SE
    for v in (4.6,0.9,-2.8,-6.5):
        s.win(NW,(D2-v)/D,0.95,1.2,5.9)
        s.win(SE,(v+D2)/D,0.95,1.2,5.9)
    for h0,h1 in ((1.15,3.15),(4.35,6.35)):
        s.win(NW,(D2-8.8)/D,1.0,h0,h1)
        for dv in (-0.8,0.8):
            s.box(W2,W2+0.09,8.8+dv-0.25,8.8+dv+0.25,h0,h1,mat='accent')
    s.win(SE,(8.8+D2)/D,1.0,4.35,6.35)
    s.win(SE,(8.8+D2)/D,1.05,0.55,2.95,'door')
    # Refinement: brick foundation, boxed cornice, molded front window heads
    s.band(-W2,W2,-D2,D2,0,0.65,mat='accent',off=0.07)
    s.band(-W2,W2,-D2,D2,6.78,7.1,mat='trim',off=0.14)
    for u in (-4.2,0.0,4.2):
        s.box(u-0.75,u+0.75,D2,D2+0.16,6.35,6.52,mat='trim')
    for u in (-4.2,4.2):
        s.box(u-0.75,u+0.75,D2,D2+0.16,3.15,3.32,mat='trim')
    # Porch: columns, entablature, plain side balustrades, front stairs
    s.column(-2.05,13.35,0.65,3.3,r=0.11); s.column(2.05,13.35,0.65,3.3,r=0.11)
    s.box(-2.35,2.35,13.15,13.62,3.28,3.5,mat='trim')
    s.box(-2.35,-2.12,D2,13.6,3.28,3.5,mat='trim')
    s.box(2.12,2.35,D2,13.6,3.28,3.5,mat='trim')
    s.rail(((-2.05,11.35),(-2.05,13.35)),0.65,1.5,n=9)
    s.rail(((2.05,13.35),(2.05,11.35)),0.65,1.5,n=9)
    s.steps(((-2.3,13.6),(2.3,13.6)),0.5,w=2.3,top=0.65,n=3)
    # SE accessible-door stoop, notice board, rear vent (Photo 3)
    s.box(-W2-0.85,-W2,8.15,9.45,0,0.5,mat='trim')
    s.box(-W2-0.1,-W2,6.9,8.0,1.15,2.15,mat='accent')
    s.box(-W2-0.08,-W2,-9.6,-9.15,5.7,6.25,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.1m/total 10.3m from two-story form + photo proportion (tall side sash, porch); Overture height 5.77m rejected as too low for documented two stories.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
