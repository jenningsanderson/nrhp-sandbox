#!/usr/bin/env python3
"""Lane, Deacon Samuel and Jabez, Homestead (83001148), Portsmouth Ave., Stratham.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. 1807 Federal principal dwelling of 4-building homestead: 2-story 5x2-bay clapboard, hipped asphalt roof, two interior brick chimneys N/S roof planes triple-arch caps, cornerboards, molded cornice, flared water table, granite foundation, west facade center pedimented entrance tapered pilasters/full entablature 5-light transom, 9/6 sash with cornices below, blinds/shutters, 2-story hip ell rear (east) slightly lower with massive center chimney. Photo 1 viewed (west facade, snow). Other complex buildings not in footprint, not modelled.
MATCH: Chosen 6545b4ab dist22.0m 222.2m2 score18.0, only candidate <=125m; large L footprint main+ell on Portsmouth Ave. Assumptive identity_held (<=25m, size/plan convergence, no name/address proof).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.4deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001148"; NAME="Lane, Deacon Samuel and Jabez, Homestead"; GERS="6545b4ab-e70e-43ea-95c9-b3c58ba33127"
ANG=90.4; EAVE=6.6; TOTAL=9.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.26, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-70.916444333,43.022472817)
FOOTPRINTS=[{'gersId': '6545b4ab-e70e-43ea-95c9-b3c58ba33127', 'version': 1, 'outline': [[-70.9165199, 43.0224136], [-70.9163678, 43.0224142], [-70.916368, 43.0224392], [-70.9163692, 43.0225785], [-70.9165212, 43.0225778], [-70.9165199, 43.0224136]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000086281543a8ba51c0297ee772de824540e10621c5a5ba51c0a6fbef77de82454076c6f7c5a5ba51c0ff12a749df824540f34300cba5ba51c0df8b2fdae3824540ce058948a8ba51c0cd4e50d4e382454086281543a8ba51c0297ee772de824540",-70.916444333,43.022472817)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # stage-5: main block shallower; narrower 2-story hip ell behind east
    # (rear, v<0) elevation inside the rectangular footprint, not a
    # full-depth south strip. Identity remains assumptive (see README).
    s.walls(-3.8,11.6,-2.0,6.2,0,EAVE)  # principal block, west facade v=6.2
    s.roof_hip(-3.8,11.6,-2.0,6.2,EAVE,TOTAL,3.0,over=0.35)
    s.walls(1.5,7.5,-6.2,-2.0,0,5.6)  # rear ell, narrower than main, slightly lower
    s.roof_hip(1.5,7.5,-6.2,-2.0,5.6,7.5,1.4,over=0.25)
#STAGE2
    F=((-3.8,6.2),(11.6,6.2))
    s.win(F,0.5,1.25,0.15,2.75,'door')
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,0.95,1.3,3.1,'rect'); s.win(F,t,0.95,4.2,5.9,'rect')
    s.win(F,0.5,0.95,4.2,5.9,'rect')
    for seg in [((-3.8,-2.0),(-3.8,6.2)),((11.6,6.2),(11.6,-2.0))]:
        for t in (0.3,0.7):
            s.win(seg,t,0.9,1.3,3.1,'rect'); s.win(seg,t,0.9,4.2,5.9,'rect')
    for t in (0.12,0.88):  # rear main windows flanking the ell
        s.win(((11.6,-2.0),(-3.8,-2.0)),t,0.9,1.3,3.1,'rect')
        s.win(((11.6,-2.0),(-3.8,-2.0)),t,0.9,4.2,5.9,'rect')
    for t in (0.25,0.75):  # ell rear + side windows
        s.win(((7.5,-6.2),(1.5,-6.2)),t,0.85,1.2,2.9,'rect')
        s.win(((7.5,-6.2),(1.5,-6.2)),t,0.85,3.7,5.3,'rect')
    s.win(((1.5,-6.2),(1.5,-2.0)),0.5,0.85,1.2,2.9,'rect')
    s.win(((7.5,-2.0),(7.5,-6.2)),0.5,0.85,3.7,5.3,'rect')
#STAGE3
    s.chimney(0.5,2.1,TOTAL-1.4,TOTAL+1.0,0.95,mat='roof')  # brick stacks (roof mat, not green-black accent)
    s.chimney(7.3,2.1,TOTAL-1.4,TOTAL+1.0,0.95,mat='roof')
    s.chimney(4.5,-4.1,6.4,8.5,1.2,mat='roof')  # massive ell chimney
    s.band(-3.8,11.6,-2.0,6.2,0,0.55,mat='trim',off=0.07)
    s.band(-3.8,11.6,-2.0,6.2,6.25,EAVE,mat='trim',off=0.1)
    s.pyramid(3.9,6.35,1.15,0.45,3.15,3.85,mat='trim')  # entrance pediment
    for t in (0.1,0.3,0.5,0.7,0.9):  # blinds both stories, all 5 bays
        u=-3.8+t*15.4
        for z0,z1 in ((1.3,3.1),(4.2,5.9)):
            if t==0.5 and z0<2: continue  # centre door
            s.box(u-0.85,u-0.5,6.2,6.32,z0,z1,mat='accent'); s.box(u+0.5,u+0.85,6.2,6.32,z0,z1,mat='accent')
    s.steps(F,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
