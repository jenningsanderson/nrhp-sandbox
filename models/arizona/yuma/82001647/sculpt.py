#!/usr/bin/env python3
"""Mexican Consulate (82001647), 129 W. 4th St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. c.1892 one-story adobe/brick cottage 35x32ft, rectangular plan, gabled roof main axis parallel to street with central gable on front plane, shingled roofs, L-shaped wood-frame porch, tall narrow discrete openings, simple detailing except porch fascia. Photo: north and western facades.
MATCH: identity_held: reassigned from nearest c8478519 (12x20m, east, consistent with 115 W.4th) to 80f63943 (10x13m, west) by address order (129 west of 115) and 35x32ft size convergence; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.2m at 0.0deg, v depth 13.1m, front facade at +v (front N). Modelled main mass u -3.9..5.8, v -2.8..7.6; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Plan axes un-swapped to documented ~35 ft front x 32 ft deep (10.2x9.75 m modelled); central front gable enlarged and L-porch given decks, fascia boards and outer-edge columns on both legs so the wrap reads.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001647"; NAME="Mexican Consulate"; GERS="80f63943-dc86-433c-a9b7-43c5ca18e08f"
ANG=0.04; EAVE=3.2; TOTAL=5.0; W=10.17; D=13.05
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-114.62132617,32.71948787)
U0,U1,V0,V1=-4.16,6.04,-2.45,7.3  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '80f63943-dc86-433c-a9b7-43c5ca18e08f', 'version': 1, 'outline': [[-114.6213705, 32.7195594], [-114.6213704, 32.7194628], [-114.6213462, 32.7194628], [-114.6213462, 32.7194414], [-114.6212618, 32.7194414], [-114.6212619, 32.7195594], [-114.6213705, 32.7195594]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bf0cc688c4a75cc0c343bd851a5c4040f5ac5a88c4a75cc02458665b175c40409c1fda22c4a75cc02458665b175c40409c1fda22c4a75cc0b931e2a7165c40404350dac0c2a75cc0b931e2a7165c40400db045c1c2a75cc0c343bd851a5c4040bf0cc688c4a75cc0c343bd851a5c4040",-114.62132617,32.71948787)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,3.2)
    s.roof_gable(U0,U1,V0,V1,3.2,5.0,axis='u',over=0.32)
    for t in (0.2,0.8): s.win(((U0,V1),(U1,V1)),t,0.8,0.9,2.6,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,1.0,0.15,2.6,'door')
    for t in (0.3,0.7):
        s.win(((U0,V0),(U0,V1)),t,0.8,0.9,2.6,'rect')
        s.win(((U1,V1),(U1,V0)),t,0.8,0.9,2.6,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.8,0.9,2.6,'rect')
    # central front gable, wider/taller so it reads over the porch
    s.roof_gable(0.94-1.9,0.94+1.9,V1-3.0,V1+0.35,3.05,4.75,axis='v',over=0.2)
    s.box(0.94-1.75,0.94+1.75,V1+0.18,V1+0.34,2.95,3.35,mat='trim')
    # L porch: front leg + west leg, decks, fascia, columns at outer edge
    s.box(U0-0.1,2.9,V1,V1+1.6,2.72,2.94,mat='roof')
    s.box(U0-1.6,U0,V0+1.2,V1+1.6,2.72,2.94,mat='roof')
    s.box(U0-0.1,2.9,V1+1.45,V1+1.62,2.45,2.94,mat='trim')
    s.box(U0-1.62,U0-1.45,V0+1.2,V1+1.6,2.45,2.94,mat='trim')
    s.box(U0-1.6,2.9,V1,V1+1.6,0,0.22,mat='trim')
    s.box(U0-1.6,U0,V0+1.2,V1,0,0.22,mat='trim')
    for u in (U0-1.35,-1.4,0.94,2.7): s.column(u,V1+1.4,0.22,2.72,0.09)
    for v in (V0+1.5,1.2,4.6): s.column(U0-1.4,v,0.22,2.72,0.09)
    s.band(U0,U1,V0,V1,2.95,3.2,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.0m from nomination form, story count and photo proportion; Overture height None noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
