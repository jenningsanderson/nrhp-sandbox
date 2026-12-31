#!/usr/bin/env python3
"""John Osterman Gas Station (09000543), 888 US 66, Peach Springs.
Evidence: 1929 one-story rock-faced concrete-block gas station, poured-concrete piers/foundation, corrugated-metal gable roof, stepped parapets, drive-thru canopy bay on north facade with two concrete pump islands and square concrete posts with chamfered corners/tapered bases, exposed eave rafters, pressed-metal canopy roof; storefront two display windows + shared concrete lintel, transom over door, garage bay paired wood doors, 6/9-light steel awning windows with concrete lintels/sills, east sliding wood garage door + ramp, round finial on NE pier. Text read; Photos PDF not digitized (placeholder), photos described in text.
MATCH: Point-in-footprint score90 dist0 area363.5m2 incl. canopy drive-thru; no other candidate within 370m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 21.2m at 9.8deg, v depth 21.0m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000543"; NAME="John Osterman Gas Station"; GERS="dac02110-c4e2-48d5-8474-0501e777fd51"
ANG=9.8; EAVE=4.6; TOTAL=6.2; W=21.2; D=21.0
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.5, 0.5, 0.52, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-113.42595342,35.52885150)
FOOTPRINTS=[
 {'gersId': 'dac02110-c4e2-48d5-8474-0501e777fd51', 'version': 1, 'outline': [[-113.4260303, 35.5287289], [-113.4258003, 35.5287613], [-113.4258298, 35.5288999], [-113.4259899, 35.5288773], [-113.4260002, 35.5289257], [-113.42607, 35.5289159], [-113.4260303, 35.5287289]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b9669714445b5cc09bf97a63adc3414021c8e64f405b5cc0fa714573aec34140622aa2cb405b5cc0c8adeefdb2c34140493b246b435b5cc0638c5940b2c34140bac55796435b5cc0c8c15bd6b3c34140a1f31abb445b5cc0ce6a2684b3c34140b9669714445b5cc09bf97a63adc34140",-113.42595342,35.52885150)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2-6.7),(W2,D2-6.7)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2-6.7)); Rt=((W2,D2-6.7),(W2,-D2))  # F = recessed station front wall
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2-6.7,0,EAVE)  # station block only; canopy bay void in front
    s.roof_gable(-W2,W2,-D2,D2-6.7,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.18,1.4,1.1,3.1,'rect')
    s.win(F,0.34,1.4,1.1,3.1,'rect')
    s.win(F,0.66,1.4,1.1,3.1,'rect')
    s.win(F,0.84,1.4,1.1,3.1,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.4,1.1,3.1,'rect')
    s.win(Lf,0.5,1.4,1.1,3.1,'rect')
    s.win(Lf,0.75,1.4,1.1,3.1,'rect')
    s.win(Rt,0.25,1.4,1.1,3.1,'rect')
    s.win(Rt,0.5,1.4,1.1,3.1,'rect')
    s.win(Rt,0.75,1.4,1.1,3.1,'rect')
    s.win(Bk,0.25,1.4,1.1,3.1,'rect')
    s.win(Bk,0.5,1.4,1.1,3.1,'rect')
    s.win(Bk,0.75,1.4,1.1,3.1,'rect')
    # Stage 3: materials/refinement + documented features
    s.win(F,0.5,3.2,0.25,3.3,'door')  # garage bay paired doors (over generic door)
    s.cyl(W2-0.3,D2-0.3,0.28,5.5,6.1,mat='trim')  # NE pier round finial
    # Stage 5 fix: canopy bay is open void within footprint; pump islands in it
    for u in (-7.6,-2.6,2.6,7.6):
        s.box(u-0.32,u+0.32,D2-0.45,D2-0.05,0,3.75,mat='trim')  # square canopy posts, tapered-base suggestion
        s.box(u-0.5,u+0.5,D2-0.6,D2+0.05,0,0.55,mat='wall')
    s.box(-W2,W2,D2-6.7,D2+0.15,3.75,4.05,mat='roof')  # pressed-metal canopy roof over void
    for i in range(9): s.box(-W2+0.8+i*2.45-0.09,-W2+0.8+i*2.45+0.09,D2-6.85,D2-6.55,3.35,3.78,mat='accent')  # exposed rafters
    s.box(-6.8,-1.2,D2-4.6,D2-3.2,0,0.3,mat='trim'); s.box(1.2,6.8,D2-4.6,D2-3.2,0,0.3,mat='trim')  # pump islands
    for u in (-4.0,4.0): s.box(u-0.35,u+0.35,D2-4.15,D2-3.65,0.3,1.65,mat='accent')  # pumps
    s.box(-W2,W2,D2-0.25,D2+0.05,4.05,4.95,mat='wall')  # stepped parapet over canopy edge
    s.box(-3.2,3.2,D2-0.25,D2+0.05,4.95,5.5,mat='wall')
    s.win(F,0.5,3.4,0.2,3.35,'door'); s.win(F,0.22,2.0,0.9,3.1); s.win(F,0.78,2.0,0.9,3.1)  # garage + display on recessed wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.2m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
