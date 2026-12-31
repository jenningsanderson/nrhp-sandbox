#!/usr/bin/env python3
"""Beulah School (1920, additions 1930/1949/1953), 205 2nd St NW, Beulah. Section 7 + Photos 1-2 viewed: 2-story brick raised-basement Prairie School, original 47'5x74'6in rough reddish-brown brick, low-pitched hip roof wide eaves, south front 4 bays by brick pilasters, entrance bay 1 offset with concrete cap/hood + graduated steps, 3 windows/bay levels 2-3, single bay 4, concrete sill course, brick panels, later large additions east/west/north forming merged complex in footprint. Match: point-in-footprint score 90 but 2247m2 merged school complex; 1920 school + additions modelled as massing within footprint, held merged/complex. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="97001200"; NAME='Beulah School'; GERS="aa161ea6-f392-4049-8d42-5906f4fc520c"
ANG=0; EAVE=10.5; TOTAL=13.0
WALL=[0.44, 0.21, 0.16, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-101.78044745925926,47.26510403333333)
FOOTPRINTS=[
 {"gersId": "aa161ea6-f392-4049-8d42-5906f4fc520c", "version": 2, "outline": [[-101.7805168, 47.2651631], [-101.7805168, 47.2651073], [-101.7805745, 47.2651073], [-101.7805745, 47.2651564], [-101.7807971, 47.2651565], [-101.7807971, 47.265131], [-101.7809835, 47.265131], [-101.7809836, 47.2649417], [-101.7807971, 47.2649417], [-101.7807971, 47.2649335], [-101.7803519, 47.2649335], [-101.7803519, 47.264868], [-101.7800166, 47.264868], [-101.7800165, 47.2650609], [-101.7799053, 47.2650609], [-101.7799052, 47.2652238], [-101.7800165, 47.2652238], [-101.7800165, 47.2652138], [-101.7803518, 47.2652138], [-101.7803519, 47.2651073], [-101.7804632, 47.2651073], [-101.7804631, 47.2651812], [-101.7804423, 47.2651882], [-101.7804846, 47.2652461], [-101.7805658, 47.2652188], [-101.7805234, 47.2651609], [-101.7805168, 47.2651631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000a17ebcfcf37159c0914d4dddf0a14740a17ebcfcf37159c026b73709efa14740dc65bfeef47159c026b73709efa14740dc65bfeef47159c09d2919a5f0a14740f2536694f87159c032e9efa5f0a14740f2536694f87159c0f01307d0efa14740cdcd37a2fb7159c0f01307d0efa14740972da3a2fb7159c05f6c109ce9a14740f2536694f87159c05f6c109ce9a14740f2536694f87159c0b20e4757e9a14740c6771849f17159c0b20e4757e9a14740c6771849f17159c0e3e0d231e7a1474093d5becaeb7159c0e3e0d231e7a14740c97553caeb7159c06379fc83eda14740885eebf7e97159c06379fc83eda14740befe7ff7e97159c0788f7ddaf2a14740c97553caeb7159c0788f7ddaf2a14740c97553caeb7159c054b99a86f2a14740fc17ad48f17159c054b99a86f2a14740c6771849f17159c026b73709efa14740d1eeeb1bf37159c026b73709efa14740078f801bf37159c0ccc12275f1a1474090ba42c4f27159c07e24dbaff1a147400602ae75f37159c01e728e95f3a1474012d841caf47159c066248cb0f2a14740d1306b18f47159c0c6d6d8caf0a14740a17ebcfcf37159c0914d4dddf0a14740",-101.78044745925926,47.26510403333333)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,T,_th)



def massing(s):
    s.walls(-11.4,11.4,-7.2,7.2,0,10.5)
    s.roof_hip(-11.4,11.4,-7.2,7.2,10.5,13.0,5.5,over=0.8)
    s.walls(11.4,30,-9,9,0,7.6)
    s.box(11.4,30,-9,9,7.6,8.1,mat="roof")
    s.walls(-30,-11.4,-8,8,0,6.8)
    s.box(-30,-11.4,-8,8,6.8,7.3,mat="roof")
def identity(s):
    s.win(((-11.4,-7.2),(11.4,-7.2)),0.125,2.2,0.4,3.9,"door")  # entrance, bay 1 offset
    for bay in (-8.55,-2.85,2.85):  # bays 1-3: three windows/bay, levels 2-3
        for du in (-1.45,0,1.45):
            for h0,h1 in ((5.0,7.4),(8.2,10.0)):
                s.win(((-11.4,-7.2),(11.4,-7.2)),(bay+du+11.4)/22.8,1.05,h0,h1)
    for h0,h1 in ((5.0,7.4),(8.2,10.0)):  # bay 4 single
        s.win(((-11.4,-7.2),(11.4,-7.2)),(8.55+11.4)/22.8,1.2,h0,h1)
    for u in (-8.55,-2.85,2.85,8.55): s.win(((-11.4,-7.2),(11.4,-7.2)),(u+11.4)/22.8,1.3,1.7,3.7)
    for u in range(15,29,4):  # east addition regular windows, own faces
        for h0,h1 in ((1.6,3.8),(4.8,6.9)):
            s.win(((11.4,-9),(30,-9)),(u-11.4)/18.6,1.5,h0,h1)
            s.win(((30,9),(11.4,9)),(30-u)/18.6,1.5,h0,h1)
    for u in range(-27,-13,4):
        for h0,h1 in ((1.6,3.8),(4.6,6.3)):
            s.win(((-30,-8),(-11.4,-8)),(u+30)/18.6,1.5,h0,h1)
            s.win(((-11.4,8),(-30,8)),(-11.4-u)/18.6,1.5,h0,h1)
    for v in (-5,0,5):
        s.win(((30,-9),(30,9)),(v+9)/18,1.5,1.6,3.8); s.win(((30,-9),(30,9)),(v+9)/18,1.5,4.8,6.9)
        s.win(((-30,8),(-30,-8)),(8-v)/16,1.5,1.6,3.8)
def finish(s):
    for u in (-11.4,-5.7,0,5.7,11.4):  # brick pilasters dividing 4 south bays, with caps
        s.box(u-0.42,u+0.42,-7.68,-7.12,0,10.5,mat="wall")
        s.box(u-0.55,u+0.55,-7.78,-7.08,10.0,10.5,mat="trim")
    s.band(-11.4,11.4,-7.2,7.2,4.55,4.85,mat="trim",off=0.1)   # concrete sill course
    s.band(-11.4,11.4,-7.2,7.2,10.15,10.5,mat="trim",off=0.12)
    s.box(-10.3,-6.9,-8.25,-7.05,4.15,4.6,mat="trim")           # entrance concrete hood
    for u in (-9.9,-7.3): s.column(u,-8.05,0.4,4.15,0.16,mat="trim")
    s.band(11.4,30,-9,9,7.25,7.6,mat="trim",off=0.09); s.band(-30,-11.4,-8,8,6.45,6.8,mat="trim",off=0.09)
    s.chimney(-6,2,11.5,14.2,1.1,mat="wall")
    s.steps(((-11.4,-7.2),(11.4,-7.2)),0.125,w=3.6,top=0.9,n=5)  # graduated entrance steps

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m/ridge 13m from photos (raised basement+2 stories); Overture height 6.45m complex mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
