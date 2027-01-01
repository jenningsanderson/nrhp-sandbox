#!/usr/bin/env python3
"""Ada Village Hall (98000154), 404 W. Main St., Ada.
Evidence: 1903-04 two-story Classical Revival village hall, cream Ada brick (exterior painted light in photo), approx. 30x80ft, north-south, wood-shingled gable roof with wooden pedimented gable ends, semicircular fanlight and patterned brickwork in south pediment (belfry/acroteria removed), brick belt course below second-story window tops, south facade dominated by partially recessed second-story wooden balcony in a wide segmental-arched opening on seven massive brackets with ball pendants, iron balustrade and added flagpole, tall narrow oval windows with simulated keystones flanking balcony and around corners, fire-equipment entrance below (reduced, pedestrian door), segmental-arched west entrances, closely spaced tall narrow segmental-arched side windows, second story taller. Nomination photo viewed.
MATCH: Only candidate within 150m: score 20.7, dist 19.3m, area 247.2m2, footprint 9.7x25.5m matching the documented 30x80ft (9.1x24.4m) plan and north-south alignment parallel to the tracks. Assumptive by score threshold but identity confident on size/orientation convergence; flag identity_held per brief. Anchor = footprint ring vertex-mean, never the NRHP point.
Frame: u at 10deg from east, bounds u -5.8..3.9, v -10.2..15.3 (m about anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000154"; NAME="Ada Village Hall"; GERS="4edde44d-102e-40c2-8d19-1b42beaa0855"
ANG=10; EAVE=7.4; TOTAL=10.2; U0,U1,V0,V1=-5.8,3.9,-10.2,15.3
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-96.5165699,47.2999703)
FOOTPRINTS=[
 {'gersId': '4edde44d-102e-40c2-8d19-1b42beaa0855', 'version': 4, 'outline': [[-96.5164966, 47.2998857], [-96.5165538, 47.3001119], [-96.5166799, 47.3000972], [-96.5166228, 47.299871], [-96.5164966, 47.2998857]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b15fc1470e2158c0df0495a762a64740f867ab370f2158c0f9d115116aa6474009409248112158c083cfc59569a647408c971359102158c06902452c62a64740b15fc1470e2158c0df0495a762a64740",-96.5165699,47.2999703)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-5.8,3.9,-10.2,15.3,0,7.4)
    s.roof_gable(-5.8,3.9,-10.2,15.3,7.4,10.2,axis='v',over=0.35,gable='trim')

    SF=((3.9,-10.2),(-5.8,-10.2)); NF=((-5.8,15.3),(3.9,15.3))
    WF=((-5.8,15.3),(-5.8,-10.2)); EF=((3.9,-10.2),(3.9,15.3))
    s.win(SF,0.5,1.1,4.6,7.0,'door')
    for t in (0.30,0.70): s.win(SF,t,0.95,4.8,6.9)
    for t in (0.10,0.90): s.win(SF,t,0.8,4.4,6.6,'disc')  # oval windows
    s.win(SF,0.5,3.0,0.15,3.3,'door')  # former fire-equipment entrance
    s.win(SF,0.16,0.85,1.2,3.2,'arch'); s.win(SF,0.84,0.85,1.2,3.2,'door')
    s.win(SF,0.5,1.5,8.1,9.3,'disc')  # pediment fanlight
    for seg in (WF,EF):
        for t in (0.12,0.27,0.42,0.57,0.72,0.87):
            s.win(seg,t,0.85,1.1,3.4,'arch'); s.win(seg,t,0.85,4.6,7.0,'arch')
    s.win(WF,0.5,1.2,0.15,3.0,'door')  # main west entrance
    s.win(WF,0.88,1.5,0.15,3.0,'door')  # second-story meeting-room entrance, north end
    for t in (0.3,0.7):
        s.win(NF,t,0.9,1.2,3.4,'arch'); s.win(NF,t,0.9,4.6,7.0,'arch')

    s.band(-5.8,3.9,-10.2,15.3,6.85,7.15,mat='trim',off=0.09)  # belt course
    s.box(-3.9,2.0,-11.7,-10.2,4.35,4.6,mat='trim')  # balcony deck
    s.rail(((-3.9,-11.65),(2.0,-11.65)),4.6,5.55,n=13)
    for i in range(7):  # seven massive brackets
        u=-3.55+i*0.88; s.box(u-0.16,u+0.16,-11.55,-10.25,3.35,4.35,mat='accent')
    s.column(-0.95,-11.0,4.6,8.6,0.05,mat='trim')  # balcony flagpole
    s.chimney(2.6,11.5,8.6,10.6,0.65)
    s.steps(((3.9,-10.2),(-5.8,-10.2)),0.5,w=3.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
