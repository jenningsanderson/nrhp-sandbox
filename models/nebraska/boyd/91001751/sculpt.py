#!/usr/bin/env python3
"""SS Peter & Paul Catholic School (91001751), Jct. of 2nd and Broadway Sts., SE corner, Butte, Nebraska.
Evidence: NPS nomination Section 7 + Photos PDF read/viewed in cache-ne1-1. 1909 two-and-half-story Renaissance Revival brick school, raised basement, truncated hipped roof, eight shingled dormers, central belfry with cross, two brick chimneys, round-arched brick window hoods, concrete sills, central entry with shed overhang on brackets, double doors+sidelights. Photo 1 looking west: east front, triple windows each side both floors, central wide dormer flanked by small dormers.
MATCH: Rejected top 1db7a2fe score41.3 named 'Saints Peter and Paul Catholic Church' 535m2 (church, wrong building). Chosen 8462c010 score19.1 dist20.9m area235.0 plain rectangle 14.0x16.9m, height5.63; rejected a401709d L-shaped 296m2 (rectory/garage-like). Identity by rectangular form + front-width/eave proportion, identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-98.85255371699998, 42.91489497200007].
Frame: u east width 14.0m, v north depth 16.9m (angle 0deg).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001751"; NAME='SS Peter & Paul Catholic School'; GERS="8462c010-47ff-4451-8aa7-ff26ba675fab"
ANG=0; EAVE=8.6; TOTAL=15.35; ROOFTOP=11.8; W=14.0; D=16.9
WALL=[0.5, 0.27, 0.21, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-98.85288765,42.91501480)
FOOTPRINTS=[
 {'gersId': '8462c010-47ff-4451-8aa7-ff26ba675fab', 'version': 2, 'outline': [[-98.8529724, 42.9150911], [-98.8529737, 42.9149393], [-98.8528029, 42.9149385], [-98.8528016, 42.9150903], [-98.8529724, 42.9150911]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000998c1997b658c02aae85b4217545404876001f97b658c09ea921bb1c754540c65b9d5294b658c0f7ac6bb41c7545407f7e294d94b658c084b1cfad2175454000998c1997b658c02aae85b421754540",-98.85288765,42.91501480)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,ROOFTOP,3.4,over=0.35)
    s.box(-W2+3.3,W2-3.3,-D2+3.3,D2-3.3,ROOFTOP-0.12,ROOFTOP+0.08,mat='roof')  # truncated flat

    E=((W2,D2),(W2,-D2)); Wf=((-W2,-D2),(-W2,D2))
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2))
    for c in (0.22,0.78):
        for dt in (-0.075,0,0.075):
            s.win(E,c+dt,0.95,1.7,4.1,'arch'); s.win(E,c+dt,0.95,5.0,7.4,'arch')
            s.win(E,c+dt,0.8,0.35,1.25)
    s.win(E,0.5,1.8,1.15,3.9,'door')
    s.win(E,0.465,0.75,5.3,7.1,'arch'); s.win(E,0.535,0.75,5.3,7.1,'arch')
    for t in (0.16,0.38,0.62,0.84):
        s.win(N,t,1.15,1.7,4.1,'arch'); s.win(N,t,1.15,5.0,7.4,'arch')
        s.win(S,t,1.15,1.7,4.1,'arch'); s.win(S,t,1.15,5.0,7.4,'arch')
        s.win(Wf,t,1.15,1.7,4.1,'arch'); s.win(Wf,t,1.15,5.0,7.4,'arch')
        s.win(N,t,0.85,0.35,1.25); s.win(S,t,0.85,0.35,1.25)  # basement lights

    # eight shingled dormers documented: E3 (wide centre, Photo 1) + W3
    # (mirrored, inferred) + N1 + S1; stage-5 fix, was nine
    s.dormer(W2-0.8,0,'E',8.75,w=3.6,h=1.7,depth=1.9)
    s.dormer(-W2+0.8,0,'W',8.75,w=3.6,h=1.7,depth=1.9)
    for v in (-5.6,5.6):
        s.dormer(W2-0.8,v,'E',8.75,w=1.25,h=1.6,depth=1.6)
        s.dormer(-W2+0.8,v,'W',8.75,w=1.25,h=1.6,depth=1.6)
    s.dormer(0,D2-0.8,'N',8.75,w=1.25,h=1.6,depth=1.6)
    s.dormer(0,-D2+0.8,'S',8.75,w=1.25,h=1.6,depth=1.6)
    # steel fire escape, west side (Section 7): two platforms, rails, stair
    for _z in (4.35,7.55):
        s.box(-W2-1.05,-W2,-2.3,2.3,_z,_z+0.09,mat='roof')
        s.rail(((-W2-1.0,-2.3),(-W2-1.0,2.3)),_z+0.09,_z+1.05,n=13)
    for _i in range(7):  # stair flight descending south from upper platform
        s.box(-W2-1.05,-W2,-2.3-0.42*(_i+1),-2.3-0.42*_i,7.55-0.46*(_i+1),7.64-0.46*_i,mat='roof')
    s.box(-1.05,1.05,-1.05,1.05,11.7,13.5,mat='trim')  # belfry
    for t in (0.25,0.5,0.75):
        s.win(((1.05,1.05),(1.05,-1.05)),t,0.42,12.15,13.2)
    s.pyramid(0,0,1.35,1.35,13.5,14.45,mat='roof')
    s.box(-0.05,0.05,-0.05,0.05,14.45,15.35,mat='trim')  # cross upright
    s.box(-0.32,0.32,-0.05,0.05,14.95,15.08,mat='trim')  # cross bar
    s.chimney(-2.8,-5.8,10.2,12.3,0.75); s.chimney(-2.8,5.8,10.2,12.3,0.75)
    s.band(-W2,W2,-D2,D2,8.32,8.6,mat='trim',off=0.10)
    s.band(-W2,W2,-D2,D2,1.35,1.55,mat='trim',off=0.07)
    s.box(W2,W2+1.25,-1.7,1.7,4.05,4.28,mat='roof')  # entry shed overhang
    s.brackets(((W2+1.1,-1.7),(W2+1.1,1.7)),4.05,n=5)
    s.steps(E,0.5,w=2.8,top=1.15,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/roof top 11.8m/total 15.35m incl. belfry+cross from nomination form, story count and photo proportion; no Overture height used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
