#!/usr/bin/env python3
"""Galena Creek Schoolhouse (11000255), 16000 Callahan Rd., Reno.
Evidence read/viewed: 1940 WPA stone school 841sqft cross-gable L plan gables near front north, main E-W front east, short north wing cloakroom/toilet, stone chimney junction near peak, medium main gable steeper wing composition shingles slight eaves, board-batten gable ends metal vents, entry east offset stone steps, small windows stone sills, 14ft bank four 6/6 windows south. Photos PDF not digitized: text-only.
MATCH: Top 7f71f7bf score59.3 dist1.7m area109m2 name Galena Creek Historic Schoolhouse accepted.
Frame: u at 0deg from east, u -5..5m, v -6.4..6.4m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.81775456, 39.36079108), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.40); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="11000255"; NAME='Galena Creek Schoolhouse'; GERS="7f71f7bf-05f3-483c-b629-98eb1044daad"
ANG=0; EAVE=3.7; TOTAL=6.3
U0,U1,V0,V1=-5,5,-6.4,6.4
WALL=[0.58, 0.5, 0.4, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.66, 0.57, 0.46, 1]; TEXTURE="stone"
ANCHOR=(-119.81775456,39.36079108)
FOOTPRINTS=[
 {'gersId': '7f71f7bf-05f3-483c-b629-98eb1044daad', 'version': 1, 'outline': [[-119.8176807, 39.3608078], [-119.8177231, 39.3608083], [-119.8177242, 39.3608409], [-119.8177749, 39.3608426], [-119.8177741, 39.360807], [-119.8177953, 39.360807], [-119.817794, 39.3607765], [-119.8177981, 39.3607767], [-119.8177958, 39.3607218], [-119.8176854, 39.3607222], [-119.8176807, 39.3608078]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000081446ee154f45dc0249232f32eae4340c2eb449355f45dc00c5064f72eae43407509e29755f45dc09447dc0830ae434057bf886c56f45dc076001f1730ae434003c12d6956f45dc07d957cec2eae4340a41419c256f45dc07d957cec2eae43405d37a5bc56f45dc02a55a2ec2dae4340c88ed7cd56f45dc054d44fee2dae434098f331c456f45dc025fac6212cae4340abda24f554f45dc078f821252cae434081446ee154f45dc0249232f32eae4340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,-6.4,2.2,0,EAVE)  # main mass
    s.roof_gable(U0,U1,-6.4,2.2,EAVE,TOTAL,axis='u',over=.4)
    s.walls(1.8,5,2.2,6.4,0,3.5)  # north wing front-east
    s.roof_gable(1.8,5,2.2,6.4,3.5,6.5,axis='v',over=.35)
    s.win(Rt,.42,1.05,.35,2.65,'door'); s.steps(Rt,.42,w=2.1,top=.4,n=3)  # stone steps
    s.win(Rt,.14,.95,1.25,2.45); s.win(Rt,.72,1.1,1.15,2.55)
    for t in (.16,.38,.6,.82):
        s.win(Bk,t,1.05,1.05,2.95)  # south window bank
        u=U1-t*(U1-U0); s.box(u-.66,u+.66,V0-.2,V0,0.9,1.04,mat='accent')  # stone sill
    for t in (.3,.72): s.win(((1.8,6.4),(5,6.4)),t,.95,1.2,2.7)  # wing front only
    s.win(Lf,.5,1.0,1.2,2.7); s.win(Lf,.5,.55,4.45,5.25,'disc')  # metal vents
    s.win(((1.8,6.4),(5,6.4)),.5,.5,4.5,5.25,'disc')
    for x in (U0,U1):  # board-and-batten gable ends, clipped to roof slope
        for v in (-4.6,-3.2,-1.8,-.4,1.0):
            top=TOTAL-(TOTAL-EAVE)*abs(v+2.1)/4.3-.12
            s.box(x-.08,x+.08,v-.07,v+.07,EAVE,top,mat='trim')
    s.box(U1,U1+.2,-2.2,-.9,1.08,1.22,mat='accent')
    s.box(U1,U1+1.15,-.15,.15,0,.5,mat='accent'); s.box(U1,U1+1.15,2.25,2.55,0,.5,mat='accent')
    s.chimney(2.2,2.2,3.8,6.9,.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.7m/total 6.3m from nomination form, photo proportion and Overture height None.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.40)"}))
if __name__=="__main__":
    main()
