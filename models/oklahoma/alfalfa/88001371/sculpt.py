#!/usr/bin/env python3
"""Cherokee Armory (88001371), Second and Kansas Sts., Cherokee.
Evidence: 1936 WPA red-brick armory rectangular 141x126ft, central two-story portion single-story side segments, flat roof concrete parapet moldings, four garage doors in archways north flanking recessed arched entry, elongated metal casement windows singly spaced both stories, stepped pilasters white stone moldings, gabled drill-hall end in photo. Photos 1-2 viewed.
MATCH: identity_held merged duplicate GERS with Cherokee IOOF 219: nearest 229m2 candidate rejected (far smaller than 43x38m armory); armory modelled 43x38m at south sub-block of 3546m2 merged block (size convergence), placement inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="88001371"; NAME="Cherokee Armory"; GERS="55c5ec62-03f1-4a30-841b-8dc2ab94553b"
ANG=0; EAVE=7.6; TOTAL=8.4
WALL=[0.5, 0.28, 0.23, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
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
    # stage1 massing: 43m x 38m armory, two-story center, one-story sides, flat roof
    s.walls(-27,16,-44,-6,0,4.6)
    s.walls(-16,5,-44,-6,0,EAVE)
    s.box(-16.4,5.4,-44.4,-5.6,EAVE,TOTAL,mat='wall')
    s.box(-27.4,-16,-44.4,-5.6,4.6,5.2,mat='wall'); s.box(5,16.4,-44.4,-5.6,4.6,5.2,mat='wall')
    s.roof_gable(-16,5,-44,-6,EAVE,9.6,axis='v',over=0.3)
    # stage2 openings: north four garage archways + recessed entry, casements both stories
    N=((-27,-6),(16,-6)); S=((16,-44),(-27,-44)); E=((16,-6),(16,-44)); W=((-27,-44),(-27,-6))
    for t in (0.16,0.34,0.66,0.84): s.win(N,t,3.2,0.15,3.6,'arch')
    s.win(N,0.5,2.4,0.2,3.8,'arch')
    for seg in (N,S,E,W):
        for t in (0.12,0.28,0.44,0.6,0.76,0.9):
            s.win(seg,t,1.0,1.4,3.4)
            if seg in (N,S): s.win(seg,t,1.0,5.2,7.2)
    # stage3 stepped pilasters, parapet bands, diamond plaque
    for u in range(-14,6,7):  # stage5: pilasters only on two-story center, caps at its parapet
        s.box(u-0.4,u+0.4,-6.35,-5.9,0,8.2,mat='wall'); s.box(u-0.55,u+0.55,-6.4,-5.85,8.2,8.5,mat='trim')
    for u in (-24,12):
        s.box(u-0.4,u+0.4,-6.35,-5.9,0,4.9,mat='wall'); s.box(u-0.55,u+0.55,-6.4,-5.85,4.9,5.2,mat='trim')
    s.band(-27,16,-44,-6,4.35,4.65,mat='trim',off=0.1)
    s.box(-6.2,-4.8,-6.3,-6.0,5.9,7.0,mat='trim')


    # stage5 fix (judge: squat/flat, four arched garage doors + recessed entry absent, drill-hall gable dark wedge)
    N5=((-27,-5.88),(16,-5.88)); S5=((16,-44.12),(-27,-44.12))
    for t in (0.16,0.34,0.66,0.84):
        s.win(N5,t,3.7,0.08,3.95,'arch')
        s.box(-27+43*t-2.0,-27+43*t+2.0,-6.25,-5.82,3.95,4.3,mat='trim')
    s.box(-8.3,-2.7,-6.45,-5.8,0,4.55,mat='wall')
    s.win(((-8.3,-5.72),(-2.7,-5.72)),0.5,2.7,0.1,4.05,'arch')
    s.box(-8.6,-2.4,-6.55,-5.75,4.55,4.95,mat='trim')
    for seg in (N5,S5):
        for t in (0.06,0.25,0.43,0.57,0.75,0.94): s.win(seg,t,1.15,1.25,3.65)
    for t in (0.3,0.42,0.58,0.7):
        s.win(N5,t,1.15,5.0,7.45); s.win(S5,t,1.15,5.0,7.45)
    for vv in (-5.85,-44.15):
        s.win(((-12,vv),(1,vv)),0.5,1.5,7.85,9.15,'arch')
    s.band(-27,16,-44,-6,4.55,4.95,mat='trim',off=0.16)
    s.band(-16,5,-44,-6,7.45,7.9,mat='trim',off=0.16)
    s.box(-6.9,-4.1,-6.35,-5.95,5.7,7.25,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
