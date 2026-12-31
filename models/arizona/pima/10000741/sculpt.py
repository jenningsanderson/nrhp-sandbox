#!/usr/bin/env python3
"""First Joesler House (10000741), 3408 E. Fairmount St, Tucson.
Evidence: First Joesler House 1930: primarily one-story white rough stucco, red clay Mission-tile pitched roofs varied heights, projecting front-gabled/hipped wings with courtyards between, central living room highest hipped roof, single second-story studio tower SW of living wing hipped + wrought-iron weathervane, exterior stucco stair to studio, rust wood double-hung/casements, arched openings west bedroom wing, plain east wall grouped windows. Section 7 read; Photos stub, text-only.
MATCH: identity_held: score 32.7 (<34), dist 7.3m nearest, area 135.1m2 (partial/main block; house wings compressed into footprint); 151m2 candidate 20.6m west rejected as neighbouring house, size/address convergence assumptive nearest<=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13m at 0deg, v depth 12m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000741"; NAME='First Joesler House'; GERS="e0a448ad-7c77-4c34-883e-f4591e266bf7"
ANG=0; EAVE=4.2; TOTAL=7.2; W=13; D=12
WALL=[0.94, 0.91, 0.85, 1]; ROOF=[0.56, 0.27, 0.17, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-110.92057763,32.24135881)
FOOTPRINTS=[
 {'gersId': 'e0a448ad-7c77-4c34-883e-f4591e266bf7', 'version': 2, 'outline': [[-110.9206046, 32.241391], [-110.9206616, 32.2413906], [-110.9206607, 32.2413119], [-110.9205526, 32.2413128], [-110.9205524, 32.2412891], [-110.9205162, 32.2412894], [-110.9205174, 32.2414045], [-110.9205531, 32.2414042], [-110.920553, 32.2413975], [-110.9206047, 32.2413971], [-110.9206046, 32.241391]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000005638e2febba5bc03d4679e6e51e4040b7aba11eecba5bc0ea471ee3e51e4040994ddb1aecba5bc05c51ef4ee31e4040dbcf7355eaba5bc0980d7c56e31e404047109d54eaba5bc0ceb0ac8fe21e40400b9cc7bce9ba5bc08cef3092e21e40408819d0c1e9ba5bc0ba4db857e61e4040d0ae8c57eaba5bc0fb0e3455e61e4040054f2157eaba5bc007ebff1ce61e4040cfc2f92febba5bc0b4eca419e61e404005638e2febba5bc03d4679e6e51e4040",-110.92057763,32.24135881)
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
    # Stage 5 fix: projecting wings with real courtyard voids between them, all
    # compressed inside the partial footprint; central living recessed, highest hip.
    pwalls(s,-6.5,-3.9,-4,6,0,3.5); s.roof_gable(-6.5,-3.9,-4,6,3.5,4.9,axis='v',over=0.32)  # west bedroom wing
    pwalls(s,-2.3,2.3,-6,2.6,0,4.3); s.roof_hip(-2.3,2.3,-6,2.6,4.3,5.9,1.7,over=0.32)        # central living, highest
    pwalls(s,3.9,6.5,-4,6,0,3.5); s.roof_gable(3.9,6.5,-4,6,3.5,4.9,axis='v',over=0.32)       # east wing
    # courtyard voids between wings: paving + low stucco courtyard walls with arch gap
    for u0,u1 in ((-3.9,-2.3),(2.3,3.9)):
        s.box(u0,u1,2.6,6,0,0.18,mat='trim')
        s.box(u0,u0+0.55,5.75,6.0,0,1.15,mat='wall'); s.box(u1-0.55,u1,5.75,6.0,0,1.15,mat='wall')
        s.box(u0,u1,5.75,6.0,1.95,2.2,mat='wall')  # arch lintel over courtyard entry gap
    # studio tower above central/west, within total height; weathervane stem
    pwalls(s,-2.4,0.2,0.2,2.6,4.1,6.1); s.roof_hip(-2.4,0.2,0.2,2.6,6.1,7.0,0.9,over=0.28)
    s.column(-1.1,1.4,7.0,7.45,0.035,mat='accent')
    s.win(((-2.4,2.6),(0.2,2.6)),0.5,1.3,4.6,5.85)
    # exterior stucco stair in west courtyard up to studio
    s.box(-3.85,-3.0,3.2,4.1,0,1.35,mat='wall'); s.box(-3.85,-3.0,4.1,4.9,0,2.7,mat='wall'); s.box(-3.85,-3.0,4.9,5.6,0,4.05,mat='wall')
    # arched west openings (front + courtyard face), grouped east windows, central picture
    for t in (0.32,0.72): s.win(((-6.5,6),(-3.9,6)),t,1.2,0.65,2.95,'arch')
    for t in (0.35,0.75): s.win(((-3.9,2.6),(-3.9,6)),t,1.05,0.65,2.8,'arch')
    for t in (0.3,0.7): s.win(((3.9,6),(6.5,6)),t,1.1,1.0,2.9)
    for t in (0.25,0.5,0.75): s.win(((6.5,-4),(6.5,6)),t,1.0,1.0,2.9)
    s.win(((-2.3,2.6),(2.3,2.6)),0.5,1.9,0.8,3.6)
    for seg in (((-6.5,-4),(-3.9,-4)),((-2.3,-6),(2.3,-6)),((3.9,-4),(6.5,-4))):
        for t in (0.3,0.7): s.win(seg,t,1.15,1.0,2.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.2m from nomination stories/dimensions and text proportion; Overture height 3.3827991485595703 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
