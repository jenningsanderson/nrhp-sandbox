#!/usr/bin/env python3
"""Stein, L. L., House (83004225), 1001 10th St., Woodward.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1918 three-story brick neo-classical mansion (22 rooms, basement, fourth-floor ballroom), hip roof center gables, green mission-style tile shingles, single interior corbelled chimney behind north gable, Palladian window each gable, front eight white Ionic columns in pairs supporting roof extending to two-story porch, entablature surrounds house at roofline, front four sash windows (two/story) + single first / double second doors with sidelights opening to balcony over entry, flat brick arches first-floor windows, south six windows, north five sash + three stained-glass casements + basement windows, rear porch addition. Photo 1 viewed.
MATCH: score 35.1, dist 4.9m, margin 17.9; 14.7x22.0m L footprint = main block north + rear/south leg, modelled as such; front east to 10th St inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004225"; NAME='Stein, L. L., House'; GERS="4ccb2ce9-f1d9-4aac-a9e7-f9ed89da3470"
ANG=0; EAVE=8.9; TOTAL=12.8
WALL=[0.48, 0.26, 0.21, 1]; ROOF=[0.3, 0.42, 0.36, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-99.39345160,36.43685518)
FOOTPRINTS=[
 {'gersId': '4ccb2ce9-f1d9-4aac-a9e7-f9ed89da3470', 'version': 4, 'outline': [[-99.3933668, 36.4369626], [-99.3935261, 36.4369652], [-99.3935311, 36.4367675], [-99.3934587, 36.4367664], [-99.3934569, 36.4368354], [-99.39337, 36.436834], [-99.3933668, 36.4369626]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004255f1eb2cd958c09e49f663ee374240d66718882fd958c0bcbec579ee3742405f1d119d2fd958c0543a58ffe7374240e834666d2ed958c0effe1df6e7374240ad78d9652ed958c0175eee38ea374240904e5df92cd958c0f3e32f2dea3742404255f1eb2cd958c09e49f663ee374240",-99.39345160,36.43685518)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-6.8,4.9,-2.3,12.2,0,8.9)
    s.roof_hip(-6.8,7.6,-2.3,12.2,8.9,12.3,3.6,over=0.45)
    s.walls(-7.1,-0.5,-9.8,-2.3,0,4.6); s.roof_hip(-7.1,-0.5,-9.8,-2.3,4.6,6.2,2.0,over=0.35)
    # openings/features
    for t in (0.22,0.78):  # stage5: front four sash (two/story), enlarged behind columns
        s.win(((4.9,-2.3),(4.9,12.2)),t,1.65,1.4,4.25,'arch'); s.win(((4.9,-2.3),(4.9,12.2)),t,1.65,5.3,8.1)
    s.win(((4.9,-2.3),(4.9,12.2)),0.5,1.9,0.65,4.0,'door'); s.win(((4.9,-2.3),(4.9,12.2)),0.5,1.9,4.85,8.0,'door')
    for t in (0.415,0.585):  # sidelights both floors
        s.win(((4.9,-2.3),(4.9,12.2)),t,0.55,1.0,3.9); s.win(((4.9,-2.3),(4.9,12.2)),t,0.55,5.15,7.9)
    for t in (0.12,0.31,0.5,0.69,0.88):  # north five sash
        s.win(((-6.8,12.2),(4.9,12.2)),t,1.1,1.5,4.0); s.win(((-6.8,12.2),(4.9,12.2)),t,1.1,5.4,7.9)
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-6.8,12.2),(-6.8,-2.3)),t,1.1,1.5,4.0); s.win(((-6.8,12.2),(-6.8,-2.3)),t,1.1,5.4,7.9)
    for t in (0.62,0.8,0.95): s.win(((4.9,-2.3),(-6.8,-2.3)),t,1.1,1.5,4.0); s.win(((4.9,-2.3),(-6.8,-2.3)),t,1.1,5.4,7.9)  # south windows east of rear leg
    for t in (0.25,0.55,0.85):  # rear L leg no longer blank
        s.win(((-0.5,-9.8),(-7.1,-9.8)),t,1.05,1.35,3.7); s.win(((-7.1,-2.3),(-7.1,-9.8)),t,1.05,1.35,3.7)
    s.win(((-0.5,-2.3),(-0.5,-9.8)),0.5,1.15,0.25,3.3,'door')
    # materials/refinement
    s.band(-6.8,7.6,-2.3,12.2,8.35,8.95,mat='trim',off=0.15)
    for vc in (-1.35,2.85,7.05,11.25):  # stage5: eight Ionic columns in four regular pairs
        for dv in (-0.48,0.48): s.column(7.2,vc+dv,0.65,8.3,0.34)
    s.box(4.85,7.65,-2.35,12.25,8.3,8.8,mat='trim')  # entablature / porch roofline
    s.box(4.9,7.6,-2.3,12.2,0.35,0.65,mat='trim')
    s.box(4.9,6.75,3.3,6.6,4.5,4.8,mat='trim')  # balcony over entry
    s.rail(((6.7,3.35),(6.7,6.55)),4.8,5.7,n=7); s.rail(((4.95,3.35),(6.7,3.35)),4.8,5.7,n=4); s.rail(((6.7,6.55),(4.95,6.55)),4.8,5.7,n=4)
    s.dormer(6.25,4.95,'E',9.15,w=3.1,h=2.45,depth=1.9)  # Palladian gable dormer, enlarged
    s.win(((6.25,3.4),(6.25,6.5)),0.5,1.35,9.55,11.35,'arch')
    for t in (0.16,0.84): s.win(((6.25,3.4),(6.25,6.5)),t,0.6,9.7,11.0)
    s.chimney(-1.0,10.6,10.6,12.9,0.8)
    s.steps(((4.9,-2.3),(4.9,12.2)),0.5,w=2.4,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.9m/total 12.8m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
