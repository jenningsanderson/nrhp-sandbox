#!/usr/bin/env python3
"""Wright, Arthur W., House (86000441), 300 Fourth Ave. NW, Austin.
Evidence: NPS nomination Section 7 + Photos PDF viewed. Two-story frame Italianate, clapboard, low-pitched narrow gables, large paired scroll brackets, tall narrow rounded/arched 2/2 windows with keystones and heavy corniced moldings, shallow rectangular east bays flat-roofed with paired rounded windows/rosettes/dentils, rusticated limestone foundation, leaded front window, paired front-gable windows; post-1905 Classical Revival enclosed front porch, Tuscan columns, lattice base. Photo viewed.
MATCH: identity_held assumptive nearest score17.6 dist22.4m area98m2 height8.75m; 578m2 SE and 926m2 NE candidates rejected as oversize neighbouring complexes. Small tall footprint fits house core; porch/bays extend beyond outline.
Frame: u width 8.2m at 178.14deg, v depth 12.65m, front facade at +v, centre offset (0.75,-1.03).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86000441"; NAME='Wright, Arthur W., House'; GERS="a51f35b9-88f3-4467-9d81-b77dd5d2a0ca"
ANG=178.14; EAVE=7.6; TOTAL=9.6; W=8.2; D=12.65; CU=0.75; CV=-1.03
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.4, 0.3, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-92.97760733333332,43.67015273333334)
FOOTPRINTS=[{'gersId': 'a51f35b9-88f3-4467-9d81-b77dd5d2a0ca', 'version': 4, 'outline': [[-92.9776646, 43.6702207], [-92.9776697, 43.6701063], [-92.9775908, 43.6701045], [-92.9775895, 43.6701336], [-92.9775666, 43.670133], [-92.9775628, 43.6702183], [-92.9776646, 43.6702207]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003edd8a0e923e57c016cdb9cac9d5454092f2ee23923e57c0faab110bc6d54540b6b700d9903e57c08333f8fbc5d545406eda8cd3903e57c0b2f913f0c6d545405d2a8073903e57c0357c0bebc6d5454051f28f63903e57c022d797b6c9d545403edd8a0e923e57c016cdb9cac9d54540",-92.97760733333332,43.67015273333334)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-W2,W2,-D2,-1,0,EAVE-0.8); s.roof_gable(-W2,W2,-D2,-1,EAVE-0.8,9.0,axis='u',over=0.4)
    # Stage 2: openings/features
    s.win(F,0.35,1.0,1.1,3.6,'arch'); s.win(F,0.68,1.1,0.25,3.2,'door')
    s.win(F,0.35,0.85,4.3,6.9,'arch'); s.win(F,0.68,0.85,4.3,6.9,'arch')
    for t in (0.25,0.55,0.85): s.win(Rt,t,0.9,1.2,3.6,'arch'); s.win(Rt,t,0.9,4.3,6.8,'arch'); s.win(Lf,t,0.9,1.2,3.6,'arch')
    # Stage 3: materials/refinement
    s.box(-W2-0.4,W2+0.4,D2,D2+2.6,0,3.15,mat='wall'); s.box(-W2-0.65,W2+0.65,D2-0.1,D2+2.85,3.15,3.5,mat='roof')
    for t in (0.14,0.38,0.62,0.86): s.win(((-W2-0.4,D2+2.61),(W2+0.4,D2+2.61)),t,1.55,0.75,2.95)
    for u in (-W2-0.2,0,W2+0.2): s.column(u,D2+2.65,0.3,3.15,0.13)
    s.brackets(F,7.55,n=10); s.band(-W2,W2,-D2,D2,7.15,7.6,mat='trim',off=0.1)
    s.box(W2,W2+0.8,-1.6,1.6,0,6.8,mat='wall'); s.box(W2-0.1,W2+0.95,-1.75,1.75,6.8,7.05,mat='roof')
    s.steps(((-W2-0.4,D2+2.61),(W2+0.4,D2+2.61)),0.86,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 9.6m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
