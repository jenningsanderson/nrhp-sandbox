#!/usr/bin/env python3
"""Cover, Franklin Pierce, House (82001293), SR 1388, Andrews.
Evidence: 1900 Franklin Pierce Cover House: 2.5-story brick Queen Anne, complex massing, multiple gables/projections, massive three-story octagonal tower on southwest corner, main block five bays wide two deep without tower, interior chimney corbeled stack west gable, later Colonial Revival porch with heavy Tuscan columns, faces south. NPS PDFs placeholders; NC HPO/NARA nomination extract read, no photos viewed.
MATCH: score 38.0, dist 2.0m, area 289.4m2, margin 13.8; NumCBldg 5 - main house only, outbuildings not modelled, one-of-several context. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.0m at -68.9deg, v depth 15.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001293"; NAME='Cover, Franklin Pierce, House'; GERS="a4f91682-24f9-44e4-9e69-21286682252e"
ANG=-68.94; EAVE=7.4; TOTAL=11.2; W=22.03; D=14.96
U0=-11.00; U1=11.03; V0=-8.41; V1=6.55; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.54, 0.3, 0.24, 1]; ROOF=[0.34, 0.35, 0.38, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-83.826976225,35.20193295)
FOOTPRINTS=[{'gersId': 'a4f91682-24f9-44e4-9e69-21286682252e', 'version': 2, 'outline': [[-83.8268658, 35.2018618], [-83.8269524, 35.2020469], [-83.8270677, 35.2020106], [-83.827019, 35.2018125], [-83.8268658, 35.2018618]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000934b885eebf454c0e6a7829bd69941405156c2c9ecf454c00ce13dacdc994140fdc45cadeef454c00139bc7bdb994140ec8a19e1edf454c046b6f3fdd4994140934b885eebf454c0e6a7829bd6994140",-83.826976225,35.20193295)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Main block (five bays wide, two deep, tower excluded from bay count):
    # walls run behind the SW tower, but the five-bay south rhythm is laid
    # out on the facade east of the tower (u=-6.0..U1), per evidence.
    MU0,VS=U0+1.5,V0+2.0  # main-block west wall / south wall planes
    PU0=7.6               # east projecting bay, proud of the south wall
    S=((U1,VS),(MU0,VS)); N=((MU0,V1),(U1,V1))
    E=((U1,VS),(U1,V1)); Wd=((MU0,V1),(MU0,VS))
    PS=((U1,V0+0.9),(PU0,V0+0.9))  # projection south face
    s.walls(MU0,U1,VS,V1,0,EAVE)
    s.roof_gable(MU0,U1,VS,V1,EAVE,TOTAL,axis='u')  # main E-W gable
    # Documented multiple gables/projections (positions inferred, form in
    # evidence): south-east projecting bay with its own cross gable, and a
    # north cross gable over the second bay. No dormer (none in evidence).
    s.walls(PU0,U1,V0+0.9,VS+1.0,0,EAVE,sides='SEW')
    s.roof_gable(PU0,U1,V0+0.9,CV+1.0,EAVE,10.6,axis='v')
    s.roof_gable(-2.6,0.8,CV+0.5,V1,EAVE,10.6,axis='v')  # meets main roof near ridge
    s.cyl(U0+2.2,V0+3.2,2.6,0,10.2,mat='wall',seg=8)  # octagonal SW tower
    # Five-bay south rhythm east of tower: bay centres u=-4.3,-0.9,2.5,5.9,9.3
    # (bay 5 is the projecting bay); door in centre bay under the porch.
    bays=[-6.0+(U1+6.0)*(i+0.5)/5 for i in range(5)]
    for i,u in enumerate(bays):
        seg,t=(PS,0.5) if i==4 else (S,(U1-u)/(U1-MU0))
        s.win(seg,t,1.1,4.4,6.8)                       # upper, all five bays
        if i==2: s.win(seg,t,1.4,0.2,3.2,'door')       # centre-bay door
        else: s.win(seg,t,1.1,1.2,3.4)                 # lower windows
    # Two-deep sides and north, on the actual wall planes.
    [s.win(seg,t,1.1,1.4,3.4) for seg in (N,E,Wd) for t in (0.3,0.7)]
    [s.win(seg,t,1.1,4.4,6.8) for seg in (N,E,Wd) for t in (0.3,0.7)]
    s.cone(U0+2.2,V0+3.2,3.0,10.2,12.4,mat='roof',seg=8)
    s.box(CU+1,PU0,V0+0.4,V0+2.0,3.5,3.8,mat='roof')  # Colonial Revival porch roof, ends at projection
    [s.column(x,V0+0.7,0.3,3.5,0.24) for x in (CU+2,CU+5,PU0-0.5)]  # heavy Tuscan columns
    s.chimney(U0+2.0,CV,TOTAL-1.4,TOTAL+0.8,0.9)  # corbeled stack, west gable
    s.band(MU0,U1,VS,V1,6.9,7.4,mat='trim',off=0.1)
    s.band(PU0,U1,V0+0.9,VS,6.9,7.4,mat='trim',off=0.1)
    s.steps(S,(U1-bays[2])/(U1-MU0),w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m, ridge 11.2m, tower cap ~12.4m inferred 2.5 stories + 3-story tower; Overture height 3.59m rejected.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
