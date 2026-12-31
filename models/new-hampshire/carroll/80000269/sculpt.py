#!/usr/bin/env python3
"""Cook Memorial Library (80000269), Main St., Tamworth.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 1-story+basement+attic rectangular frame 28x32ft, gable roof hipped ends, deep eaves paired brackets, NW low tower arched door, clock 2nd story, high-pitched flared roof; upper ornamental cut shingles, lower clapboard, all white; front paired windows under hipped pent roof on turned brackets, Palladian window in gable; stone foundation; small west addition behind tower. Photos front (tower right looking south) and rear/side.
MATCH: Chosen a915ebb8 v4 score35.6 dist4.4m area225.0 (includes west addition/merged ML extent, larger than 28x32ft main body). Rejected 941b9c3a east neighbour, cc0d9c21 south smaller building, 07ec13f0 west oversize merged footprint. Anchor = footprint ring vertex-mean, never NRHP point [-71.26539281099997, 43.85959536300004].
Frame: u at 0deg, U -7.99..9.799999999999999, V -5.96..8.209999999999999 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000269"; NAME='Cook Memorial Library'; GERS="a915ebb8-ff93-4478-b96c-412448081a78"
ANG=0; EAVE=5.2; TOTAL=8.0
U0=-7.99; U1=9.799999999999999; V0=-5.96; V1=8.209999999999999
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.26552723333333, 43.859686399999994)
FOOTPRINTS=[
 {'gersId': 'a915ebb8-ff93-4478-b96c-412448081a78', 'version': 4, 'outline': [[-71.2654033, 43.8596345], [-71.265409, 43.859762], [-71.2656287, 43.8597569], [-71.2656247, 43.8596661], [-71.2655497, 43.8596678], [-71.265548, 43.8596311], [-71.2654033, 43.8596345]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000008701f5efcd051c0b401d88008ee45401ac40776fcd051c0fa2b64ae0cee454041d8840f00d151c053019c830cee4540a1e0bdfeffd051c06c7dec8909ee45409b3d2bc4fed051c04e362f9809ee45402ae109bdfed051c0f08f526408ee454008701f5efcd051c0b401d88008ee4540",-71.26552723333333,43.859686399999994)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: main body at nomination size 28x32ft (8.5x9.8m) inside the merged
    # footprint; west addition shrunk behind the tower; merged east extent unused.
    A0,A1,B0,B1=-3.9,4.6,-3.2,6.6  # main body, front gable end at B1
    s.walls(A0,A1,B0,B1,0,EAVE)
    # gable roof (ridge along v) with hipped/clipped ends: side slopes to a ridge,
    # gable wall triangles front/back topped by small hip caps
    CU,RL,RH=0.35,(-2.2,5.6),TOTAL
    s.B.g.quad('roof',P(s.T(A0-0.55,B0-0.55),EAVE),P(s.T(A0-0.55,B1+0.55),EAVE),
               P(s.T(CU,RL[1]),RH),P(s.T(CU,RL[0]),RH))  # west slope
    s.B.g.quad('roof',P(s.T(A1+0.55,B1+0.55),EAVE),P(s.T(A1+0.55,B0-0.55),EAVE),
               P(s.T(CU,RL[0]),RH),P(s.T(CU,RL[1]),RH))  # east slope
    for v,rv,sgn in ((B1,RL[1],1),(B0,RL[0],-1)):
        apex=(CU,v); ah=7.35
        s.B.g.triangle('wall',P(s.T(A0,v),EAVE),P(s.T(A1,v),EAVE),P(s.T(*apex),ah))  # gable wall
        s.B.g.triangle('roof',P(s.T(A0-0.55,v+0.55*sgn),EAVE),P(s.T(*apex),ah),P(s.T(CU,rv),RH))
        s.B.g.triangle('roof',P(s.T(*apex),ah),P(s.T(A1+0.55,v+0.55*sgn),EAVE),P(s.T(CU,rv),RH))
    s.walls(U0+0.3,-3.7,V1-4.2,V1-0.3,0,7.4)  # NW clock tower, overlaps main corner
    s.pyramid(U0+1.95,V1-2.25,2.3,2.6,6.95,7.75)  # flared skirt of tower cap
    s.pyramid(U0+1.95,V1-2.25,1.95,2.25,7.4,11.0)  # high-pitched tower roof
    s.walls(U0+0.3,U0+2.8,B0,V1-4.2,0,3.4)  # small west addition behind tower (shrunk)
    s.roof_shed_u(U0+0.3,U0+2.8,B0,V1-4.2,3.9,3.4,over=0.25)
    s.win(((U0+0.3,V1-0.3),(-3.7,V1-0.3)),0.5,1.15,0.2,2.9,'arch')  # tower arched door
    s.win(((U0+0.3,V1-0.3),(-3.7,V1-0.3)),0.5,1.5,4.9,6.4,'disc')  # clock
    F=((A0,B1),(A1,B1)); Bk=((A1,B0),(A0,B0)); Lf=((A0,B0),(A0,B1)); Rt=((A1,B1),(A1,B0))
    for u in (1.7,2.95):  # front paired windows, regular pair
        s.win(F,(u-A0)/(A1-A0),0.95,1.1,3.2)
    s.win(F,0.5,2.1,5.45,7.15,'arch')  # Palladian window in front gable
    s.win(Bk,0.5,1.4,5.45,7.0,'arch')  # rear gable window
    for t in (0.3,0.55,0.8): s.win(Rt,t,0.95,1.2,3.2)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.2,3.2); s.win(Lf,t,0.95,1.2,3.2)
    s.box(1.0,3.65,B1,B1+0.85,3.45,3.72,mat='roof')  # hipped pent roof over the pair
    s.brackets(((1.05,B1+0.8),(3.6,B1+0.8)),3.45,n=4)  # turned brackets under pent roof
    s.band(A0,A1,B0,B1,0,0.65,mat='accent',off=0.06)  # stone foundation
    s.band(A0,A1,B0,B1,4.65,5.2,mat='trim',off=0.09)  # cut-shingle band
    s.brackets(((A0+0.2,B1+0.35),(A1-0.2,B1+0.35)),5.15,n=8)  # paired eave brackets
    s.chimney(2.6,-1.2,7.0,8.8,0.7,mat='accent')
    s.steps(((U0+0.3,V1-0.3),(-3.7,V1-0.3)),0.5,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
