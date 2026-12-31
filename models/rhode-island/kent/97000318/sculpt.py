#!/usr/bin/env python3
"""District Four School (97000318), Warwick, Kent County, RI.
Evidence: District Four School 1886: 2.5-story wood Late Victorian rectangular, gable-on-hip roof, grouped 1/1 sash 15-light transoms sets of three E/W, shingled/fishscale gables, east gable inscription District No.4 1886 (plain band, no text), brick foundation/chimney, asbestos shingles over clapboard, broad eaves molded cornice asphalt roof, primary entrances N/S angled corners double-leaf doors flat-roof porches square posts, secondary doors shed covers brackets, rear west vestibule, south fire escape. Photo ph-01 SE: east grouped windows, south entrance porch + fire escape, gable-on-hip.
Match: Chosen 3528557f score29.8 dist10.2m area191.4 rectangle 20.0x9.6m N-S, east long facade. Nearest <=25m assumptive flagged; angled pavilion corners absent in rectangle. Rejected 5f5071f1 (245.4m2 N = Fire Company No.4 at 1501 W Shore, 20ft N per text), 66b3b7c2 (482.8m2 N merged). Identity: assumptive, dimension/neighbour-convergent.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="97000318"; NAME="District Four School"; GERS="3528557f-7425-4010-82c9-b089c358b68a"
ANG=-4; EAVE=7.6; TOTAL=11.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.4, 0.24, 0.2]; TEXTURE="clapboard"
ANCHOR=(-71.38368180, 41.70674310)
FOOTPRINTS=[
 {'gersId': '3528557f-7425-4010-82c9-b089c358b68a', 'version': 2, 'outline': [[-71.3836329, 41.7066494], [-71.3836152, 41.7068305], [-71.3837307, 41.7068368], [-71.3837484, 41.7066557], [-71.3836329, 41.7066494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dbca01718dd851c0785ecf7c73da4440e78fc4268dd851c05da8fc6b79da444028be350b8fd851c0fdcdd5a079da44401cf972558fd851c01884a8b173da4440dbca01718dd851c0785ecf7c73da4440",-71.38368180,41.70674310)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: rectangular block, gable-on-hip roof, end gablets
    s.walls(-4.8,4.8,-10.0,10.0,0,7.6); s.roof_hip(-4.8,4.8,-10.0,10.0,7.6,10.4,4.2)
    # stage-5 fishscale-shingle gablets distinguished by dark shingle material
    s.walls(-2.6,2.6,-10.0,-8.2,7.6,9.3,mat="roof"); s.roof_gable(-2.6,2.6,-10.0,-8.2,9.3,11.2,axis="v",gable="roof")
    s.walls(-2.6,2.6,8.2,10.0,7.6,9.3,mat="roof"); s.roof_gable(-2.6,2.6,8.2,10.0,9.3,11.2,axis="v",gable="roof")
    s.walls(3.4,4.8,-2.8,2.8,7.6,9.2,mat="roof"); s.roof_gable(3.4,4.8,-2.8,2.8,9.2,10.8,axis="u",gable="roof")
    s.walls(-6.2,-4.8,-1.4,1.4,0,3.2); s.box(-6.35,-4.7,-1.55,1.55,3.2,3.5,mat="roof")
    # STAGE2
    for vc in (-5.6,5.6):
        for dv in (-1.35,0,1.35):
            v=vc+dv
            for seg in [((4.8,-10.0),(4.8,10.0)),((-4.8,10.0),(-4.8,-10.0))]:
                s.win(seg,(v+10.0)/20.0,1.05,1.3,3.5,mat="roof"); s.win(seg,(v+10.0)/20.0,1.05,3.55,3.95,mat="roof")  # 15-light transom
                s.win(seg,(v+10.0)/20.0,1.05,4.7,6.7,mat="roof"); s.win(seg,(v+10.0)/20.0,1.05,6.75,7.15,mat="roof")
    # stage-5 angled-corner entrance pavilions (SE south, NW north), no centre overlap
    s.prism([(1.6,-10.0),(4.8,-10.0),(4.8,-8.6),(3.9,-11.2),(2.4,-11.2)],0,3.4,mat="wall",cap="roof")
    s.prism([(-1.6,10.0),(-4.8,10.0),(-4.8,8.6),(-3.9,11.2),(-2.4,11.2)],0,3.4,mat="wall",cap="roof")
    s.win(((2.4,-11.2),(3.9,-11.2)),0.5,1.4,0.45,3.0,"door",mat="roof")
    s.win(((-3.9,11.2),(-2.4,11.2)),0.5,1.4,0.45,3.0,"door",mat="roof")
    s.win(((4.8,-8.6),(3.9,-11.2)),0.5,0.8,1.2,2.9,mat="roof"); s.win(((-4.8,8.6),(-3.9,11.2)),0.5,0.8,1.2,2.9,mat="roof")
    s.steps(((2.4,-11.2),(3.9,-11.2)),0.5,w=1.9,top=0.45,n=3); s.steps(((-3.9,11.2),(-2.4,11.2)),0.5,w=1.9,top=0.45,n=3)
    for (v,us) in [(-10.0,(-2.8,)),(10.0,(2.8,))]:
        for u in us: s.win(((-4.8,v),(4.8,v)),(u+4.8)/9.6,0.95,1.3,3.7,mat="roof")
        for u in (-2.8,0,2.8): s.win(((-4.8,v),(4.8,v)),(u+4.8)/9.6,0.95,4.7,7.0,mat="roof")
    s.win(((4.8,-2.8),(4.8,2.8)),0.5,2.6,8.0,9.0,mat="roof")
    s.chimney(0,0,9.6,12.0,w=0.95,mat="accent")
    # stage-5 south fire escape: landing + rails + stair (below in append)
    # STAGE3
    s.band(-4.8,4.8,-10.0,10.0,7.28,7.62,mat="trim",off=0.11); s.band(-4.8,4.8,-10.0,10.0,0,0.55,mat="accent",off=0.08)
    s.box(4.75,4.95,-1.5,1.5,9.05,9.35,mat="trim")
    # stage-5 secondary shed doors, basement hoppers, east bulkhead, fire escape
    s.win(((-4.8,10.0),(-4.8,-10.0)),0.125,1.0,0.45,2.8,"door",mat="roof")
    s.box(-5.6,-4.7,-8.2,-6.8,3.0,3.2,mat="roof"); s.brackets(((-4.8,-8.2),(-4.8,-6.8)),3.0,n=3)
    s.win(((4.8,-10.0),(4.8,10.0)),0.875,1.0,0.45,2.8,"door",mat="roof")
    s.box(4.7,5.6,6.8,8.2,3.0,3.2,mat="roof"); s.brackets(((4.8,6.8),(4.8,8.2)),3.0,n=3)
    for v in (-7.0,0.0,7.0):
        s.win(((4.8,-10.0),(4.8,10.0)),(v+10.0)/20.0,0.9,0.62,1.05,mat="roof")
        s.win(((-4.8,10.0),(-4.8,-10.0)),(v+10.0)/20.0,0.9,0.62,1.05,mat="roof")
    s.box(4.8,6.0,-1.2,1.2,0,1.1,mat="wall"); s.box(4.7,6.1,-1.3,1.3,1.1,1.3,mat="roof")  # east bulkhead
    s.box(-4.4,-2.4,-11.3,-10.1,4.35,4.55,mat="roof")  # fire-escape landing, south
    s.rail(((-4.4,-11.25),(-2.4,-11.25)),4.55,5.45,n=7); s.rail(((-4.4,-11.25),(-4.4,-10.15)),4.55,5.45,n=4)
    for i in range(9):  # stair descending east along south elevation
        h=4.2-i*0.47; s.box(-2.4+i*0.42,-1.98+i*0.42,-11.2,-10.4,h-0.15,h,mat="roof")
        s.box(-2.25+i*0.42,-2.15+i*0.42,-11.28,-11.18,h,h+0.9,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/gable top 11.2m 2.5-story school photo; Overture h4.0 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
