#!/usr/bin/env python3
"""Watson Academy (82000625), Academy St., Epping.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1883 2.5-story five-by-two-bay wooden academy, south gable-front principal block flanked by recessed one-story east/west wings with false gables under sweeping gable roof, central double-door entrance six-light transom, open porch hipped roof + pedimented gable, double turned columns/arched spandrel/balustrade, paired 4/4 sash, tripartite centre windows, ornate Stick/Queen Anne gable strapwork + bull's-eye windows, granite/brick foundation with flared drip cap; chimneys/tower removed. Photo 1 viewed (boarded).
MATCH: confident. Chosen bda3987f v2 score140.0 dist0.0 point-in-footprint area231.9 name 'Watson Academy' - confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 17.3deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000625"; NAME="Watson Academy"; GERS="bda3987f-8c27-4cc9-92fe-36dea0124ce7"
ANG=17.3; EAVE=6.8; TOTAL=11.8
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.27, 0.26, 0.28, 1]; ACCENT=[0.4, 0.38, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-71.07518647894737,43.0434203)
FOOTPRINTS=[
 {'gersId': 'bda3987f-8c27-4cc9-92fe-36dea0124ce7', 'version': 2, 'outline': [[-71.0753417, 43.0434353], [-71.0753079, 43.043366], [-71.075272, 43.0433745], [-71.0752661, 43.0433653], [-71.0752084, 43.0433796], [-71.0751979, 43.0433644], [-71.0751608, 43.0433723], [-71.0751679, 43.0433874], [-71.0751325, 43.0433961], [-71.0751357, 43.0434039], [-71.075087, 43.0434174], [-71.0750591, 43.0434247], [-71.0750735, 43.0434549], [-71.0750993, 43.0434481], [-71.0751101, 43.0434678], [-71.0751486, 43.0434588], [-71.0751808, 43.0435254], [-71.0753086, 43.0434961], [-71.0752852, 43.0434477], [-71.0753417, 43.0434353]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000140000009a61fe65d2c451c0f87eb4498f85454059e839d8d1c451c011e15f048d8545407d93a641d1c451c07c7dad4b8d854540d67fe728d1c451c0ffa380fe8c8545409b98e436d0c451c023a875768d854540964eda0ad0c451c0c4e7f3f68c8545403d7c3e6fcfc451c0b20639398d854540600d068dcfc451c07c07e4b78d85454078978bf8cec451c01123df008e854540c690f705cfc451c06a824d428e854540b456b439cec451c0e7898cb38e8545401af1aec4cdc451c0582bc9f08e854540f6d21401cec451c0ec2c1fee8f854540f65c4b6dcec451c0634914b58f8545405bc6979acec451c0ecb6555a90854540c6d5123ccfc451c0995cd60e90854540605221c3cfc451c0cdc5843d92854540e28629dbd1c451c07480bb4791854540dcf70379d1c451c0104bb9b18f8545409a61fe65d2c451c0f87eb4498f854540",-71.07518647894737,43.0434203)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.0,4.2,-3.9,5.3,0,6.8)  # principal block, south facade -v
    s.roof_gable(-7.0,4.2,-3.9,11.0,6.8,11.8,axis='v',over=0.4)
    s.walls(-7.0,3.9,5.3,11.0,0,5.6)  # rear portion under same sweeping roof
    s.walls(-11.6,-7.0,-2.8,5.3,0,3.6)  # west one-story recessed wing
    s.walls(4.2,10.0,-2.7,3.2,0,3.6)  # east one-story recessed wing
    # Stage 5: sweeping unified roof -- main gable slopes continue down over
    # both recessed wings (no separate wing gables); the shed end triangles
    # are the documented false-gable panels on the wing fronts.
    s.roof_shed_u(-11.6,-7.0,-2.8,5.3,3.7,6.8,over=0.25)
    s.roof_shed_u(4.2,10.0,-2.7,3.2,6.8,3.7,over=0.25)
    s.band(-11.6,10.0,-3.9,5.3,0,0.8,mat='accent',off=0.08)  # granite/brick foundation

    F=((-7.0,-3.9),(4.2,-3.9))
    s.win(F,(-1.4+7.0)/11.2,1.7,0.8,3.5,'door')
    for u in (-5.2,2.4): s.win(F,(u+7.0)/11.2,1.7,1.35,3.7); s.win(F,(u+7.0)/11.2,1.05,4.35,6.35)
    s.win(F,(-1.4+7.0)/11.2,2.3,4.35,6.35)  # tripartite centre window
    s.win(((-11.6,-2.8),(-7.0,-2.8)),0.5,1.25,1.15,3.25); s.win(((4.2,-2.7),(10.0,-2.7)),0.5,1.25,1.15,3.25)
    for v in (-0.5,2.8):
        s.win(((-11.6,5.3),(-11.6,-2.8)),(5.3-v)/8.1,1.0,1.2,3.25)
        s.win(((10.0,-2.7),(10.0,3.2)),(v+2.7)/5.9,1.0,1.2,3.25)
    for u in (-4.5,-1.4,1.8): s.win(((3.9,11.0),(-7.0,11.0)),(3.9-u)/10.9,1.0,1.3,3.6); s.win(((3.9,11.0),(-7.0,11.0)),(3.9-u)/10.9,1.0,4.2,5.4)
    s.win(((-11.6,-2.8),(-7.0,-2.8)),0.74,0.75,4.85,5.6,'disc')  # bull's-eye in west false-gable panel
    s.win(((4.2,-2.7),(10.0,-2.7)),0.21,0.75,4.85,5.6,'disc')  # bull's-eye in east false-gable panel
    s.win(F,0.5,0.8,9.3,10.1,'disc')  # bull's-eye in main gable strapwork

    s.box(-3.4,0.6,-5.7,-3.9,0.55,0.85,mat='trim')  # porch deck
    for u in (-3.25,-2.95,-0.55,-0.25,0.25,0.5): s.column(u,-5.45,0.85,3.85,r=0.09)  # double turned columns
    s.roof_hip(-3.4,0.6,-5.7,-3.9,3.85,5.15,1.1,over=0.25)  # porch hip + gable approx
    s.box(-3.4,0.6,-5.62,-5.38,3.25,3.85,mat='trim')  # arched spandrel band between columns
    s.brackets(((-3.3,-5.5),(0.5,-5.5)),3.3,n=6)
    s.rail(((-3.3,-5.6),(0.5,-5.6)),0.9,1.75,n=9)
    s.rail(((-3.35,-5.6),(-3.35,-4.0)),0.9,1.75,n=4); s.rail(((0.55,-4.0),(0.55,-5.6)),0.9,1.75,n=4)  # porch side balustrades
    s.band(-7.0,4.2,-3.9,5.3,6.35,6.8,mat='trim',off=0.1)
    # Stickwork strapwork as applied battens on the gable face (not a floating panel)
    s.box(-3.8,1.0,-4.06,-3.9,8.55,8.78,mat='trim')
    for u,top in ((-3.7,9.7),(-1.4,11.2),(0.9,9.7)): s.box(u-0.11,u+0.11,-4.06,-3.9,8.55,top,mat='trim')
    s.steps(((-3.4,-5.7),(0.6,-5.7)),0.18,w=1.7,top=0.8,n=4)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.8m steep gable-front from photo; Overture height 6.06m near eave, corroborating.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
