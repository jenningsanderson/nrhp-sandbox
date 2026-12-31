#!/usr/bin/env python3
"""Dickinson Carnegie Public Library (1908, WPA west addition), 139 3rd St W. Section 7 read (Photos not digitized): 48x36ft raised 1-story white mottled brick, Bedford stone trim, north front stone pillars cornice+pediment, Doric entrance massive stone pillars, 'Public Library 1908' inscription, oak/beveled glass doors diamond-pane sidelights/transom, dark brick basement separated molded stone course, 6 wide + 6 high windows, hipped roof; 2-story west addition light brick molded concrete trim, west grade entrance. Match: assumptive+fragmented: ML footprints fragment library+addition; largest 239m2 piece chosen 12.7m score 27.3, held. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="08000735"; NAME='Dickinson (Carnegie Area) Public Library'; GERS="5572852a-2b6d-4c8c-b1e2-acf21220d4eb"
ANG=0; EAVE=6.8; TOTAL=9.4
WALL=[0.87, 0.84, 0.78, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-102.78819795714286,46.883869985714284)
FOOTPRINTS=[
 {"gersId": "5572852a-2b6d-4c8c-b1e2-acf21220d4eb", "version": 4, "outline": [[-102.7882438, 46.8838472], [-102.7882441, 46.8838417], [-102.7880165, 46.8838353], [-102.7880108, 46.8839304], [-102.7883106, 46.8839389], [-102.7883161, 46.8838492], [-102.7882438, 46.8838472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000096911f9672b259c0a154b1e721714740f5b0619772b259c0a72b8eb921714740560dc2dc6eb259c07246de832171474044b9d9c46eb259c058f89fa124714740c5854dae73b259c0c394ede824714740421a5fc573b259c0424c78f82171474096911f9672b259c0a154b1e721714740",-102.78819795714286,46.883869985714284)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,T,_th)


def massing(s):
    s.walls(-7.3,7.3,-5.5,5.5,0,6.8)
    s.roof_hip(-7.3,7.3,-5.5,5.5,6.8,9.4,4.2,over=0.45)
    s.walls(-13.2,-7.3,-4.6,4.6,0,6.9)           # WPA west addition, subordinated (stage-5)
    s.box(-13.4,-7.1,-4.8,4.8,6.9,7.35,mat="roof")
    s.walls(-3.0,3.0,5.5,7.1,0,6.2)              # north entrance portico
def identity(s):
    s.win(((-3.0,7.1),(3.0,7.1)),0.5,2.2,1.2,4.6,"door")
    for u in (-5.4,-3.4,3.4,5.4):
        s.win(((-7.3,5.5),(7.3,5.5)),(u+7.3)/14.6,1.5,2.6,5.9)
        s.win(((7.3,-5.5),(-7.3,-5.5)),(7.3-u)/14.6,1.5,2.6,5.9)
    for v in (-3.2,0,3.2):
        s.win(((7.3,-5.5),(7.3,5.5)),(v+5.5)/11,1.5,2.6,5.9)
    for v in (-3.0,0,3.0):
        for h0,h1 in ((1.3,3.2),(4.0,6.1)):
            s.win(((-13.2,-4.6),(-13.2,4.6)),(v+4.6)/9.2,1.25,h0,h1)
    for u in (-11.5,-9.0):
        for h0,h1 in ((1.3,3.2),(4.0,6.1)):
            s.win(((-13.2,4.6),(-7.3,4.6)),(u+13.2)/5.9,1.2,h0,h1)
            s.win(((-7.3,-4.6),(-13.2,-4.6)),(-7.3-u)/5.9,1.2,h0,h1)
    for u in (-5,-2.5,2.5,5): s.win(((-7.3,5.5),(7.3,5.5)),(u+7.3)/14.6,1.3,0.45,1.9)
def finish(s):
    for u in (-2.7,-0.9,0.9,2.7): s.column(u,7.0,1.0,6.2,0.34,mat="trim")  # Doric stone pillars
    s.box(-3.35,3.35,5.45,7.35,6.2,6.75,mat="trim")   # entablature/cornice
    s.B.g.triangle("trim",P(s.T(-3.35,7.3),6.75),P(s.T(3.35,7.3),6.75),P(s.T(0,7.3),8.15))  # pediment
    s.box(-2.7,2.7,7.28,7.42,5.3,6.05,mat="trim")     # inscription panel board only
    s.band(-7.3,7.3,-5.5,5.5,0,2.05,mat="roof",off=0.06)   # dark brick basement
    s.band(-7.3,7.3,-5.5,5.5,2.05,2.42,mat="trim",off=0.11)  # molded stone course
    s.band(-7.3,7.3,-5.5,5.5,6.35,6.8,mat="trim",off=0.14)
    s.band(-13.2,-7.3,-4.6,4.6,6.55,6.9,mat="trim",off=0.09)
    s.steps(((-3.0,7.1),(3.0,7.1)),0.5,w=3.6,top=1.2,n=6)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 9.4m raised 1-story + basement.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
