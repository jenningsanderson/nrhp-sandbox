#!/usr/bin/env python3
"""Walker, James, Nursing School Quarters (89000944), 1020 Rankin St., Wilmington.
Evidence: NPS PDFs not-digitized placeholders. NARA nomination extract: 1921 four-story brick dormitory on raised basement, facade 19 bays, solarium section at north end, later south addition and centred rear (east) addition, original 6/6 sash, concrete foundation, asphalt roof, metal cornices, wood solariums; two porticoes removed after 1966 (not modelled). Front is west (-v); rear addition east is within/flagged beyond footprint.
MATCH: Chosen candidate 0: score 39.2, dist 0.8 m, area 572.7 m2; all other candidates >176 m score 0. 52.5 m length fits 19-bay facade at ~2.7 m/bay; depth 10.8 m.
Frame: u width 52.5m at -94.6deg, v depth 10.8m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000944"; NAME='Walker, James, Nursing School Quarters'; GERS="b2c44ba9-72ce-4645-beca-073495804ab6"
ANG=-94.6; EAVE=15.0; TOTAL=15.8; W=52.5; D=10.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-77.93612685,34.241149050000004)
FOOTPRINTS=[{'gersId': 'b2c44ba9-72ce-4645-beca-073495804ab6', 'version': 2, 'outline': [[-77.9361628, 34.2413896], [-77.9362084, 34.2409162], [-77.9360909, 34.2409085], [-77.9360453, 34.2413819], [-77.9361628, 34.2413896]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d66e6017ea7b53c019ccbadae51e4140640fa3d6ea7b53c0ce099057d61e41405365cee9e87b53c00a6af816d61e4140c5c48b2ae87b53c0552c239ae51e4140d66e6017ea7b53c019ccbadae51e4140",-77.93612685,34.241149050000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat asphalt roof/parapet cap
    F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))  # front west (-v), rear east (+v)
    for i in range(19):
        t=(i+0.5)/19
        for h0,h1 in ((1.6,3.4),(5.0,7.0),(8.4,10.4),(11.8,13.8)):
            if h0>11 and i<3:
                continue  # north-end top floor is the glazed solarium, below
            s.win(F,t,1.05,h0,h1)  # incl. centre bay above the door
            s.win(Bk,t,1.05,h0,h1)
    s.win(F,0.5,1.8,0.2,3.2,'door')
    for seg in (((-W2,-D2),(-W2,D2)),((W2,D2),(W2,-D2))):
        for t in (0.3,0.7):
            for h0,h1 in ((5.0,7.0),(8.4,10.4),(11.8,13.8)):
                if seg[0][0]==-W2 and h0>11:
                    continue  # solarium end glazing, below
                s.win(seg,t,1.0,h0,h1)
    # north-end wood solarium (u- = north): glazed panels in cream framing
    # on front, rear and end, within the footprint (no solid block)
    for seg,n,w in ((((-W2,-D2),(-W2+7.5,-D2)),4,1.45),
                    (((-W2+7.5,D2),(-W2,D2)),4,1.45),
                    (((-W2,D2),(-W2,-D2)),3,2.8)):
        for i in range(n):
            s.win(seg,(i+0.5)/n,w,11.75,14.35)
    s.box(-W2-0.06,-W2+7.5,-D2-0.06,D2+0.06,14.35,14.62,mat='trim')  # solarium head frame
    s.box(-W2-0.06,-W2+7.5,-D2-0.06,D2+0.06,11.45,11.75,mat='trim')  # solarium sill frame
    for i in range(5):  # solarium mullion posts, front and rear
        u=-W2+7.5*i/4
        s.box(u-0.09,u+0.09,-D2-0.10,-D2+0.02,11.6,14.5,mat='trim')
        s.box(u-0.09,u+0.09,D2-0.02,D2+0.10,11.6,14.5,mat='trim')
    # later south addition lies within the rectangular footprint; mark its
    # joint with a vertical trim strip rather than protruding past it
    s.box(W2-8.62,W2-8.38,-D2-0.08,-D2+0.02,1.25,14.55,mat='trim')
    s.box(W2-8.62,W2-8.38,D2-0.02,D2+0.08,1.25,14.55,mat='trim')
    s.band(-W2,W2,-D2,D2,14.55,15.0,mat='trim',off=0.14)  # metal cornice
    s.band(-W2,W2,-D2,D2,0,1.25,mat='trim',off=0.08)  # raised basement
    s.steps(F,0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 15.8m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
