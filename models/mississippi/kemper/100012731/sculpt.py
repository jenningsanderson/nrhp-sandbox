#!/usr/bin/env python3
"""Kemper County Hospital, (Old) (100012731), 14632 Highway 39 North, DeKalb.
Evidence: 1949 International Style one-story X-shaped flat-roof stucco hospital, thirteen-bay south facade, concrete entry awning on stucco columns, c.1957 stucco wing, c.1950 two-story clay-tile brick nurse's home east with flat roof and covered walkway. NPS Text/Photos not digitized; MDAH nomination PDF substitute read (Section 7), figures/photo log noted.
MATCH: score 64.2, dist 5.8 m, polygon-overlap, area 1419 m2 complex footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 180deg, +v toward front (270deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 14, 42, 13, 4.4, 'flat'), (0, -6, 16, 28, 4.4, 'flat'), (24, -2, 14, 18, 7.0, 'flat')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='100012731'; NAME='Kemper County Hospital, (Old)'; GERS='f6a0fbb6-f20d-4e27-9f5f-80701621bd78'
ANG=180; EAVE=4.4; TOTAL=7.6; W=42; D=13
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE='stucco'  # brick nurse's home (windows use roof-dark)
ANCHOR=(-88.6533355,32.7771520)
FOOTPRINTS=[
 {'gersId': 'f6a0fbb6-f20d-4e27-9f5f-80701621bd78', 'version': 4, 'outline': [[-88.6535258, 32.7769308], [-88.6533713, 32.7769316], [-88.6533723, 32.7770636], [-88.653323, 32.7770639], [-88.6533229, 32.7770571], [-88.6530638, 32.7770585], [-88.6530647, 32.7771813], [-88.6533104, 32.77718], [-88.6533111, 32.7772646], [-88.6532574, 32.7772649], [-88.6532572, 32.7772299], [-88.652989, 32.7772314], [-88.6529897, 32.7773238], [-88.6533062, 32.7773221], [-88.6533067, 32.7773932], [-88.6534391, 32.7773925], [-88.6534375, 32.7771828], [-88.6536038, 32.7771819], [-88.653603, 32.777077], [-88.6535001, 32.7770775], [-88.6534992, 32.7769682], [-88.6535261, 32.776968], [-88.6535258, 32.7769308]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000017000000e785e05dd32956c0a8a0ec77726340404869dbd5d02956c04e9da27e7263404030270ddad02956c0bd74eed17663404060ae450bd02956c07cb372d476634040964eda0ad02956c0f3cf679b76634040e5cc1bcccb2956c0174a26a776634040032be2cfcb2956c0094845ad7a634040bf886cd6cf2956c07a8d5da27a63404048275cd9cf2956c055ab0a687d634040ae3720f8ce2956c013ea8e6a7d634040197849f7ce2956c097fcf4447c63404075e95f92ca2956c04f368a517c634040fe874f95ca2956c083b3a5587f6340408ad1cec4cf2956c0a1fa624a7f6340407eb0e7c6cf2956c0ff10d19e816340405f1b3bf2d12956c0edd3f19881634040b81e85ebd12956c0c181dab97a634040a56208a5d42956c086c54db27a6340405264ada1d42956c0a5bc564277634040b25b15f2d22956c08d7a88467763404094fd4eeed22956c01884a8b17363404046a5225fd32956c0ee04fbaf73634040e785e05dd32956c0a8a0ec7772634040',-88.6533355,32.7771520)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: X-shaped plan (front bar + two diagonal wings, east wing read as
    # the c.1957 wing), parapets, concrete entry awning, brick nurse's home.
    # Placement inside the merged complex footprint remains approximate (HELD).
    s.walls(-21.0,21.0,7.5,13.0,0,4.4)
    s.box(-20.85,20.85,7.65,12.85,4.4,4.68,mat="roof"); s.band(-21.0,21.0,7.5,13.0,4.4,4.78,mat="trim",off=0.08)  # parapet
    wing_w=[(0.85,5.96),(-14.15,-15.04),(-19.85,-10.96),(-4.85,10.04)]
    wing_e=[(-x,v) for x,v in wing_w]
    for wing in (wing_w,wing_e):
        s.prism(wing,0,4.4,mat="wall")
        s.prism(wing,4.4,4.75,mat="trim",cap="roof")  # parapet + flat roof
    F=((-21.0,13.0),(21.0,13.0))
    for i in range(13):  # thirteen-bay south facade
        t=(i+0.5)/13
        if i==6: s.win(F,t,1.7,0.15,2.75,"door")
        else: s.win(F,t,1.15,1.0,3.6,mat="roof")
    for wing in (wing_w,wing_e):  # wing windows along the outer long edges
        for a,b in ((wing[0],wing[1]),(wing[3],wing[2])):
            for t in (0.3,0.55,0.8): s.win((a,b),t,1.05,1.1,3.4,mat="roof")
    s.box(-3.1,3.1,13.0,15.3,3.15,3.38,mat="trim")  # concrete entry awning
    s.box(-2.85,-2.45,14.75,15.15,0,3.15,mat="wall"); s.box(2.45,2.85,14.75,15.15,0,3.15,mat="wall")  # stucco columns
    s.steps(F,0.5,w=3.0,top=0.35,n=2)
    s.walls(17.0,31.0,-11.0,7.0,0,7.0,mat="accent")  # two-story brick nurse's home
    s.box(17.15,30.85,-10.85,6.85,7.0,7.3,mat="roof"); s.band(17.0,31.0,-11.0,7.0,7.0,7.42,mat="accent",off=0.08)  # clay-tile flat roof + parapet
    for t in (0.18,0.39,0.61,0.82):  # two window rows
        s.win(((17.0,7.0),(31.0,7.0)),t,1.0,1.0,2.7,mat="roof")
        s.win(((17.0,7.0),(31.0,7.0)),t,1.0,4.3,6.0,mat="roof")
        s.win(((31.0,7.0),(31.0,-11.0)),t,1.0,1.0,2.7,mat="roof")
        s.win(((31.0,7.0),(31.0,-11.0)),t,1.0,4.3,6.0,mat="roof")
    s.box(12.5,17.0,-1.1,1.1,2.85,3.05,mat="trim")  # covered walkway
    s.column(13.2,0.85,0,2.85,0.11); s.column(16.3,0.85,0,2.85,0.11)
    s.column(13.2,-0.85,0,2.85,0.11); s.column(16.3,-0.85,0,2.85,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
