#!/usr/bin/env python3
"""Henniker Town Hall (81000074), Depot Hill Rd., Henniker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1786-87 meetinghouse/town hall: 2-storey flank-gabled 7-bay (later 5 paired-bay) wood-frame clapboard rectangle E-W, 1.5-storey enclosed porches at east/west ends; 1887 Queen Anne modernisation: entrance moved to east porch (gabled profile on main axis, reproduction round-headed pulpit window over doors, 1/1 sash in stepped-back stair extensions), west porch hipped, north/south walls five panels of paired narrow 1/1 sash linked under hood-moulds with shingled spandrels, dentilled/box cornices with returns, two stove chimneys near west wall. Photo 1 (east+south) viewed.
MATCH: confident reassignment: REJECTED top candidate ebb1082a 628m2 'Center for Educational Innovation' at 14.3m by name/size (modern campus block); chosen named 'Henniker Town Hall' 280m2 23.2x12.8m, score 25.0, dist 47.7m, exact name + meetinghouse rectangle scale converge (25-50m with name convergence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000074"; NAME="Henniker Town Hall"; GERS="f1b23fea-bfc3-4aa2-b794-fe15dcdba03c"
ANG=0; EAVE=7.0; TOTAL=10.4
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.5, 0.44, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-71.82202075000001, 43.175305825)
FOOTPRINTS=[
 {'gersId': 'f1b23fea-bfc3-4aa2-b794-fe15dcdba03c', 'version': 2, 'outline': [[-71.8218773, 43.1753589], [-71.8221605, 43.1753638], [-71.8221642, 43.1752528], [-71.821881, 43.1752478], [-71.8218773, 43.1753589]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c9343fa399f451c0014812297296454008e412479ef451c07ef32c52729645404abc97569ef451c027440aaf6e9645400b0dc4b299f451c015d918856e964540c9343fa399f451c00148122972964540",-71.82202075000001,43.175305825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-8.5,7.5,-6.2,6.2,0,7.0)  # main meetinghouse block
    s.roof_gable(-8.5,7.5,-6.2,6.2,7.0,10.4,axis='u',over=0.45)
    s.walls(7.5,11.5,-3.6,3.6,0,5.2)  # east entrance porch
    s.roof_gable(7.5,11.5,-3.6,3.6,5.2,8.0,axis='u',over=0.35)
    s.walls(7.5,10.6,-6.0,-3.6,0,4.2); s.walls(7.5,10.6,3.6,6.0,0,4.2)  # stair extensions
    s.roof_shed_v(7.5,10.6,-6.0,-3.6,5.0,4.2,over=0.25); s.roof_shed_v(7.5,10.6,3.6,6.0,4.2,5.0,over=0.25)
    s.walls(-11.5,-8.5,-4.4,4.4,0,5.0)  # west porch
    s.roof_hip(-11.5,-8.5,-4.4,4.4,5.0,7.0,1.4,over=0.35)
    # stage2 openings
    S=((7.5,-6.2),(-8.5,-6.2)); N=((-8.5,6.2),(7.5,6.2))
    for u in (-6.4,-3.2,0,3.2,6.0):
        for du in (-0.42,0.42):
            s.win(S,(7.5-(u+du))/16,0.62,1.15,3.55); s.win(S,(7.5-(u+du))/16,0.62,4.35,6.65)
            s.win(N,((u+du)+8.5)/16,0.62,1.15,3.55); s.win(N,((u+du)+8.5)/16,0.62,4.35,6.65)
    E=((11.5,-3.6),(11.5,3.6))
    s.win(E,0.5,1.8,0.3,3.0,'door')
    s.win(E,0.5,1.25,4.35,6.9,'arch')  # reproduction pulpit window
    for v in (-4.8,4.8): s.win(((10.6,v-1.2),(10.6,v+1.2)),0.5,0.7,1.6,3.4)
    s.win(((-11.5,4.4),(-11.5,-4.4)),0.5,1.1,0.3,2.8,'door')
    # stage3 refinement
    for u in (-6.4,-3.2,0,3.2,6.0):  # shingled spandrels + hood moulds, south
        s.box(u-0.95,u+0.95,-6.38,-6.2,3.55,4.35,mat='accent'); s.box(u-1.05,u+1.05,-6.42,-6.2,6.65,6.88,mat='trim')
        s.box(u-0.95,u+0.95,6.2,6.38,3.55,4.35,mat='accent')
    s.band(-8.5,7.5,-6.2,6.2,6.6,7.0,mat='trim',off=0.12)  # box cornice
    s.band(-8.5,7.5,-6.2,6.2,0,0.6,mat='accent',off=0.07)  # hewn-stone underpinning read
    s.chimney(-6.8,-2.6,8.7,11.2,w=0.75,mat='accent'); s.chimney(-6.8,2.6,8.7,11.2,w=0.75,mat='accent')
    s.steps(E,0.5,w=2.8,top=0.3,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.4m: two storeys + steep flank gable from Photo 1; Overture height 5.37m is ML underestimate, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
