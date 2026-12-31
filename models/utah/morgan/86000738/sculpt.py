#!/usr/bin/env python3
"""Morgan High School Mechanical Arts Building (20 N. One Hundred E, Morgan).
Evidence: Morgan High School Mechanical Arts Building (1936), one-story Art Deco brick, gable roof with surrounding parapet, rectangular plan, projecting entrance vestibule on narrow east end, two doors north side, doorway + garage entrance west end, walls in vertical panels by low-relief pilasters with stylized geometric concrete capitals projecting through coping (crenelated). Photo 1 viewed.
MATCH: Top candidate c3dab170 score 90, point-in-footprint, 531 m2 rotated rectangle 31.6x16.9 m; 8214 m2 campus complex 15.8 m away rejected as merged school complex. Accepted.
Frame u at 23.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000738"; NAME='Morgan High School Mechanical Arts Building'; GERS="c3dab170-82a8-4df8-86e4-6e3967dd9856"
ANG=23.5; EAVE=5.9; TOTAL=6.5
WALL=[0.52, 0.29, 0.23, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-111.676087575, 41.036845425)
FOOTPRINTS=[
 {'gersId': 'c3dab170-82a8-4df8-86e4-6e3967dd9856', 'version': 2, 'outline': [[-111.67622, 41.0367192], [-111.6758749, 41.0368323], [-111.6759551, 41.0369716], [-111.6763003, 41.0368586], [-111.67622, 41.0367192]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac39403047eb5bc05191f936b3844440fcebcb8841eb5bc0def7b9ebb68444401f042ed942eb5bc0be70427cbb84444099b10d8148eb5bc0c6c958c8b7844440ac39403047eb5bc05191f936b3844440",-111.676087575,41.036845425)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-16.0,16.0,-8.7,8.7,0,0.45,mat='trim')
    s.walls(-15.8,15.8,-8.5,8.5,0.45,5.9)  # parapet-led silhouette
    s.roof_gable(-14.6,14.6,-7.0,7.0,4.9,6.05,axis='u',over=0.05)  # gable lowered/hidden behind parapet
    s.walls(15.8,18.3,-2.7,2.7,0.45,5.1)  # projecting east entrance vestibule
    s.box(15.7,18.45,-2.85,2.85,5.1,5.35,mat='trim')  # flat vestibule cap/coping
    # openings/features

    W(((18.3,-2.7),(18.3,2.7)),[0.5],1.8,0.45,3.4,'door')
    W(((18.3,-2.7),(18.3,2.7)),[0.16,0.84],0.8,1.3,3.6)  # vestibule side lights
    # regular tall narrow windows, paired in each pilaster panel, both long elevations;
    # north doors replace the window pair in their panels (no overlap)
    for i in range(8):
        c=-13.85+i*3.95
        if i not in (3,6):
            W(((-15.8,8.5),(15.8,8.5)),[(c-0.55+15.8)/31.6,(c+0.55+15.8)/31.6],0.78,1.25,4.75)
        W(((-15.8,-8.5),(15.8,-8.5)),[(c-0.55+15.8)/31.6,(c+0.55+15.8)/31.6],0.78,1.25,4.75)
    W(((-15.8,8.5),(15.8,8.5)),[(-2.0+15.8)/31.6,(9.85+15.8)/31.6],1.15,0.45,3.15,'door')  # two north doors
    W(((-15.8,8.5),(-15.8,-8.5)),[0.3],3.2,0.45,3.6,'door'); W(((-15.8,8.5),(-15.8,-8.5)),[0.72],1.15,0.45,3.15,'door')  # west garage + doorway
    # materials/refinement

    for i in range(9):
        u=-15.8+i*3.95
        s.box(u-0.35,u+0.35,8.35,8.85,0.45,6.45,mat='wall')  # pilasters through coping
        s.box(u-0.48,u+0.48,8.3,8.9,5.9,6.5,mat='trim')  # geometric concrete capitals
        s.box(u-0.35,u+0.35,-8.85,-8.35,0.45,6.45,mat='wall')
        s.box(u-0.48,u+0.48,-8.9,-8.3,5.9,6.5,mat='trim')
    s.band(-15.8,15.8,-8.5,8.5,5.62,5.92,mat='trim',off=0.07)  # coping
    s.steps(((18.3,-2.7),(18.3,2.7)),0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.9 m / total 6.5 m (capitals; hidden gable ridge 6.05 m) from nomination description + photo proportion; Overture height 4.902390480041504 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
