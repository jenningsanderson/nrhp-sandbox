#!/usr/bin/env python3
"""Congdon, Stephen and Persis Hart Browne, House (100001956), 2928 N. Orlando St., Tucson.
Evidence: 1959 Arthur Brown Southern California/Arizona contemporary: L-plan, east wing N-S public, north wing E-W bedrooms, mortar-washed burnt-adobe wall planes alternating with floor-to-ceiling steel-sash window walls/sliding doors, low-slope heavy-timber roof deep overhangs, clerestory ribbon on south/west partial-height walls, deep recessed porches, small plastered true-adobe rooms SE corner. Section 7 read; Photos stub, text-only.
MATCH: identity_held: score 33.3 (<34), dist 6.7m nearest, area 616.0m2; 140m2 candidate 17.4m south rejected as 2016 free-standing garage (16ft south per nomination); L-plan size/address convergence, assumptive nearest<=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 0deg, v depth 30m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001956"; NAME='Congdon, Stephen and Persis Hart Browne, House'; GERS="be7f3dbd-0b55-422e-89fc-feec3962c2e9"
ANG=0; EAVE=3.4; TOTAL=4.3; W=30; D=30
WALL=[0.50, 0.26, 0.17, 1]; ROOF=[0.80, 0.74, 0.63, 1]; ACCENT=[0.06, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-110.88686183,32.26007124)
FOOTPRINTS=[
 {'gersId': 'be7f3dbd-0b55-422e-89fc-feec3962c2e9', 'version': 2, 'outline': [[-110.8868718, 32.2602261], [-110.8868761, 32.260182], [-110.8870632, 32.260195], [-110.8870716, 32.2601082], [-110.8868529, 32.2600931], [-110.8868706, 32.2599113], [-110.8867811, 32.2599051], [-110.8867777, 32.2599395], [-110.8867401, 32.2599369], [-110.8867132, 32.2602152], [-110.8868718, 32.2602261]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a82ff081c2b85bc06688be164f214040a846f993c2b85bc00281cea44d2140400c5fbaa4c5b85bc097cadb114e21404077cdf5c7c5b85bc0f135ba394b2140403777aa32c2b85bc027350fbb4a2140402bb2e77cc2b85bc030ae02c6442140407fcd8305c1b85bc024480092442140409d1441f7c0b85bc024b891b24521404050638c59c0b85bc00643c29c452140409ebbb8e8bfb85bc007f64ebb4e214040a82ff081c2b85bc06688be164f214040",-110.88686183,32.26007124)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: burnt adobe reads burnt (dark saturated wall, not pale beige);
    # pale low-slope roof planes + dark timber fascia/beam-ends for contrast.
    pwalls(s,3,15,-15,15,0,3.4); s.roof_shed_u(3,15,-15,15,3.9,3.4,over=0.9)   # east public wing
    pwalls(s,-15,3,5,15,0,3.4); s.roof_shed_v(-15,3,5,15,3.9,3.4,over=0.9)    # north bedroom wing
    s.band(3,15,-15,15,3.18,3.42,mat='accent',off=0.55)   # heavy-timber fascia, deep overhang
    s.band(-15,3,5,15,3.18,3.42,mat='accent',off=0.55)
    for u in range(-13,15,3): s.box(u-0.09,u+0.09,15.0,15.95,3.05,3.25,mat='accent')  # beam ends north
    for v in range(-13,15,3): s.box(15.0,15.95,v-0.09,v+0.09,3.05,3.25,mat='accent')  # beam ends east
    # floor-to-ceiling window walls: panelized dark-glass bays alternating with adobe piers
    for t in (0.13,0.32,0.51,0.70,0.89): s.win(((-15,15),(15,15)),t,3.6,0.22,3.05)
    for t in (0.14,0.34,0.54,0.74,0.90): s.win(((15,-15),(15,15)),t,3.4,0.22,3.05)
    # clerestory ribbons on partial-height south/west adobe walls
    for t in (0.25,0.6): s.win(((15,-15),(3,-15)),t,3.0,2.35,3.22)
    for t in (0.25,0.55,0.85): s.win(((-15,15),(-15,5)),t,2.2,2.35,3.22)
    for t in (0.3,0.7): s.win(((-15,5),(3,5)),t,1.4,0.95,2.65)
    s.win(((3,-15),(3,5)),0.35,1.4,0.2,2.7,'door')
    # deep recessed porch in L corner, attached both wings
    s.box(-6,3,-2,5,2.95,3.18,mat='trim'); s.box(-6,3,-2,5,0,0.22,mat='trim')
    for u,v in ((-5.6,-1.6),(2.6,-1.6),(-5.6,4.6)): s.column(u,v,0,2.95,0.13,mat='accent')
    # SE plastered true-adobe rooms: pale plaster faces distinct from burnt adobe
    s.seg((9,-15),(15,-15),0.12,3.05,mat='trim',off=0.06)
    s.seg((15,-15),(15,-12.5),0.12,3.05,mat='trim',off=0.06)
    s.win(((9,-15),(15,-15)),0.5,1.3,1.0,2.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.3m from nomination stories/dimensions and text proportion; Overture height 3.8192875385284424 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
