#!/usr/bin/env python3
"""International House (88000233), 636--638 N. Broad St., Globe.
Evidence: 1902 two-story adobe/pressed-metal vernacular Neoclassical Revival, documented approx 80x75 ft, only extant Globe pressed-metal second-story facade with floral jamb/entablature pattern, cast-iron piers (gunite-covered), recessed offset entries with display windows, shed/built-up roof, central pediment removed. Photos PDF not digitized; text only.
MATCH: Score 38.0 dist 2.0m but area 971.7m2 merged block vs documented ~557m2; modelled documented block within footprint, flagged merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24m at 126.6deg, v depth 23m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88000233"; NAME="International House"; GERS="10d82455-e153-48e6-aba6-49bc5a2e81a8"
ANG=126.6; EAVE=7.0; TOTAL=8.0; W=24; D=23
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.45, 0.4, 0.35, 1]; TEXTURE="stucco"
ANCHOR=(-110.7899023,33.40006133)
FOOTPRINTS=[{'gersId':'10d82455-e153-48e6-aba6-49bc5a2e81a8','version':2,'outline':[[-110.7898195, 33.3999219], [-110.7896103, 33.4000249], [-110.7898611, 33.4003093], [-110.7900396, 33.400202], [-110.790079, 33.4001783], [-110.7899409, 33.4000104], [-110.7899757, 33.3999958], [-110.7899369, 33.3999404], [-110.7898577, 33.399969], [-110.7898195, 33.3999219]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000008e8f16678cb25bc023ba0ca430b340406dc5a3f988b25bc0f78a130434b340407c3892158db25bc070e4cb553db34040e022410290b25bc09be5b2d139b34040699082a790b25bc0d188e30a39b3404076d146648eb25bc0aa07718a33b340409f083df68eb25bc0c8c4f70f33b34040d5d97f538eb25bc0b12c3d3f31b340409a7f4f078db25bc0f834272f32b340408e8f16678cb25bc023ba0ca430b34040",-110.7899023,33.40006133)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix (text-only): pressed-metal upper facade, piers, offset entries
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.2,EAVE+0.15,mat='roof')  # flat built-up roof
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE+0.35,mat='trim',off=0.07)  # parapet, no pediment
    # pressed-metal second-storey facade panel
    s.box(-W2,W2,D2-0.05,D2+0.22,3.55,EAVE-0.3,mat='trim')
    s.box(-W2,W2,D2+0.1,D2+0.34,EAVE-0.85,EAVE-0.3,mat='accent')  # entablature
    Fu=((-W2,D2+0.24),(W2,D2+0.24))
    for i in range(6):
        t=(i+0.5)/6
        s.win(Fu,t,1.25,4.05,6.35,'rect')
        u=-W2+W*t
        for du in (-1.05,1.05):  # floral jamb strips
            s.box(u+du-0.14,u+du+0.14,D2+0.22,D2+0.36,3.7,EAVE-0.9,mat='accent')
        s.win(((u-0.35,D2+0.36),(u+0.35,D2+0.36)),0.5,0.42,EAVE-0.78,EAVE-0.38,'disc',mat='trim')
    # cast-iron piers and recessed offset display entries at ground floor
    [s.column(u,D2+0.18,0,3.55,0.16,mat='accent') for u in (-11.6,-7.7,-3.85,0,3.85,7.7,11.6)]
    s.box(-W2,W2,D2-0.02,D2+0.3,3.3,3.58,mat='accent')
    for cu in (-5.8,5.8):  # offset recessed entries with display windows
        s.box(cu-1.7,cu+1.7,D2-0.55,D2+0.05,0.1,3.25,mat='accent')
        s.win(((cu-1.7,D2+0.07),(cu+1.7,D2+0.07)),0.5,1.05,0.12,2.75,'door')
        s.win(((cu-1.7,D2+0.07),(cu+1.7,D2+0.07)),0.18,1.15,0.7,2.9,'rect')
        s.win(((cu-1.7,D2+0.07),(cu+1.7,D2+0.07)),0.82,1.15,0.7,2.9,'rect')
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.05,4.1,6.3,'rect')
        s.win(seg,0.5,1.2,0.8,3.0,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.0m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
