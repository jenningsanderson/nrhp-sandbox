#!/usr/bin/env python3
"""Rhode Island State Airport Terminal (83000175), Warwick, Kent County, RI.
Evidence: 1932-33 Jackson Robertson & Adams, stucco masonry flat-roofed rectilinear blocks symmetrically arranged: 2-story central block truncated front corners breaking forward/rising above 1-story central mass flanked by slightly shorter 1-story wings; control tower semi-hexagonal end facing airfield south behind 2-story block rising slightly above; tubular steel roof railings, blue-green stringcourse bands vs cream stucco, main entrance 2-story stepped archivolt bands flanking recessed doorway, band of windows at top, stepped parapet, recessed vertical panels tying 1st/2nd windows, untrimmed punched metal sash. Photo ph-1 facing SE: entrance block left, wings right, railings, lettering band (plain band modelled).
Match: Chosen 03104e4b score 24.1 dist 15.9m area 262.7m2, nearest footprint <=25m; 26.7m E-W outline with north central protrusion converging with symmetrical wings + forward central block, boundary 140ft wide in text. Rejected de2be926 (0, 40.3m, 744.7m2 hangar-scale W), afd55df8/1d1f1578/ba8179e1 (0, 63-106m, 975-1134m2 airport buildings). Assumptive nearest, identity provisional; south tower absent from footprint, modelled projecting south.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000175"; NAME="Rhode Island State Airport Terminal"; GERS="03104e4b-5ae9-41a5-b630-06e30c16586f"
ANG=2; EAVE=8.2; TOTAL=9.4
WALL=[0.92, 0.88, 0.78]; ROOF=[0.38, 0.37, 0.35]; ACCENT=[0.1, 0.32, 0.36]; TEXTURE="stucco"
ANCHOR=(-71.42846005, 41.73213037)
FOOTPRINTS=[
 {'gersId': '03104e4b-5ae9-41a5-b630-06e30c16586f', 'version': 1, 'outline': [[-71.428301, 41.7321403], [-71.4283642, 41.7321385], [-71.4283664, 41.7321815], [-71.4285586, 41.732176], [-71.4285564, 41.732133], [-71.4286197, 41.7321312], [-71.4286164, 41.7320667], [-71.4282977, 41.7320758], [-71.428301, 41.7321403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000006f6984869db51c0b44afac5b6dd4440be71ad516adb51c03dd2e0b6b6dd444023ade75a6adb51c03d9e961fb8dd4440dada0c816ddb51c0437573f1b7dd4440759fd2776ddb51c043a9bd88b6dd4440f77a52816edb51c0cc30a479b6dd4440df217b736edb51c0cd7e935cb4dd4440ee9cc13a69db51c0b598e9a8b4dd444006f6984869db51c0b44afac5b6dd4440",-71.42846005,41.73213037)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    win=lambda *a,**k: s.win(*a,mat="roof",**k)  # dark sash; accent = brick/stone/teal
    # stage-1 massing: 1-story wings, central mass, 2-story truncated-corner block N, tower S
    s.walls(-13.3,13.3,-6.6,0.6,0,4.2); s.box(-13.5,13.5,-6.8,0.8,4.2,4.55,mat="wall")
    s.walls(-8,8,-6.6,5.4,0,4.6); s.box(-8.2,8.2,-6.8,5.6,4.6,4.9,mat="wall")
    s.prism([(-5.2,5.4),(5.2,5.4),(6.6,3.8),(6.6,-2.2),(-6.6,-2.2),(-6.6,3.8)],4.6,8.2,mat="wall",cap="roof")
    s.prism([(-2.8,-6.2),(2.8,-6.2),(2.8,-7.8),(1.4,-8.7),(-1.4,-8.7),(-2.8,-7.8)],0,9.2,mat="wall",cap="roof")  # semi-hex tower, reduced projection (absent from footprint)
    win(((-5.2,5.4),(5.2,5.4)),0.5,1.7,0.15,3.1,"door")
    win(((-5.2,5.4),(5.2,5.4)),0.5,3.6,6.7,7.8)
    for u in (-3.6,3.6):
        win(((-5.2,5.4),(5.2,5.4)),(u+5.2)/10.4,1.0,1.0,3.4); win(((-5.2,5.4),(5.2,5.4)),(u+5.2)/10.4,1.0,5.2,7.4)
    for u in (-12.6,-11.0,-9.3,9.3,11.0,12.6):  # 3 bays per wing
        win(((-13.3,0.6),(13.3,0.6)),(u+13.3)/26.6,1.05,1.0,3.5)
    for u in (-11,-7,-3.5,3.5,7,11):
        win(((13.3,-6.6),(-13.3,-6.6)),(u+13.3)/26.6,1.15,1.0,3.5)
    for u in (-1.8,0,1.8):
        win(((-2.8,-8.7),(2.8,-8.7)),(u+2.8)/5.6,1.0,6.4,8.7)
    s.rail(((-13.2,0.55),(13.2,0.55)),4.55,5.45,n=19); s.rail(((-6.4,5.25),(6.4,5.25)),8.2,9.05,n=11)
    s.rail(((-2.6,-8.5),(2.6,-8.5)),9.2,10.0,n=7)
    s.band(-13.3,13.3,-6.6,0.6,3.75,4.05,mat="accent",off=0.08)  # blue-green stringcourse
    s.band(-8,8,-6.6,5.4,0.55,0.85,mat="accent",off=0.08)
    for u in (-2.3,2.3):
        s.box(u-0.42,u+0.42,5.36,5.66,0,8.2,mat="accent")  # stepped archivolt bands, strengthened
        s.box(u-0.68,u+0.68,5.36,5.6,7.8,8.55,mat="accent")
    for u in (-3.15,3.15): s.box(u-0.18,u+0.18,5.36,5.56,0,7.8,mat="accent")  # outer archivolt step
    s.box(-2.9,2.9,5.36,5.62,8.5,9.0,mat="accent")  # parapet border
    s.box(-2.6,2.6,5.4,5.64,8.62,8.9,mat="wall")  # lettering band (plain, no text)
    s.box(-1.6,1.6,5.36,5.6,9.0,9.35,mat="wall")  # stepped parapet tier
    for u in (-12.6,-11.0,-9.3,9.3,11.0,12.6):  # recessed vertical panels tying wing windows
        s.box(u-0.72,u-0.56,0.58,0.74,0.7,3.85,mat="accent"); s.box(u+0.56,u+0.72,0.58,0.74,0.7,3.85,mat="accent")
        s.box(u-0.72,u+0.72,0.58,0.74,3.7,3.85,mat="accent")
    for u in (-3.6,3.6):  # central-block vertical panels 1st/2nd story
        s.box(u-0.72,u-0.56,5.38,5.54,0.8,7.6,mat="accent"); s.box(u+0.56,u+0.72,5.38,5.54,0.8,7.6,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wing eave 4.2m, central eave 8.2m, tower top 9.4m from 1/2 stories + photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
