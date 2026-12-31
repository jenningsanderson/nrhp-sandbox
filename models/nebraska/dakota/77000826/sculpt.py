#!/usr/bin/env python3
"""O'Connor, Cornelius, House (77000826), E of Homer, Homer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. ca.1875 two-story brick Italianate house, north front, ell-shaped main body with rectangular rear brick addition, bracketed cornice, brick window hoods with keystones, brick quoins, two matching frame scroll-saw porches sheltering north front doors, bay window in back parlor. Photo 1 (north facade looking south) viewed: 3-bay main block + 2-bay recessed ell, tall narrow windows, low roof behind wide cornice.
MATCH: score 32.1, dist 7.9m, area 253.0m2, nearest by far; assumptive nearest<=25m, identity_held flag (rural, address only 'E of Homer'). Rotated rectangle 16.8x15.0m at -13.3deg; ML rectangle does not show ell notch, ell modelled as recessed east front section per photo. Anchor = footprint ring vertex-mean, never NRHP point.
Stage-5 fix (judge largest discrepancy): near-flat low hips (7.6->8.25 main, 7.3->7.85 ell) instead of tall full-rectangle hip; ell recess deepened 1.4->2.8m so ell+rear-addition plan reads in the rectangular ML footprint; cornice/brackets follow the notch, ell porch widened over door+window, white window hoods added, quoins segmented, east bay window (back parlor) added, two rear chimneys retained per Photo 4 (south/east) at low-roof height.
Frame: u at -13.3deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000826"; NAME="O'Connor, Cornelius, House"; GERS="90286e91-d828-4723-9d11-cc4b317c3c2b"
ANG=-13.3; EAVE=7.6; TOTAL=8.25
WALL=[0.45, 0.26, 0.2, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-96.4625965, 42.31121425)
FOOTPRINTS=[
 {'gersId': '90286e91-d828-4723-9d11-cc4b317c3c2b', 'version': 4, 'outline': [[-96.462717, 42.311166], [-96.462518, 42.311131], [-96.462476, 42.311263], [-96.462675, 42.311297], [-96.462717, 42.311166]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006893c3279d1d58c046d09849d4274540edf318e5991d58c0cae2fe23d3274540d5cbef34991d58c038ba4a77d7274540516b9a779c1d58c0e52b8194d82745406893c3279d1d58c046d09849d4274540",-96.4625965,42.31121425)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Ell plan inside rectangular ML footprint: main block west, ell wing east
    # recessed 2.8m from north front; south portion = rectangular rear addition.
    s.walls(-8.4,2.0,-7.5,7.5,0,EAVE)
    s.walls(2.0,8.4,-7.5,4.7,0,7.3)
    # Near-flat hips barely visible behind wide cornice (Photos 1-4), per block.
    s.roof_hip(-8.4,2.0,-7.5,7.5,EAVE,TOTAL,3.4,over=0.55)
    s.roof_hip(2.0,8.4,-7.5,4.7,7.3,7.85,2.6,over=0.45)

    F=((-8.4,7.5),(2.0,7.5)); FE=((2.0,4.7),(8.4,4.7))
    Bk=((8.4,-7.5),(-8.4,-7.5)); Lf=((-8.4,-7.5),(-8.4,7.5)); Rt=((8.4,4.7),(8.4,-7.5))
    for t in (0.18,0.5,0.82):
        s.win(F,t,0.95,4.6,6.9,'arch')
    for t in (0.18,0.82):
        s.win(F,t,0.95,1.3,3.6,'arch')
    for t in (0.3,0.72):
        s.win(FE,t,0.95,4.6,6.9,'arch')
    s.win(FE,0.72,0.95,1.3,3.6,'arch')
    s.win(F,0.5,1.15,0.25,3.1,'door'); s.win(FE,0.18,1.05,0.25,3.0,'door')
    # White brick window hoods with keystones (front, Photos 1-3)
    for u in (-6.53,-3.2,0.13):
        s.box(u-0.65,u+0.65,7.5,7.74,6.95,7.18,mat='trim')
    for u in (-6.53,0.13):
        s.box(u-0.65,u+0.65,7.5,7.74,3.65,3.88,mat='trim')
    for u in (3.92,6.61):
        s.box(u-0.65,u+0.65,4.7,4.94,6.95,7.18,mat='trim')
    s.box(5.96,7.26,4.7,4.94,3.65,3.88,mat='trim')
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,0.9,1.3,3.6,'arch'); s.win(Lf,t,0.9,4.6,6.9,'arch')
    for t in (0.18,0.82):
        s.win(Rt,t,0.9,1.3,3.6,'arch'); s.win(Rt,t,0.9,4.6,6.9,'arch')
    s.win(Rt,0.5,0.9,4.6,6.9,'arch')
    for t in (0.2,0.5,0.8):
        s.win(Bk,t,0.9,1.3,3.6,'arch'); s.win(Bk,t,0.9,4.6,6.9,'arch')
    # Bay window, back parlor, east side (Section 7; Photo 3)
    s.box(8.4,9.25,-2.6,0.2,0.4,3.9,mat='wall')
    s.roof_hip(8.4,9.25,-2.6,0.2,3.9,4.35,0.7,over=0.18)
    s.win(((9.25,-2.6),(9.25,0.2)),0.5,1.3,1.1,3.4,'arch')
    s.win(((8.4,-2.6),(9.25,-2.6)),0.5,0.55,1.1,3.4,'arch')
    s.win(((9.25,0.2),(8.4,0.2)),0.5,0.55,1.1,3.4,'arch')
    # Two scroll-saw north porches (simplified posts/rail); ell porch shelters
    # door (u=3.15) and window (u=6.61) together (Photo 1).
    for cu,cv,hw in ((-3.2,7.5,1.7),(4.9,4.7,2.3)):
        s.box(cu-hw,cu+hw,cv,cv+1.7,0.55,0.75,mat='trim')
        s.box(cu-hw-0.15,cu+hw+0.15,cv-0.1,cv+1.9,3.55,3.85,mat='roof')
        for du in (-hw+0.15,0,hw-0.15):
            s.column(cu+du,cv+1.55,0.75,3.55,0.09,mat='trim')
        s.rail(((cu-hw+0.05,cv+1.62),(cu+hw-0.05,cv+1.62)),0.75,1.55,n=11)
    # Bracketed cornice follows each block / the notch, never across the recess.
    s.band(-8.4,2.0,-7.5,7.5,7.25,7.6,mat='trim',off=0.14)
    s.band(2.0,8.4,-7.5,4.7,6.95,7.3,mat='trim',off=0.14)
    s.brackets(((-8.4,7.5),(2.0,7.5)),7.25,n=10)
    s.brackets(((2.0,4.7),(8.4,4.7)),6.95,n=6)
    s.brackets(((2.0,7.5),(2.0,4.7)),7.25,n=3)
    # Segmented brick quoins, not full-height pillars.
    for u,v,top in ((-8.4,7.5,7.6),(2.0,7.5,7.6),(8.4,4.7,7.3),(-8.4,-7.5,7.6),(8.4,-7.5,7.3)):
        h=0.0; i=0
        while h<top-0.4:
            r=0.20 if i%2==0 else 0.15
            s.box(u-r,u+r,v-r,v+r,h,min(h+0.48,top),mat='trim')
            h+=0.95; i+=1
    # Rear-addition seam relief on east/west walls (south portion).
    s.box(8.4,8.52,-4.1,-3.9,0,7.3,mat='wall')
    s.box(-8.52,-8.4,-4.1,-3.9,0,7.6,mat='wall')
    # Two rear chimneys visible in Photo 4 (south/east), low-roof height.
    s.chimney(-4,-4.2,7.8,8.95,0.8); s.chimney(4.6,-4.6,7.8,8.95,0.8)
    s.steps(F,0.5,w=1.8,top=0.55,n=3)
    s.steps(FE,0.18,w=1.6,top=0.55,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"eave 7.6/total 8.25m: two tall stories, near-flat hip barely visible behind cornice (Photos 1-4); Overture height 5.53m rejected as underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
