#!/usr/bin/env python3
"""Bennett Farm (02000960), 11 Bennett Rd., Henniker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Bennett Farm main house c.1780: southeast-facing 2.5-story side-gable five-bay front, granite foundation, metal gable roof centre chimney, wood shingle first story/clapboard above, Italianate centre entry round-arched glazed panels, 2/2 windows, NE side two windows/story + gable window, SW side gable+two second-story windows and four first-story windows under open porch spanning SW elevation, 1.5-story ell/summer kitchen offset rear with perpendicular gable, dormer, cross gable, sweet room/woodshed shed roofs beyond. Barn 40x50ft is separate candidate b17ed28f (186.4m2 exact) not modelled. Photo viewed (front + SW porch/ell left).
MATCH: Polygon-overlap farm complex: chosen a4354f56 224.6m2 east block as main house+ell (irregular merged plan 23.1x11.2m in uv). REJECTED b17ed28f 186.4m2 = 40x50ft barn exactly; 1eba8f0a/50b98a74/066a9817 outbuildings/yellow house west/north. identity_held: assumptive within polygon-overlap set, all score30.
Anchor = footprint ring vertex-mean (-71.7913382,43.1699926), never NRHP point [-71.79210777215076, 43.17081867849968].
Frame: u at 31.8deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="02000960"; NAME="Bennett Farm"; GERS="a4354f56-74a3-4b82-a32b-85ad27309160"
ANG=31.8; EAVE=5.8; TOTAL=8.6
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.42, 0.44, 0.45, 1]; ACCENT=[0.5, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7913382,43.1699926)
FOOTPRINTS=[
 {'gersId': 'a4354f56-74a3-4b82-a32b-85ad27309160', 'version': 4, 'outline': [[-71.7914082, 43.1700235], [-71.7913914, 43.1700038], [-71.7914647, 43.1699704], [-71.7914172, 43.1699149], [-71.7913129, 43.1699623], [-71.7913039, 43.1699517], [-71.7911668, 43.1700141], [-71.7912403, 43.1701], [-71.7914082, 43.1700235]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005232946ea6f251c096067e54c39545407b551d28a6f251c00e993cafc2954540109c8e5ba7f251c0dea40e97c19545407bdf5394a6f251c0334d7dc5bf954540c999dcdea4f251c0c7061c53c1954540a0ec1cb9a4f251c026b330fac095454095eb127aa2f251c0f0ada305c3954540bef15aaea3f251c0598638d6c59545405232946ea6f251c096067e54c3954540",-71.7913382,43.1699926)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u NE along front, v NW; SE front v=-5.3 (main), ell extends SW (-u)
    s.walls(2.0,13.1,-5.3,5.9,0,5.8)  # main block
    s.roof_gable(2.0,13.1,-5.3,5.9,5.8,8.6,axis='u',over=0.3)
    s.walls(-10.0,2.0,-3.9,3.3,0,4.2)  # 1.5-story ell/summer kitchen
    s.roof_gable(-10.0,2.0,-3.9,3.3,4.2,6.4,axis='v',over=0.25)
    s.box(-10.0,2.0,-4.7,-3.9,2.9,3.08,mat='roof')  # SW porch roof slab

    F=((2.0,-5.3),(13.1,-5.3))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.85,1.0,2.6); s.win(F,t,0.85,3.6,5.2)
    s.win(F,0.5,1.1,0.1,2.7,'door'); s.win(F,0.5,0.85,3.6,5.2)
    for seg in (((13.1,-5.3),(13.1,5.9)),((2.0,5.9),(2.0,-5.3))):
        for t in (0.3,0.7):
            s.win(seg,t,0.8,1.0,2.6); s.win(seg,t,0.8,3.6,5.2)
        s.win(seg,0.5,0.7,6.3,7.4)
    for t in (0.15,0.38,0.62,0.85): s.win(((-10.0,-3.9),(2.0,-3.9)),t,0.8,1.0,2.5)
    s.dormer(-4.0,2.6,'N',4.8,w=1.0,h=1.3,depth=1.2)

    s.chimney(7.55,0.3,7.4,9.6,w=1.15,mat='accent')  # massive centre chimney
    for u in (-9.5,-6.5,-3.5,-0.5,1.5): s.column(u,-4.55,0.25,2.9,0.09)  # porch chamfered posts
    s.band(2.0,13.1,-5.3,5.9,0,0.6,mat='trim',off=0.05)
    s.band(2.0,13.1,-5.3,5.9,2.95,3.15,mat='trim',off=0.04)  # shingle/clapboard storey break
    s.steps(F,0.5,w=1.7,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/ridge 8.6m from 2.5-story form and photo proportion; Overture height 6.39m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
