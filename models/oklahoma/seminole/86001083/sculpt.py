#!/usr/bin/env python3
"""Hotel Aldridge (86001083), Third and Wenoka Sts., Wenoka.
Evidence: Four-story brick hotel, patterned brick frieze under cornice, regular upper windows (paired narrow/large), ground storefronts with awnings wrapping corner (photo).
MATCH: chosen GERS f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18 v4, score 90.0, dist 0.0m, area 2753.2m2, sources ['Microsoft ML Buildings']. awaiting judge; 2753m2 footprint merged/oversize vs hotel block, identity in footprint but footprint_problem merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=69.1m at -78.3deg, v=39.8m (PCA bbox scaled to footprint area), front=long face.
Explicit per-building specification from evidence above; no procedural generator."""
import math, sys
from pathlib import Path
REF="86001083"; NAME='Hotel Aldridge'; GERS="f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18"
ANG=-78.3; EAVE=13.6; TOTAL=14.6; W=69.1; D=39.8
WALL=[0.47, 0.28, 0.21, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.84, 0.78, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.49101779,35.15717857)
FOOTPRINTS=[{'gersId': 'f4d6c6f4-b198-4f9c-9a3a-b6a4a1b85e18', 'version': 4, 'outline': [[-96.4911223, 35.1572459], [-96.4912682, 35.1572447], [-96.4912624, 35.1567821], [-96.4907904, 35.156786], [-96.4907922, 35.1569285], [-96.4909638, 35.1569271], [-96.4909643, 35.1569643], [-96.4909482, 35.1569645], [-96.4909499, 35.1571026], [-96.4909204, 35.1571029], [-96.4909222, 35.1572454], [-96.4910268, 35.1572445], [-96.4910284, 35.1573739], [-96.490846, 35.1573754], [-96.4908487, 35.1575881], [-96.4912724, 35.1575846], [-96.4912698, 35.1573763], [-96.4911239, 35.1573775], [-96.4911223, 35.1572459]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001300000086353a8c6e1f58c00df736a22094414025242df0701f58c013fc2598209441404970d9d7701f58c0920c946f11944140354c231c691f58c03e3c4b90119441407108b023691f58c0b9a7ab3b1694414046216ef36b1f58c0952ded2f169441403a0087f56b1f58c0dc91fb6717944140edc1ffb16b1f58c00611a969179441405e1e21b96b1f58c0ec8e20f01b9441401cbc653d6b1f58c0aacda4f21b9441405878f2446b1f58c02539059e2094414069ddabfb6c1f58c0e97c78962094414010da61026d1f58c03bdff4d324944140d65757056a1f58c0f3188ae0249441402f72aa106a1f58c090decbd82b9441405bdbca01711f58c037ad6fbb2b944140cc20e3f6701f58c02fd516e8249441402d32f0926e1f58c029d027f22494414086353a8c6e1f58c00df736a220944140",-96.49101779,35.15717857)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1 massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.06)
    # STAGE2 openings
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,1.0,2.95)
    for t in [0.077, 0.154, 0.231, 0.308, 0.385, 0.462, 0.538, 0.615, 0.692, 0.769, 0.846, 0.923]: s.win(Lf,t,0.95,1.0,2.95); s.win(Rt,t,0.95,1.0,2.95)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,1.0,2.95)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,4.3,6.35)
    for t in [0.077, 0.154, 0.231, 0.308, 0.385, 0.462, 0.538, 0.615, 0.692, 0.769, 0.846, 0.923]: s.win(Lf,t,0.95,4.3,6.35); s.win(Rt,t,0.95,4.3,6.35)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,4.3,6.35)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,7.7,9.75)
    for t in [0.077, 0.154, 0.231, 0.308, 0.385, 0.462, 0.538, 0.615, 0.692, 0.769, 0.846, 0.923]: s.win(Lf,t,0.95,7.7,9.75); s.win(Rt,t,0.95,7.7,9.75)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,7.7,9.75)
    for t in [0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]: s.win(F,t,1.05,11.1,13.1)
    for t in [0.077, 0.154, 0.231, 0.308, 0.385, 0.462, 0.538, 0.615, 0.692, 0.769, 0.846, 0.923]: s.win(Lf,t,0.95,11.1,13.1); s.win(Rt,t,0.95,11.1,13.1)
    for t in [0.143, 0.286, 0.429, 0.571, 0.714, 0.857]: s.win(Bk,t,0.95,11.1,13.1)
    # STAGE3 features/materials
    s.box(-W2*0.7,W2*0.7,D2,D2+1.7,3.2,3.5,mat='accent'); s.band(-W2,W2,-D2,D2,12.7,13.6,mat='trim',off=0.1); s.win(F,0.5,2.6,0.3,3.1,'door')
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.07)
    # STAGE5 fix (judge largest discrepancy)
    [s.box(x-0.55,x+0.55,D2,D2+0.22,12.65,13.65,mat='trim') for x in range(-30,31,5)]
    s.box(W2,W2+1.7,-D2*0.55,D2*0.55,3.2,3.5,mat='accent'); [s.win(F,t,2.6,0.3,3.1) for t in (0.3,0.7)]
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.6m/total 14.6m from documented storeys + photo proportion; Overture height 5.339165687561035 noted not relied on.",photo_credit="NRHP nomination Photos PDF / cited summary")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
