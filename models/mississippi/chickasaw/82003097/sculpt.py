#!/usr/bin/env python3
"""Judge Bates House (82003097), S. Monroe St., Houston.
Evidence: 1845-50 two-story frame/clapboard Greek Revival house, gable roof, exterior brick chimneys, three-bay facade, giant-order portico with coupled vernacular Doric columns, pair of bay windows, small cantilevered balcony, pilasters and dentiled cornice, single-pile plan with large rear ell. Photos 1-2 viewed (front and side/rear).
MATCH: NPS point on merged library block north (655 m2, rejected as merged/wrong); 330 S Monroe coords 33.894111,-88.997858 give footprint at point area ~197 m2, 15.4x20.4 m incl rear ell. Flagged reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 3, 13, 9, 6.8, 'gable_u'), (2, -6, 8, 10, 5.2, 'gable_v')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='82003097'; NAME='Judge Bates House'; GERS='ebe3723b-793f-4993-92d8-a91921b7c085'
ANG=0; EAVE=6.8; TOTAL=9.4; W=13; D=9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-88.9978526,33.8941421)
FOOTPRINTS=[
 {'gersId': 'ebe3723b-793f-4993-92d8-a91921b7c085', 'version': 4, 'outline': [[-88.9979334, 33.8941906], [-88.9979312, 33.894127], [-88.9978803, 33.8941282], [-88.997877, 33.8940326], [-88.9977671, 33.8940352], [-88.997769, 33.8940921], [-88.9977985, 33.8940914], [-88.997802, 33.8941924], [-88.9978422, 33.8941915], [-88.9978431, 33.8942172], [-88.997894, 33.894216], [-88.9978932, 33.8941915], [-88.9979334, 33.8941906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000082250d24de3f56c000b26bd674f240401dead21ade3f56c03cbce7c072f24040a7745545dd3f56c036b7f8ca72f240408f1b7e37dd3f56c0684705a96ff2404096e1896adb3f56c085bcd4be6ff240409cfd8172db3f56c0558e249c71f24040dd5f3deedb3f56c04351459671f240408978ebfcdb3f56c0772a85e574f2404065e487a5dc3f56c03b6ef8dd74f2404083424ea9dc3f56c0a6c28eb575f24040fab7cb7edd3f56c0acc77dab75f24040a6b9707bdd3f56c03b6ef8dd74f2404082250d24de3f56c000b26bd674f24040',-88.9978526,33.8941421)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-6.5,6.5,-1.5,7.5,0,6.8)
    s.roof_gable(-6.5,6.5,-1.5,7.5,6.8,9.4,axis='u',over=0.35)
    s.walls(-2.0,6.0,-11.0,-1.0,0,5.2)
    s.roof_gable(-2.0,6.0,-11.0,-1.0,5.2,7.4,axis='v',over=0.35)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-6.5,7.5),(6.5,7.5)); Bk=((6.5,-1.5),(-6.5,-1.5))
    Lf=((-6.5,-1.5),(-6.5,7.5)); Rt=((6.5,7.5),(6.5,-1.5))
    for t in [0.167, 0.5, 0.833]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.40,0.90,3.20,'arch')
    for t in [0.167, 0.5, 0.833]:
        s.win(Rt,t,0.95,0.9,3.2)  # Stage-5: no fan ornaments on side/rear walls
        if t>0.6: s.win(Lf,t,0.95,0.9,3.2)
        s.win(Bk,t,0.95,0.9,3.2)
    for t in [0.167, 0.5, 0.833]:
        s.win(F,t,1.40,4.30,6.30,'arch')
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,4.3,6.3); s.win(Rt,t,0.95,4.3,6.3); s.win(Bk,t,0.95,4.3,6.3)
    for t in [0.25, 0.75]: s.win(((-2.0,-1.0),(6.0,-1.0)),t,1.0,1.0,4.40)
    # Details (porch, chimneys, documented features)
    s.box(-3.575,3.575,7.5,10.1,0.25,0.5,mat="trim")  # porch deck
    # Stage-5: pedimented giant-order portico on coupled Doric columns
    s.box(-3.75,3.75,9.65,10.18,5.9,6.28,mat="trim")  # entablature
    s.roof_gable(-3.575,3.575,7.5,10.1,6.28,7.65,axis="v",over=0.22)  # pediment
    for u in (-3.3,-2.78,-0.34,0.34,2.78,3.3): s.column(u,9.85,0.5,5.9,0.15)
    for u in (-5.95,-2.0,2.0,5.95): s.box(u-0.22,u+0.22,7.5,7.7,0,6.45,mat="trim")  # facade pilasters
    s.brackets(((-6.5,7.5),(6.5,7.5)),6.48,n=12)  # dentiled cornice
    for sx in (-1,1):  # pair of bay windows with hip caps
        s.box(min(sx*6.5,sx*7.35),max(sx*6.5,sx*7.35),-0.6,2.6,0.4,3.35,mat="wall")
        s.roof_hip(min(sx*6.5,sx*7.35),max(sx*6.5,sx*7.35),-0.6,2.6,3.35,3.95,inset=0.42,over=0.12)
        s.win(((sx*7.35,-0.6),(sx*7.35,2.6)),0.5,1.5,1.0,3.0)
    s.steps(((-3.575,10.1),(3.575,10.1)),0.5,w=2.4,top=0.5,n=3)
    s.chimney(-6.8,3,7.199999999999999,9.6,0.8,mat="accent")
    s.chimney(6.8,3,7.199999999999999,9.6,0.8,mat="accent")
    s.box(-1.3,1.3,7.5,8.6,3.5,3.68,mat="trim")
    s.rail(((-1.3,8.55),(1.3,8.55)),3.68,4.5,n=7)
    s.band(-6.5,6.5,-1.5,7.5,6.45,6.75,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
