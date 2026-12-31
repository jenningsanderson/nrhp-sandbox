#!/usr/bin/env python3
"""Swallow Boathouse (80000272), S of Moultonborough, Moultonborough.
Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF (cache-carroll-1). 80x37ft wooden boathouse on 8 stone piers in lake, 3 structural bays, recessed freight platforms/glazed sliding doors, battered shingled piers, steep expansive gambrel roof, 3 louvered cupolas (central octagonal ogee dome/turret/mast/swallow vane, flanking square hipped), clerestory shed dormer row, 3 dormers each side, NE coal-bin roof sweep, half-timbered stucco gable ends, lake doors 12ft + 7ft mast aperture to ~70ft. Photos both gable ends/sides, dormers, cupolas.
MATCH: REJECTED top e26ef1b7 135.4m2 fragment (half nominal 275m2). Reassigned ac374b0f v2 score15.8 dist24.2m area241.2, closest to 80x37ft=275m2 and <=25m; ML footprint irregular/fragmented over water, so assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.40600782199994, 43.69573627600005].
Frame: u at 0deg, U -9.9..10.799999999999999, V -6.93..9.76 rooted in Overture footprint extents.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000272"; NAME='Swallow Boathouse'; GERS="ac374b0f-573a-4dc3-bdbd-19edc937b662"
ANG=0; EAVE=4.5; TOTAL=13.7
U0=-9.9; U1=10.799999999999999; V0=-6.93; V1=9.76
WALL=[0.42, 0.34, 0.26, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.88, 0.82, 0.68, 1]; TEXTURE="clapboard"
ANCHOR=(-71.40599354166666, 43.69601863333333)
FOOTPRINTS=[
 {'gersId': 'ac374b0f-573a-4dc3-bdbd-19edc937b662', 'version': 2, 'outline': [[-71.4059627, 43.6961083], [-71.4060527, 43.6961019], [-71.4060453, 43.6960481], [-71.4061184, 43.6960429], [-71.4061073, 43.6959615], [-71.4060216, 43.6959676], [-71.4060198, 43.6959546], [-71.4059546, 43.6959592], [-71.4059562, 43.6959707], [-71.4058575, 43.6959777], [-71.4058699, 43.6960686], [-71.4059565, 43.6960625], [-71.4059627, 43.6961083]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d00000056f9f94afbd951c0b17ca7131ad94540f6bc76c4fcd951c07c97f7dd19d94540730c6da5fcd951c0b2f8a81a18d94540729307d8fdd951c0770e0aef17d94540ae0a79a9fdd951c037e3344415d945400e5e0542fcd951c0ae89607715d94540d2a1783afcd951c01940530a15d945404aaa0029fbd951c0d7ace93015d94540f1a6b62ffbd951c0b3bc619115d945408655bc91f9d951c0661f1acc15d9454092bbbec5f9d951c0e162a0c618d9454050c6f830fbd951c06abc749318d9454056f9f94afbd951c0b17ca7131ad94540",-71.40599354166666,43.69601863333333)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    # stage6: body at DOCUMENTED nomination size 80x37ft = 24.38x11.28m,
    # centred on footprint centre (0.45,1.415); length exceeds the fragmented
    # ML footprint ends by ~1.9m each end - identity remains assumptive/held,
    # footprint fragment is undersize, nomination dimensions govern form
    A0,A1,B0,B1=0.45-12.19,0.45+12.19,1.415-5.64,1.415+5.64
    s.walls(A0,A1,B0,B1,0,EAVE)
    # TRUE gambrel: steep lower slope + shallow upper slope each side, one profile
    CV=(B0+B1)/2
    PROF=[(B0-0.55,EAVE),(CV-3.9,9.8),(CV,TOTAL),(CV+3.9,9.8),(B1+0.55,EAVE)]  # stage6 gambrel break for 37ft width
    for (v0,h0),(v1,h1) in zip(PROF,PROF[1:]):
        s.B.g.quad('roof',P(s.T(A0-0.5,v0),h0),P(s.T(A1+0.5,v0),h0),
                   P(s.T(A1+0.5,v1),h1),P(s.T(A0-0.5,v1),h1))
    for u in (A0,A1):  # gambrel gable ends (wall profile fan)
        pts=[(B0,EAVE)]+PROF[1:-1]+[(B1,EAVE)]
        for (v0,h0),(v1,h1) in zip(pts,pts[1:]):
            s.B.g.triangle('wall',P(s.T(u,CV),EAVE),P(s.T(u,v0),h0),P(s.T(u,v1),h1))
        # half-timbered stucco gable: regular verticals + two horizontal rails
        for v in (CV-3.6,CV-1.8,CV,CV+1.8,CV+3.6):
            top=TOTAL-abs(v-CV)*0.72
            s.box(u-0.07,u+0.07,v-0.1,v+0.1,EAVE,top-0.25,mat='accent')
        for h,w in ((6.6,5.0),(9.55,3.6)):
            s.box(u-0.07,u+0.07,CV-w,CV+w,h,h+0.22,mat='accent')
    # clerestory shed-dormer rows: continuous glazed bands on both steep slopes
    for v in (B0+1.05,B1-1.05):
        s.box(-9.8,10.7,v-0.22,v+0.22,6.55,7.95,mat='accent')  # clerestory glazing, stage6 length
        for i in range(17):  # regular mullions
            u=-9.8+i*20.5/16; s.box(u-0.06,u+0.06,v-0.27,v+0.27,6.55,7.95,mat='trim')
        s.roof_shed_v(-10.0,10.9,v-0.45,v+0.45,8.25,8.0,over=0.05)
    F=((A0,B1),(A1,B1)); Bk=((A1,B0),(A0,B0)); Lf=((A0,B0),(A0,B1)); Rt=((A1,B1),(A1,B0))
    for t in (0.2,0.5,0.8):
        s.win(F,t,3.2,0.2,3.6,'arch'); s.win(Bk,t,3.2,0.2,3.6,'arch')  # glazed sliding doors
    for u in (-7.7,0.45,8.6):  # 3 dormers/side at structural bays, aligned with cupolas (stage6)
        s.dormer(u,B1-0.7,'N',5.6,w=1.7,h=2.0,depth=1.6)
        s.dormer(u,B0+0.7,'S',5.6,w=1.7,h=2.0,depth=1.6)
    for t in (0.25,0.75): s.win(Rt,t,0.75,5.2,7.4,'gothic')
    for t in (0.3,0.5,0.7): s.win(Lf,t,0.75,5.2,7.4,'gothic')
    s.win(Rt,0.5,3.4,0.1,4.2,'door')  # lake sliding doors
    s.win(Rt,0.5,1.9,4.2,9.5)  # mast aperture
    # flanking square hipped louvered cupolas
    for u in (-7.7,8.6):
        s.box(u-0.85,u+0.85,CV-0.85,CV+0.85,TOTAL-0.4,TOTAL+0.9,mat='wall')
        for h in (TOTAL-0.05,TOTAL+0.35): s.box(u-0.9,u+0.9,CV-0.9,CV+0.9,h,h+0.18,mat='accent')
        s.pyramid(u,CV,1.05,1.05,TOTAL+0.9,TOTAL+2.0)
    # central OCTAGONAL ogee cupola: louvered octagon drum, ogee dome, mast + vane
    s.cyl(0.45,CV,1.18,TOTAL-0.5,TOTAL+0.75,mat='wall',seg=8)
    s.cyl(0.45,CV,1.02,TOTAL+0.75,TOTAL+1.45,mat='accent',seg=8)  # louvers
    s.cone(0.45,CV,1.28,TOTAL+1.45,TOTAL+2.25,seg=8)  # ogee flare
    s.cone(0.45,CV,0.86,TOTAL+2.25,TOTAL+3.05,seg=8)  # ogee waist
    s.cone(0.45,CV,0.40,TOTAL+3.05,TOTAL+3.85,seg=8)  # ogee tip
    s.cyl(0.45,CV,0.06,TOTAL+3.8,TOTAL+5.1,mat='accent',seg=6)  # mast
    s.box(0.45,1.3,CV-0.04,CV+0.04,TOTAL+4.75,TOTAL+5.05,mat='accent')  # swallow vane
    s.band(A0,A1,B0,B1,3.9,4.5,mat='accent',off=0.07)
    s.walls(A1-3.2,A1-0.8,B0-1.0,B0+1.0,0,2.6)  # NE coal-bin enclosure
    s.roof_shed_u(A1-3.2,A1-0.8,B0-1.0,B0+1.0,2.6,3.6,over=0.2)  # coal-bin roof sweep
    for u in (-10.5,-3.5,4.4,11.3):  # 8 battered stone piers (4/side, stage6 spacing)
        for v in (B0+0.55,B1-0.55):
            s.box(u-0.62,u+0.62,v-0.62,v+0.62,0,1.6,mat='accent')
            s.box(u-0.45,u+0.45,v-0.45,v+0.45,1.6,4.5,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m/total 13.7m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
