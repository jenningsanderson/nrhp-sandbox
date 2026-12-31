#!/usr/bin/env python3
"""Bonelli House (75000352), Spring and 5th Sts., Kingman.
Evidence: 1916 two-story tufa-stone house, concrete foundation, 10ft ceilings, hipped roof with hip dormers, 6ft veranda/galerie on three sides supported by 8x8 wood pillars (first+second story porches), 1/1 wood double-hung, central entries north+east facades both stories, carefully built stove chimneys. Photos 1+3 viewed (east/south).
MATCH: Named 'Bonelli House' candidate score46.3 dist18.7m area207.1m2 name-sim1.00; nearer 420.6m2 Mohave County Health Building explicitly rejected (name/size). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.6m at 84.0deg, v depth 13.3m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000352"; NAME="Bonelli House"; GERS="d102372a-64bd-4f57-9fd0-60366c46545f"
ANG=84.0; EAVE=6.6; TOTAL=9.0; W=15.6; D=13.3
WALL=[0.66, 0.6, 0.5, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-114.05136938,35.19131422)
FOOTPRINTS=[
 {'gersId': 'd102372a-64bd-4f57-9fd0-60366c46545f', 'version': 2, 'outline': [[-114.051288, 35.1913784], [-114.0514328, 35.1913907], [-114.0514508, 35.1912501], [-114.0513059, 35.1912377], [-114.051288, 35.1913784]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000058ab764d48835cc0959460167f984140457cccac4a835cc018a18e7d7f98414098d64bf84a835cc0a96d1ee27a984140e1a58a9848835cc092a1197a7a98414058ab764d48835cc0959460167f984140",-114.05136938,35.19131422)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.3,over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.0,1.1,2.9,'rect')
    s.win(F,0.4,1.0,1.1,2.9,'rect')
    s.win(F,0.6,1.0,1.1,2.9,'rect')
    s.win(F,0.8,1.0,1.1,2.9,'rect')
    s.win(F,0.2,1.0,4.1,5.9,'rect')
    s.win(F,0.4,1.0,4.1,5.9,'rect')
    s.win(F,0.6,1.0,4.1,5.9,'rect')
    s.win(F,0.8,1.0,4.1,5.9,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.0,1.1,2.9,'rect')
    s.win(Lf,0.5,1.0,1.1,2.9,'rect')
    s.win(Lf,0.75,1.0,1.1,2.9,'rect')
    s.win(Lf,0.25,1.0,4.1,5.9,'rect')
    s.win(Lf,0.5,1.0,4.1,5.9,'rect')
    s.win(Lf,0.75,1.0,4.1,5.9,'rect')
    s.win(Rt,0.25,1.0,1.1,2.9,'rect')
    s.win(Rt,0.5,1.0,1.1,2.9,'rect')
    s.win(Rt,0.75,1.0,1.1,2.9,'rect')
    s.win(Rt,0.25,1.0,4.1,5.9,'rect')
    s.win(Rt,0.5,1.0,4.1,5.9,'rect')
    s.win(Rt,0.75,1.0,4.1,5.9,'rect')
    s.win(Bk,0.25,1.0,1.1,2.9,'rect')
    s.win(Bk,0.5,1.0,1.1,2.9,'rect')
    s.win(Bk,0.75,1.0,1.1,2.9,'rect')
    s.win(Bk,0.25,1.0,4.1,5.9,'rect')
    s.win(Bk,0.5,1.0,4.1,5.9,'rect')
    s.win(Bk,0.75,1.0,4.1,5.9,'rect')
    # Stage 3: materials/refinement + documented features
    for lvl,base in ((0,0.25),(1,3.55)):
        s.box(-W2,W2,D2,D2+1.85,base+3.0,base+3.22,mat='roof')  # veranda/galerie roof front
        s.box(-W2-1.85,-W2,-D2,D2,base+3.0,base+3.22,mat='roof')
        s.box(W2,W2+1.85,-D2,D2,base+3.0,base+3.22,mat='roof')
        for i in range(6): s.column(-W2+0.4+i*(W-0.8)/5,D2+1.7,base,base+3.0,0.13,mat='accent')
    s.dormer(-3.5,D2-1.2,'N',6.9,w=1.3,h=1.2,depth=1.4); s.dormer(3.5,D2-1.2,'N',6.9,w=1.3,h=1.2,depth=1.4)
    s.chimney(-4,0,7.4,9.3,0.7); s.chimney(4.5,-1,7.4,9.3,0.7)
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
    # Stage 5 fix: full three-sided two-story veranda/galerie
    for lvl,base in ((0,0.25),(1,3.55)):
        s.box(-W2-1.85,W2+1.85,D2,D2+1.85,base-0.22,base,mat='trim')  # decks, front
        s.box(-W2-1.85,-W2,-D2,D2,base-0.22,base,mat='trim'); s.box(W2,W2+1.85,-D2,D2,base-0.22,base,mat='trim')
        for i in range(6):
            u=-W2+0.4+i*(W-0.8)/5; s.box(u-0.12,u+0.12,D2+1.58,D2+1.82,base,base+3.0,mat='accent')  # 8x8 pillars
        for i in range(5):
            v=-D2+0.5+i*(D-1.0)/4
            s.box(-W2-1.82,-W2-1.58,v-0.12,v+0.12,base,base+3.0,mat='accent')
            s.box(W2+1.58,W2+1.82,v-0.12,v+0.12,base,base+3.0,mat='accent')
        s.rail(((-W2-1.7,D2+1.7),(W2+1.7,D2+1.7)),base,base+0.95,n=14)
        s.rail(((-W2-1.7,-D2+0.3),(-W2-1.7,D2+1.7)),base,base+0.95,n=10)
        s.rail(((W2+1.7,D2+1.7),(W2+1.7,-D2+0.3)),base,base+0.95,n=10)
    for t in (0.3,0.5,0.7): s.win(F,t,1.0,1.1,2.9); s.win(F,t,1.0,4.4,6.2)  # 1/1 rhythm behind veranda
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.0m from nomination form stories + photo proportion; Overture height 6.417632579803467 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
