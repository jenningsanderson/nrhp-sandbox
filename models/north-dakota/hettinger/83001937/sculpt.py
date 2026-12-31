#!/usr/bin/env python3
"""Riverside / McKenzie Hotel (1887, additions pre-1923), 418 Main St, New England. Section 7 + historic photo viewed: 2.5-story wood-frame facing east Main St, fieldstone foundation, narrow clapboards, centre original square section N-S gable roof diagonal shingles in gable ends + paired windows, west hip-roof addition slightly wider (basement exposed west), east gambrel-roof addition with 3 hip dormers N+S, 3 windows gambrel east end, 3-story east porch (2nd story carved columns/brackets, spindle railings 2nd/3rd, lower enclosed plate glass). Livery barn south not modelled. Match: assumptive+merged: nearest 22.7m score 17.3, 1862m2 merged block (hotel+livery+later); hotel modelled at east/Main St portion, held. Anchor=footprint ring vertex-mean. Frame u at 0deg from east. No procedural generator; explicit dimensions. Rounds stage-1 massing, stage-2 identity, stage-3 materials candidate (no stage-4; separate judge)."""
import sys
from pathlib import Path
REF="83001937"; NAME='Riverside'; GERS="52fba3b8-85f6-4c73-8d31-69af5ad034b9"
ANG=0; EAVE=7.4; TOTAL=10.6
WALL=[0.36, 0.3, 0.25, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-102.8672657,46.535051768)
FOOTPRINTS=[
 {"gersId": "52fba3b8-85f6-4c73-8d31-69af5ad034b9", "version": 2, "outline": [[-102.8671413, 46.5353208], [-102.867168, 46.5353208], [-102.86746, 46.5353201], [-102.8676814, 46.5353197], [-102.8676809, 46.5352106], [-102.867638, 46.5352107], [-102.8676371, 46.5350064], [-102.8674194, 46.5350069], [-102.8674189, 46.5349052], [-102.8673502, 46.5349053], [-102.8672981, 46.5349054], [-102.8672979, 46.5348726], [-102.8672771, 46.5348727], [-102.8672516, 46.5348727], [-102.8672129, 46.5348728], [-102.867213, 46.5349024], [-102.8668591, 46.5349032], [-102.8668596, 46.5350139], [-102.8670629, 46.5350134], [-102.8670769, 46.5350134], [-102.8670765, 46.5349345], [-102.8671395, 46.5349344], [-102.8671398, 46.5350624], [-102.8671411, 46.5352731], [-102.8671413, 46.5353208]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000b320393e7fb759c02d6f586485444740d10836ae7fb759c02d6f586485444740a4a5f27684b759c01b32795e854447403d16911788b759c0c8331e5b854447404937781588b759c07cbcebc78144474014b1886187b759c0117cc2c881444740f652c25d87b759c04a93f7167b4447409fbaa8cc83b759c03251291b7b444740abdb8fca83b759c0ec3a0ac67744474076cb69aa82b759c081fae0c67744474082d8e3cf81b759c016bab7c777444740ed180dcf81b759c0644392b4764447407644cf7781b759c0f90269b576444740d6d9da0c81b759c0f90269b576444740d60a896a80b759c08ec23fb676444740a16af46a80b759c0a5468dae774447405c2f979e7ab759c04c4343b577444740500eb0a07ab759c0e5b3e1557b444740cbc463f57db759c0fcf5af517b4447407e271c307eb759c0fcf5af517b44474054a86e2e7eb759c04580d3bb784447407764ac367fb759c0b0c0fcba78444740d783ee377fb759c0dea8baec7c4447401e61623d7fb759c0da7635d483444740b320393e7fb759c02d6f586485444740",-102.8672657,46.535051768)
T,_th=uv_transform(ANG)
def make():
    install_panelization(Builder,[True,2.8])  # stage-5: panelize large planes so openings/bays read in renders (no wedge diagonals)
    return UVSculptor(PTS,T,_th)


def massing(s):
    s.walls(-4,4,-5,5,0,7.4)
    s.roof_gable(-4,4,-5,5,7.4,10.2,axis="v",over=0.4)
    s.walls(-11,-4,-5.6,5.6,0,6.8)
    s.roof_hip(-11,-4,-5.6,5.6,6.8,9.2,2.6,over=0.4)
    s.walls(4,11,-5,5,0,6.6)
    s.roof_shed_v(4,11,-5,-2.2,6.6,9.0); s.roof_shed_v(4,11,-2.2,2.2,9.0,10.6); s.roof_shed_v(4,11,2.2,5,9.0,6.6)
def identity(s):
    for v in (-3.2,0,3.2): s.win(((11,-5),(11,5)),(v+5)/10,1.15,7.0,9.3)
    for u in (-9.5,-7,-1.8,1.8,6,9):
        for h0,h1 in ((1.2,3.4),(4.4,6.6)):
            s.win(((-11,-5.6),(11,-5.6)),(u+11)/22,1.05,h0,h1)
            s.win(((11,5.6),(-11,5.6)),(11-u)/22,1.05,h0,h1)
    for u in (-1.3,1.3):  # paired windows in centre gable ends
        s.win(((-4,-5),(4,-5)),(u+4)/8,0.95,7.7,9.4)
        s.win(((4,5),(-4,5)),(4-u)/8,0.95,7.7,9.4)
    s.win(((11,-5),(11,5)),0.5,1.5,0.2,3.2,"door")
    for v in (-3.4,-1.7,1.7,3.4): s.win(((11,-5),(11,5)),(v+5)/10,1.45,0.7,3.25)  # enclosed porch glass
def finish(s):
    for u in (5.6,7.6,9.6):
        s.dormer(u,-4.4,"S",7.3,w=1.1,h=1.4); s.dormer(u,4.4,"N",7.3,w=1.1,h=1.4)
    s.box(11,12.9,-5.1,5.1,3.3,3.58,mat="roof"); s.box(11,12.9,-5.1,5.1,6.5,6.78,mat="roof")
    s.box(11,12.9,-5.1,5.1,0.15,0.4,mat="trim")   # porch deck
    for v in (-4.7,-2.4,0,2.4,4.7):
        s.column(12.6,v,0.4,3.3,0.13,mat="trim")
        s.column(12.6,v,3.58,6.5,0.13,mat="trim")  # carved porch columns, 2nd story
        s.column(12.6,v,6.78,9.0,0.11,mat="trim")
    s.rail(((12.85,-5),(12.85,5)),3.58,4.5,n=18)  # spindle railings 2nd/3rd
    s.rail(((12.85,-5),(12.85,5)),6.78,7.65,n=18)
    s.box(12.55,12.95,-1.6,1.6,7.9,8.45,mat="trim")  # HOTEL sign board only
    s.chimney(-1,0,9.0,11.0,0.8,mat="wall"); s.chimney(7,0,9.4,11.2,0.8,mat="wall")
    s.band(-11,11,-5.6,5.6,0,0.8,mat="roof",off=0.07)  # fieldstone foundation

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/gambrel top 10.6m from 2.5-story form+photo.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
