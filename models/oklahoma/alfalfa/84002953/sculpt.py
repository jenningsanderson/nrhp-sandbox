#!/usr/bin/env python3
"""Cherokee IOOF Lodge No. 219 (84002953), Grand Ave. and 2nd St., Cherokee.
Evidence: Two-story flat-roof red-brick plains commercial L-shaped lodge, north facade 60ft east facade 25ft, east stepped roofline rusticated frieze pilasters three second-story sash windows shingle awning over two doors/fixed windows, north pilasters white-brick friezes/art-deco enrichments six second-story sash windows, Cherokee Lodge No.219 IOOF marker, garage doors north ground floor in photo. Photos 1-2 viewed.
MATCH: identity_held merged duplicate GERS with Cherokee Armory: 3546m2 whole-block footprint 21.9m away; L modelled at NE sub-block at nomination 18.3m north/7.6m east legs; placement inferred, do not treat anchor as verified. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="84002953"; NAME="Cherokee IOOF Lodge No. 219"; GERS="55c5ec62-03f1-4a30-841b-8dc2ab94553b"
ANG=0; EAVE=7.2; TOTAL=7.9
WALL=[0.56, 0.31, 0.25, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-98.35663781,36.75622238)
FOOTPRINTS=[
 {'gersId': '55c5ec62-03f1-4a30-841b-8dc2ab94553b', 'version': 4, 'outline': [[-98.3564563, 36.7565106], [-98.3564581, 36.7566524], [-98.3569677, 36.7566484], [-98.3569668, 36.7565753], [-98.3569436, 36.7565755], [-98.3569367, 36.7560233], [-98.3568911, 36.7560236], [-98.3568903, 36.755957], [-98.3568179, 36.7559576], [-98.3568161, 36.7558201], [-98.3565506, 36.7558222], [-98.3565511, 36.7558609], [-98.3564358, 36.7558618], [-98.3564379, 36.7560294], [-98.3565452, 36.7560286], [-98.356546, 36.7560952], [-98.3564843, 36.7560957], [-98.3564851, 36.7561558], [-98.3564502, 36.7561561], [-98.3564529, 36.7563731], [-98.3565468, 36.7563724], [-98.3565471, 36.7564025], [-98.3566544, 36.7564016], [-98.3566549, 36.756436], [-98.3565476, 36.7564368], [-98.3565485, 36.7565099], [-98.3564563, 36.7565106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b00000001bd152ed09658c0e609df56d56042403c79a235d09658c04f3860fcd96042409d4e0d8fd89658c00e49d2dad96042407ff0468bd89658c00f3b9d75d76042400e21f829d89658c038ba4a77d7604240804f070dd89658c0cb411a5fc5604240f1aec44dd79658c089809e61c56042409eb0694ad79658c05517f032c360424027c8be1ad69658c0d294f837c3604240ec0b3213d69658c0699489b6be604240a1979bb9d19658c09e4b27c8be6042409576b4bbd19658c09ee9ca0cc0604240e9071ad8cf9658c0d9a55714c060424084e3e8e0cf9658c042e84592c5604240ee62f5a2d19658c09beb8f8bc5604240416150a6d19658c0cf543ebac7604240668286a3d09658c0b81270bec7604240b980e1a6d09658c022d797b6c9604240c5e97f14d09658c0e0151cb9c96042401e04d31fd09658c07d0970d5d0604240955faba9d19658c06bcc90cfd0604240f47eedaad19658c06b0e10ccd16042405efef96cd39658c02f5283c4d160424052dd126fd39658c02fc214e5d2604240e85d06add19658c0d6becaebd260424006bcccb0d19658c0d4ccff50d560424001bd152ed09658c0e609df56d5604240",-98.35663781,36.75622238)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: L legs along north (18.3m) and east (7.6m), two-story flat roof
    s.walls(-2,16,-6,1,0,EAVE); s.box(-2.3,16.3,-6.3,1.3,EAVE,TOTAL,mat='wall')
    s.walls(9,16,-20,1,0,EAVE); s.box(8.7,16.3,-20.3,1.3,EAVE,TOTAL,mat='wall')
    # stage2 openings: north six upper + garage/doors, east three upper + awning doors
    N=((-2,1),(16,1)); E=((16,1),(16,-20))
    for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(N,t,1.2,4.4,6.6)
    for t in (0.2,0.45,0.72): s.win(N,t,2.5,0.15,2.9,'door')
    s.win(N,0.08,1.1,0.2,2.7,'door'); s.win(N,0.08,1.1,4.4,6.4)
    for t in (0.18,0.32,0.46): s.win(E,t,1.15,4.4,6.6)
    for t in (0.2,0.38): s.win(E,t,1.25,0.2,2.9,'door')
    # stage3 pilasters, white frieze panels, awning, marker
    for u in (-1,5,11,15.5): s.box(u-0.35,u+0.35,0.9,1.35,0,TOTAL+0.4,mat='wall')
    for u in (1,7,13): s.box(u-2.2,u+2.2,1.02,1.22,6.75,7.55,mat='trim')
    s.roof_shed_u(16,18.2,-12,-3,3.5,3.15,over=0.15)
    s.box(2,6,1.0,1.25,3.5,4.1,mat='trim')


    # stage5 fix (judge: north six-window facade/pilasters/friezes/garage doors barely read; merged placement unchanged)
    N5=((-2,1.14),(16,1.14)); E5=((16.14,1),(16.14,-20))
    for t in (0.12,0.28,0.44,0.6,0.76,0.9): s.win(N5,t,1.45,4.3,6.8)
    for t in (0.2,0.45,0.72):
        s.win(N5,t,3.0,0.1,3.05,'door')
        s.box(-2+18*t-1.55,-2+18*t+1.55,1.05,1.28,3.05,3.35,mat='trim')
    for u in (-1.6,2.5,6.5,10.5,14.5,15.7):
        s.box(u-0.42,u+0.42,0.85,1.45,0,TOTAL+0.55,mat='wall')
        s.box(u-0.55,u+0.55,0.8,1.5,TOTAL+0.4,TOTAL+0.75,mat='trim')
    for u in (1,7,13): s.box(u-2.5,u+2.5,1.0,1.38,6.7,7.75,mat='trim')
    for i,v in enumerate((-4,-8,-12,-16)):
        s.box(15.75,16.45,v-1.9,v+1.9,TOTAL,TOTAL+0.35+0.28*i,mat='wall')
    for t in (0.18,0.32,0.46): s.win(E5,t,1.4,4.3,6.8)
    s.roof_shed_u(16,18.6,-13,-2,3.65,3.1,over=0.15)
    for v in (-12.4,-7.5,-2.6): s.column(18.35,v,0,3.2,0.1,mat='trim')
    s.box(1.6,6.4,1.0,1.42,3.45,4.3,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 7.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
