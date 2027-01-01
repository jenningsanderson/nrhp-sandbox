#!/usr/bin/env python3
"""Scofield-Thorson Memorial Building (15000212), 117 Central Ave N, Elbow Lake.
Evidence: NPS nomination Section 7 continuation + Figures 1-4 viewed
(Photos PDF is a 1-page stub; photos are in Text PDF).
1934 one-story + full basement, 119x54ft, light tan variegated brick,
Bedford stone drip course/band/coping, decorative brick frieze, flat roof,
symmetrical central block flanked by N/S wings, west facade 5 six-paned
windows central + 2+2 wing windows, projecting entry bays at both ends of
central block with arched entries, green tile faience, LIBRARY/AUDITORIUM
panels, north ribbon window, east facade mirrors west; non-contributing
1977 addition to south.
MATCH (identity held, merged footprint): 'Elbow Lake Library' candidate
32.7m E, score 7.3, 925.4m2, 18.3x63.8m = original + 1977 south addition
merged; nearest Hans House/Farm and Home Oil west across Central Ave
rejected by name/side-of-street/size. Original modelled in north 36.3m of
footprint (centre offset CU=+9.2m north of anchor), addition not modelled.
Frame: u north (90deg), v west/front; W=36.3 (N-S) D=16.5 (E-W).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000212"; NAME="Scofield, Anna J. Memorial Auditorium and Harold E. Thorson Memorial Library"; GERS="e814b342-33aa-49ae-8042-f5d9406744b3"
ANG=90.0; EAVE=8.2; TOTAL=8.6; W=36.3; D=16.5; CU=9.2; CV=-0.5
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.42, 0.42, 0.42, 1]; ACCENT=[0.2, 0.24, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-95.97624127, 45.99382742)
FOOTPRINTS=[
 {'gersId': 'e814b342-33aa-49ae-8042-f5d9406744b3', 'version': 2, 'outline': [[-95.9761334, 45.9940214], [-95.9761746, 45.9940211], [-95.9761754, 45.9940753], [-95.9763224, 45.9940742], [-95.9763216, 45.9940201], [-95.9763499, 45.9940199], [-95.9763491, 45.9939664], [-95.9763209, 45.9939666], [-95.976319, 45.9938389], [-95.9763473, 45.9938387], [-95.9763466, 45.9937946], [-95.9763184, 45.9937948], [-95.9763159, 45.9936156], [-95.9762964, 45.9936157], [-95.9762958, 45.9935724], [-95.9763152, 45.9935723], [-95.9763142, 45.9934979], [-95.9761132, 45.9934993], [-95.9761167, 45.9937436], [-95.9761706, 45.9937433], [-95.9761714, 45.9937958], [-95.9761302, 45.9937961], [-95.9761309, 45.9938453], [-95.9761447, 45.9938452], [-95.9761465, 45.9939692], [-95.9761326, 45.9939693], [-95.9761334, 45.9940214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000216239f878fe57c01743de173cff4640e58b07a579fe57c058045a153cff4640398a62a879fe57c075a103dc3dff46408b96f2107cfe57c01066c9d23dff46403898970d7cfe57c08888f60c3cff4640fc7c4a847cfe57c05e09490b3cff4640a87eef807cfe57c053a97e4a3aff4640aff9a70a7cfe57c07d282c4c3aff4640a9ddaf027cfe57c00e7ff21c36ff46406dc262797cfe57c0e4ff441b36ff4640e42373767cfe57c080f854a934ff4640ea9e2b007cfe57c0aa7702ab34ff46402644aff57bfe57c0d065c5cb2eff4640f64ce5a37bfe57c065259ccc2eff4640380e61a17bfe57c0a71a62612dff46409da5bff27bfe57c0125b8b602dff4640b5e78dee7bfe57c085926ef02aff464069cc7fa378fe57c0a90c2dfc2aff464016e52db278fe57c0fe4d83fd32ff46404594409479fe57c03f0ffffa32ff464098929b9779fe57c07af365b334ff4640d468cdea78fe57c03832eab534ff46405d07bded78fe57c04364a25236ff46407baa9e2779fe57c0afa4cb5136ff4640b6662b2f79fe57c09b9dfb613aff4640ce63def478fe57c0305dd2623aff4640216239f878fe57c01743de173cff4640",-95.97624127,45.99382742)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9.5,9.5,-D2,D2,0,EAVE)  # central block
    s.walls(9.5,W2,-D2+0.7,D2-0.7,0,6.4)  # north wing
    s.walls(-W2,-9.5,-D2+0.7,D2-0.7,0,6.4)  # south wing
    for u in (-9.5,9.5):
        s.box(u-1.6,u+1.6,D2-0.3,D2+0.9,0,7.5,mat='wall')  # projecting entry bays, west
        s.box(u-1.6,u+1.6,-D2-0.9,-D2+0.3,0,7.5,mat='wall')  # east projecting bays
    s.box(-9.7,9.7,-D2-0.2,D2+0.2,EAVE-0.15,TOTAL,mat='roof')  # flat roof slab/coping
    s.box(9.4,W2+0.1,-D2+0.5,D2-0.5,6.25,6.55,mat='roof')
    s.box(-W2-0.1,-9.4,-D2+0.5,D2-0.5,6.25,6.55,mat='roof')
    # Stage 2: openings/features
    for u in (-6.4,-3.2,0,3.2,6.4):  # five six-paned central windows W and E
        s.win(((u-0.8,D2),(u+0.8,D2)),0.5,1.45,3.4,6.6)
        s.win(((u+0.8,-D2),(u-0.8,-D2)),0.5,1.45,3.4,6.6)
    for u in (-15.5,-12.3,12.3,15.5):  # wing windows 2+2
        s.win(((u-0.7,D2-0.7),(u+0.7,D2-0.7)),0.5,1.25,3.2,5.5)
        s.win(((u+0.7,-D2+0.7),(u-0.7,-D2+0.7)),0.5,1.25,3.2,5.5)
    for u in (-9.5,9.5):  # arched entries in projecting bays
        s.win(((u-1.1,D2+0.9),(u+1.1,D2+0.9)),0.5,1.7,1.1,4.6,'arch')
    for u in (-6.4,-3.2,0,3.2):  # basement windows west
        s.win(((u-0.6,D2),(u+0.6,D2)),0.5,1.05,0.7,2.2)
    s.win(((W2,-4.5),(W2,4.5)),0.5,7.6,3.3,5.2)  # north ribbon window
    s.win(((-W2,3.5),(-W2,-3.5)),0.5,3.4,3.2,5.4)  # south end (against 1977 addition)
    # Stage 3: materials/refinement
    s.band(-9.5,9.5,-D2,D2,3.25,3.5,mat='trim',off=0.1)  # Bedford drip course / sill band
    s.band(-9.5,9.5,-D2,D2,6.85,7.15,mat='trim',off=0.1)  # stone band above windows
    s.band(-9.5,9.5,-D2,D2,7.9,8.2,mat='trim',off=0.1)  # coping/frieze
    s.box(-7.5,7.5,D2+0.02,D2+0.12,6.95,7.55,mat='trim')  # ANNA J SCOFIELD MEMORIAL HALL panel, lettering not modelled
    for u in (-9.5,9.5):
        s.box(u-1.0,u+1.0,D2+0.9,D2+1.0,4.75,5.7,mat='accent')  # green faience over entries (dark approx)
        s.steps(((u-1.4,D2+0.9),(u+1.4,D2+0.9)),0.5,w=2.2,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Central block eave 8.2m/coping 8.6m, wings 6.4m, from Figures 1-2 proportion (basement+auditorium).",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
