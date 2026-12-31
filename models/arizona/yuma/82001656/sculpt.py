#!/usr/bin/env python3
"""Russell-Williamson House (82001656), 652 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. One-story frame house, basic rectangle about 20ft wide x 50ft deep, hip roof over main body, offset gable over bay window on front facade, recessed porch beside bay with main entry on two round columns, composition shingles, clapboard walls, decorative floral molding from circular ventilator in front gable. Photo: front gable with circular vent, porch left, bay right.
MATCH: identity_held: reassigned from marginally nearer f35bd201 (13x14m, north neighbour) to fe2d0657 (17m deep E-W x 9m wide, directly west of point) by 20x50ft size/orientation convergence; assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.9m at -91.0deg, v depth 16.9m, front facade at +v (front E). Modelled main mass u -4.2..4.2, v -5.8..9.4; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Modelled width cut from 8.35 m to documented 20 ft front (6.10 m; depth kept ~50 ft), restoring offset bay/porch composition; ventilator centred in the bay gable.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001656"; NAME="Russell-Williamson House"; GERS="fe2d0657-5e28-42df-95fd-907a1e759346"
ANG=-90.97; EAVE=3.2; TOTAL=5.1; W=8.88; D=16.94
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.4, 0.34, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-114.62241505,32.71513247)
U0,U1,V0,V1=-3.06,3.04,-5.84,9.41  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': 'fe2d0657-5e28-42df-95fd-907a1e759346', 'version': 4, 'outline': [[-114.6224523, 32.7151733], [-114.6224531, 32.7151327], [-114.6224864, 32.7151332], [-114.6224872, 32.7150935], [-114.6223065, 32.7150909], [-114.6223048, 32.7151712], [-114.6224523, 32.7151733]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007bf42b42d6a75cc0773c77cc8a5b4040cef28645d6a75cc06c66e377895b40401b8d32d1d6a75cc05424157c895b40406e8b8dd4d6a75cc0850a0e2f885b4040a565a4ded3a75cc067953e19885b4040340983d7d3a75cc04285d9ba8a5b40407bf42b42d6a75cc0773c77cc8a5b4040",-114.62241505,32.71513247)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,3.2)
    s.roof_hip(U0,U1,V0,V1,3.2,5.1,inset=2.7,over=0.32)
    s.win(((U0,V1),(U1,V1)),0.74,1.35,0.8,2.7,'rect')
    s.win(((U0,V1),(U1,V1)),0.26,1.05,0.15,2.7,'door')
    for t in (0.3,0.65):
        s.win(((U0,V0),(U0,V1)),t,0.9,0.9,2.6,'rect')
        s.win(((U1,V1),(U1,V0)),t,0.9,0.9,2.6,'rect')
        s.win(((U1,V0),(U0,V0)),t,0.9,0.9,2.6,'rect')
    s.roof_gable(0.15,U1-0.1,V1-3.2,V1+0.55,3.2,4.9,axis='v',over=0.2)  # offset gable over bay
    s.box(0.35,U1-0.3,V1,V1+0.55,0.45,2.95,mat='wall')  # bay projection
    s.win(((0.35,V1+0.55),(U1-0.3,V1+0.55)),0.5,1.35,0.85,2.65)
    s.win(((0.15,V1+0.55),(U1-0.1,V1+0.55)),0.5,0.65,3.75,4.4,'disc')  # circular ventilator in gable
    s.box(U0+0.15,-0.1,V1,V1+1.5,2.85,3.08,mat='roof')  # recessed porch roof
    s.column(U0+0.4,V1+1.3,0,2.85,0.1); s.column(-0.35,V1+1.3,0,2.85,0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.1m from nomination form, story count and photo proportion; Overture height 4.491901397705078 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
