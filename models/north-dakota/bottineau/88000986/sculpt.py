#!/usr/bin/env python3
"""State Bank of Antler (1905), Antler Sq. Section 7 read (Photos not digitized): 2-story wood-frame Neo-Classical Revival clad pressed metal simulating cut stone, square plan 40ft/side, each elevation 5 bays by giant pilasters + semicircular arches, low-pitched hipped roof behind parapet divided by pedestals 5 bays/side, main entry central bay south, large fixed sash other south bays, 2/2 sash 2nd floor, 2-car garage addition east side, concrete foundation. Match: certain: point-in-footprint, Overture name State Bank of Antler; duplicate refs 88000986 + 100003620 grouped on one GERS/model. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="88000986"; NAME='State Bank of Antler'; GERS="7a123800-1622-4040-9973-acb804abd8f9"
ANG=0; EAVE=7.4; TOTAL=8.6
WALL=[0.74, 0.72, 0.68, 1]; ROOF=[0.4, 0.39, 0.38, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-101.28261474,48.970879659999994)
FOOTPRINTS=[
 {"gersId": "7a123800-1622-4040-9973-acb804abd8f9", "version": 2, "outline": [[-101.2825466, 48.9709279], [-101.282721, 48.9709253], [-101.2827169, 48.9708073], [-101.2825426, 48.9708099], [-101.2825466, 48.9709279]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000025a6553e155259c011a38c5d477c48401d39d219185259c0f32dbd47477c4840b2e19f08185259c0e91be269437c484084ae8e2d155259c00791b17f437c484025a6553e155259c011a38c5d477c4840",-101.28261474,48.970879659999994)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,lambda u,v:T(u+(-1.2),v+(-1.3)),_th)  # stage-5: centred on footprint extent



def massing(s):
    s.walls(-6.1,6.1,-6.1,6.1,0,7.4)
    s.walls(-6.25,6.25,-6.25,6.25,7.4,8.6)
    s.roof_hip(-5.6,5.6,-5.6,5.6,7.6,8.9,2.2,over=0.1)
    s.walls(6.1,9.4,-3.6,3.6,0,3.1)
    s.roof_shed_u(6.1,9.4,-3.6,3.6,3.5,3.1)
def identity(s):
    for u in (-4.8,-2.4,0,2.4,4.8):  # 5 bays, every elevation (stage-5 completion)
        s.win(((-6.1,-6.1),(6.1,-6.1)),(u+6.1)/12.2,1.25,4.6,6.85,"arch")
        s.win(((6.1,6.1),(-6.1,6.1)),(6.1-u)/12.2,1.25,4.6,6.85,"arch")
        s.win(((6.1,-6.1),(6.1,6.1)),(u+6.1)/12.2,1.25,4.6,6.85,"arch")
        s.win(((-6.1,6.1),(-6.1,-6.1)),(6.1-u)/12.2,1.25,4.6,6.85,"arch")
        if u!=0: s.win(((-6.1,-6.1),(6.1,-6.1)),(u+6.1)/12.2,1.6,0.9,3.5)
        s.win(((6.1,6.1),(-6.1,6.1)),(6.1-u)/12.2,1.5,0.9,3.5)
        s.win(((-6.1,6.1),(-6.1,-6.1)),(6.1-u)/12.2,1.5,0.9,3.5)
    s.win(((-6.1,-6.1),(6.1,-6.1)),0.5,1.5,0.15,3.3,"door")
    s.win(((9.4,-3.6),(9.4,3.6)),0.5,4.4,0.15,2.6,"door")
    for v in (-1.8,1.8): s.win(((6.1,3.6),(9.4,3.6)),(v+3.6)/7.2,1.0,1.2,2.6)
def finish(s):
    for u in (-6.1,-3.65,-1.2,1.2,3.65,6.1):  # giant pilasters + pedestals, all sides
        s.box(u-0.28,u+0.28,-6.34,-6.05,0,7.4,mat="trim"); s.box(u-0.28,u+0.28,6.05,6.34,0,7.4,mat="trim")
        s.box(-6.34,-6.05,u-0.28,u+0.28,0,7.4,mat="trim"); s.box(6.05,6.34,u-0.28,u+0.28,0,7.4,mat="trim")
        s.box(u-0.3,u+0.3,-6.48,-6.1,8.6,9.0,mat="trim"); s.box(u-0.3,u+0.3,6.1,6.48,8.6,9.0,mat="trim")
        s.box(-6.48,-6.1,u-0.3,u+0.3,8.6,9.0,mat="trim"); s.box(6.1,6.48,u-0.3,u+0.3,8.6,9.0,mat="trim")
    for h in (1.8,3.65,5.5):  # pressed-metal simulated stone coursing
        s.band(-6.1,6.1,-6.1,6.1,h,h+0.14,mat="trim",off=0.05)
    s.band(-6.25,6.25,-6.25,6.25,7.15,7.45,mat="trim",off=0.1)
    s.band(-6.1,6.1,-6.1,6.1,0,0.55,mat="roof",off=0.06)  # concrete foundation
    s.steps(((-6.1,-6.1),(6.1,-6.1)),0.5,w=2.2,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/parapet 8.6m from 2-story form; Overture height 5.64m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
