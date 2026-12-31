#!/usr/bin/env python3
"""Dean House (76000433), 1520 Beech St., Texarkana.
Evidence: 1911 two-story weatherboard Colonial Revival Dean-Daniel House, front west; massive two-story front portico full entablature triglyphs/mutules on large paired Tuscan columns, three bays, irregular roofline, massive central dormer Palladian window Gibbs surround, front door sidelights/transom Classical architrave, bracketed box cornices, porte-cochere south paired columns on piers, porches north+east, stepped two-tier walkway. Section 7 read.
MATCH: Rejected nearest 38m2 shed/garage (score38.4 dist1.6m, too small for two-story house); chosen 314m2 house dist15.9m score24.1, cardinal 18.9x18.3m. Assumptive, identity_held.
Frame: u width 18.9m at 90deg, v depth 18.3m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000433"; NAME="Dean House"; GERS="9ec1c2ad-c5e7-4eb6-8bf3-744c2f943148"
ANG=90; EAVE=7.2; TOTAL=9.8; W=18.9; D=18.3
U0=-9.5; U1=9.4; V0=-7.8; V1=10.5
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.34, 0.36, 1]; ACCENT=[0.96, 0.94, 0.9, 1]; TEXTURE="clapboard"
ANCHOR=(-94.03857867,33.43874638)
FOOTPRINTS=[
 {'gersId': '9ec1c2ad-c5e7-4eb6-8bf3-744c2f943148', 'version': 5, 'outline': [[-94.0386192, 33.4388224], [-94.0386191, 33.4388312], [-94.038691, 33.4388315], [-94.0386919, 33.4386611], [-94.0386188, 33.4386608], [-94.0386187, 33.4386705], [-94.0385233, 33.4386702], [-94.0385232, 33.4386812], [-94.0384951, 33.4386811], [-94.0384945, 33.4388122], [-94.0385247, 33.4388123], [-94.0385246, 33.4388221], [-94.0386192, 33.4388224]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000da3faabc788257c0496018552bb8404010e03ebc788257c0733bea9e2bb8404092e9d0e9798257c0317a6ea12bb84040b04797ed798257c08143030c26b84040b0c0fcba788257c0c3047f0926b84040e66091ba788257c0289cdd5a26b8404093686e2a778257c0695d595826b84040c908032a778257c05daf9fb426b840409ae326b4768257c0c8efc8b326b84040dba4a2b1768257c0fc0a88ff2ab84040a5a54d30778257c091ca5e002bb84040db45e22f778257c08b2194522bb84040da3faabc788257c0496018552bb84040",-94.03857867,33.43874638)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.2)
    s.roof_hip(U0,U1,V0,V1,7.2,9.8,4.5,over=0.55)
    s.box(-7,7,8.0,10.5,0,0.55,mat='trim')
# STAGE2
    s.win(F,0.5,1.6,0.55,3.6,'door'); s.win(F,0.5,1.4,4.5,6.9,'door')
    for t in (0.18,0.82): s.win(F,t,1.3,1.2,3.8); s.win(F,t,1.3,4.5,6.9)
    for seg in (L,R):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.2,1.2,3.8); s.win(seg,t,1.2,4.5,6.9)
    for t in (0.35,0.65): s.win(B,t,1.2,1.2,3.8); s.win(B,t,1.2,4.5,6.9)
    s.dormer(0,9.2,'S',7.6,w=3.0,h=1.7,depth=1.8)
# STAGE3
    s.box(-7.2,7.2,9.9,10.7,7.0,7.7,mat='trim')  # portico entablature
    s.box(-7.2,7.2,8.0,10.7,7.7,8.0,mat='roof')
    for u in (-6.4,-5.6,-2.2,2.2,5.6,6.4): s.column(u,10.35,0.55,7.0,0.30,mat='trim')
    s.band(U0,U1,V0,V1,6.85,7.2,mat='trim',off=0.14)
    s.box(U0-2.6,U0,-2,5,5.2,5.5,mat='roof')  # south porte-cochere roof (u- is south)
    for v in (-1.5,4.5): s.column(U0-2.3,v,0,5.2,0.20,mat='trim')
    s.chimney(-5,-3,8.0,10.5,0.85); s.chimney(5,2,8.0,10.5,0.85)
    s.steps(F,0.5,w=3.4,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.8m from nomination form, storey count and photo proportion; Overture height 6.42m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
