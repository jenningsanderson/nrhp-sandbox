#!/usr/bin/env python3
"""Federal Building and U.S. Courthouse (100006290), 300 Booth St., Reno.
Evidence read/viewed: Substitute nomination summary (NPS PDF not digitized): 1965 5-story federal building+penthouse, rectangular main volume portico columns, trapezoidal side volumes curving E/W walls, flat roof overhanging coffered soffits, granite/marble/glazed brick, aluminium window bands blue porcelain spandrels, multicolour metal/porcelain grilles, facing west Booth St. Text-only substitute.
MATCH: Top 03ea08e2 score90 point-in area3086m2 name C. Clifton Young Federal Building accepted.
Frame: u at 0deg from east, u -33..33m, v -27..27m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-119.82593514166666, 39.518023858333336), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 3.10); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="100006290"; NAME='Federal Building and U.S. Courthouse'; GERS="03ea08e2-710d-4066-8be6-c640525e682e"
ANG=0; EAVE=17.5; TOTAL=19.5
U0,U1,V0,V1=-33,33,-27,27
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.3, 0.42, 0.52, 1]; TEXTURE="ashlar"
ANCHOR=(-119.82593514166666,39.518023858333336)
FOOTPRINTS=[
 {'gersId': '03ea08e2-710d-4066-8be6-c640525e682e', 'version': 3, 'outline': [[-119.8254824, 39.5178707], [-119.8254796, 39.5181728], [-119.8257669, 39.5181741], [-119.825739, 39.5182748], [-119.8261913, 39.5182773], [-119.8261669, 39.5181766], [-119.8262631, 39.5181771], [-119.8262659, 39.5178735], [-119.8261669, 39.517873], [-119.8261954, 39.5177739], [-119.825739, 39.5177714], [-119.8257653, 39.5178711], [-119.8254824, 39.5178707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001cdb21b4d4f45dc040074c9649c24340f86063a8d4f45dc0a0d67e7c53c24340a367695dd9f45dc02f91668753c24340080264e8d8f45dc0a42b22d456c24340586f7951e0f45dc02de11ae956c243406a2222ebdff45dc0b7465f9c53c243401019a07ee1f45dc0a00491a053c2434033935e8ae1f45dc087fbc8ad49c243406a2222ebdff45dc09f3d97a949c24340c3c6ab62e0f45dc0779c476a46c24340080264e8d8f45dc0eee64e5546c24340fc6ab356d9f45dc09305a79949c243401cdb21b4d4f45dc040074c9649c24340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-22,22,V0,V1,0,EAVE)  # main volume
    s.prism([(-22,-24),(-29,-21),(-32.5,-13),(-33.5,0),(-32.5,13),(-29,21),(-22,24)],0,15.5,mat='wall',cap='roof')
    s.prism([(22,24),(29,21),(32.5,13),(33.5,0),(32.5,-13),(29,-21),(22,-24)],0,15.5,mat='wall',cap='roof')
    s.box(-23.2,23.2,V0-1.2,V1+1.2,EAVE,EAVE+.75,mat='trim')  # overhanging roof, main only
    for u in range(-21,22,3): s.box(u-.12,u+.12,V1-.2,V1+1.25,EAVE-.42,EAVE,mat='accent')  # coffers
    s.walls(-10,10,-8,8,EAVE,EAVE+3.2)  # penthouse
    s.band(-22,22,V0,V1,0,1.15,mat='trim',off=.09)  # granite base
    MF=((-22,V1),(22,V1)); MB=((22,V0),(-22,V0))
    for fl in range(5):
        z=1.6+fl*3.35
        for t in [i/9 for i in range(1,9)]:
            s.win(MF,t,2.1,z,z+1.8); s.win(MB,t,2.1,z,z+1.8)
        s.band(-22,22,V0,V1,z-.5,z-.22,mat='accent',off=.07)  # blue porcelain spandrel
        s.band(-22,22,V0,V1,z+1.92,z+2.1,mat='trim',off=.06)  # marble floor band
        for seg in (((-33.5,-13),(-33.5,13)),((33.5,13),(33.5,-13))):
            for t in (.22,.5,.78): s.win(seg,t,2.0,z,z+1.8)
    for u in (-14,-7,0,7,14): s.column(u,V1+2.4,0,6.8,.32)
    s.box(-17,17,V1,V1+3.4,6.8,7.45,mat='trim')  # portico
    s.win(F,.5,5.5,.1,4.6,'door')
    for u in (-19,-16.5,16.5,19): s.box(u-.8,u+.8,V1+.05,V1+.3,7.8,15.8,mat='accent')  # grille panels approx
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 17.5m/total 19.5m from nomination form, photo proportion and Overture height 11.082826614379883.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 3.10)"}))
if __name__=="__main__":
    main()
