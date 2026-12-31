#!/usr/bin/env python3
"""Record, W. C., House (146 W. 2nd St., Winnemucca).
Evidence: W. C. Record House (1874, enlarged 1879, enhanced 1886-99), 146 W 2nd St, Winnemucca. Evidence: NPS Text Description + Photos pp.1-6 viewed (1980, looking NW/N/E). Vernacular Gothic Revival two-story frame, originally 46x50 ft, 1x8 shiplap (vinyl over), double-hung 2/2 west, 1/1 south, heavy double doors frosted glass+transom, gable roof, wall dormers E/W with gingerbread vergeboard, hip knob/finial, 1879 two-story east addition lava-stone foundation, bay window east 1/1, added south front door with Tuscan porch spanning addition (four double + two half columns), front gable cutting main gable with diamond/fishscale shingles south gable, north bay colored glass, shutters, south balconet.
MATCH: Assumptive flagged: chosen dc428d15 named 'Desert Mountain Surveying' (222 m2, 14.4 m, score 25.6) nearest footprint, current office use consistent with nomination rehabilitation; 21.1x20.2 m frame extents vs 46x50 ft original+addition. Rejected Buckaroo Broadcasting a3718e03 by name. Anchor unverified.
Frame u at 7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002467"; NAME="Record, W. C., House"; GERS="dc428d15-d39a-49fe-9fc9-6389d0d765bf"
ANG=7; EAVE=6.2; TOTAL=9.8
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.28, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-117.73773386, 40.973108939999996)
FOOTPRINTS=[
 {'gersId': 'dc428d15-d39a-49fe-9fc9-6389d0d765bf', 'version': 1, 'outline': [[-117.737715, 40.9729981], [-117.7375867, 40.9730981], [-117.7376334, 40.9731323], [-117.7376421, 40.9731255], [-117.7377185, 40.9731814], [-117.737774, 40.9731381], [-117.7377867, 40.9731474], [-117.7378416, 40.9731045], [-117.7378157, 40.9730856], [-117.7378249, 40.9730784], [-117.737715, 40.9729981]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000031b1f9b8366f5dc0fa48a5338b7c4440bb9dd89e346f5dc05ea6817a8e7c4440fd5bb862356f5dc0349765998f7c4440c7e93587356f5dc0abb35a608f7c4440dec9a7c7366f5dc0aa094735917c4440b47570b0376f5dc0ecfe0cca8f7c44401ffbb4e5376f5dc0fe971018907c44403668f9cb386f5dc0938b31b08e7c44406c7e575f386f5dc0b11aa6118e7c44402bebed85386f5dc0d53840d58d7c444031b1f9b8366f5dc0fa48a5338b7c4440",-117.73773386,40.973108939999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-9,11,-10,7,0,0.65,mat='trim')  # lava-stone foundation
    s.walls(-9,1,-8,7,0.65,6.2)  # 1874 main block west
    s.roof_gable(-9,1,-8,7,6.2,9.8,axis='v',over=0.5)
    s.walls(1,11,-8,4,0.65,5.6)  # 1879 east addition
    s.roof_gable(1,11,-8,4,5.6,8.4,axis='u',over=0.5)
    s.roof_gable(3,9,-8,0,5.6,8.0,axis='v',over=0.4)  # front gable cutting main
    s.walls(1,11,-10.2,-8,0.65,3.3,sides='SW')  # Tuscan porch massing
    s.roof_shed_v(1,11,-10.2,-8,3.3,3.85,over=0.3)
    for u in (2,4.5,7,9.5): s.column(u,-9.9,0.65,3.3,0.15); s.column(u+0.32,-9.9,0.65,3.3,0.15)
    W((-9,-8),(1,-8),[0.35],1.5,0.7,3.2,'door'); W((-9,-8),(1,-8),[0.72],1.05,1.3,3.5); W((-9,-8),(1,-8),[0.35,0.72],1.05,4.3,6.0)
    W((1,-8),(11,-8),[0.25],1.25,0.7,3.15,'door'); W((1,-8),(11,-8),[0.6,0.85],1.05,1.3,3.5); W((1,-8),(11,-8),[0.3,0.6,0.85],1.05,4.1,5.5)
    W((-9,7),(-9,-8),[0.3,0.65],1.05,1.3,3.5); W((-9,7),(-9,-8),[0.3,0.65],1.05,4.3,6.0)
    s.box(10.9,11.65,-3.8,-1.2,0.65,3.9,mat='wall')  # east bay window (not a glass wall)
    s.roof_hip(10.9,11.65,-3.8,-1.2,3.9,4.45,0.35,over=0.15)
    W((11.65,-3.8),(11.65,-1.2),[0.5],1.05,1.35,3.35)
    W((11,-1.2),(11.65,-1.2),[0.5],0.5,1.35,3.35); W((11.65,-3.8),(11,-3.8),[0.5],0.5,1.35,3.35)
    W((11,-8),(11,4),[0.78],1.0,4.1,5.5)  # regular upper sash above bay
    W((-9,7),(11,7),[0.2,0.45,0.7],1.05,1.3,3.5)
    s.dormer(-9,-0.5,'W',5.1,w=1.5,h=1.7,depth=1.2); s.dormer(11,1,'E',4.6,w=1.4,h=1.6,depth=1.1)  # wall dormers (stage-5 arg fix)
    s.box(-5.2,-2.8,-8.45,-8.15,4.15,4.95,mat='trim')  # south balconet
    s.rail(((-5.2,-8.4),(-2.8,-8.4)),4.95,5.75,n=7)
    s.chimney(-1,3,8.6,10.1,0.7,mat='accent')
    s.steps(((-9,-8),(1,-8)),0.35,w=2.0,top=0.65,n=3); s.steps(((1,-10.2),(11,-10.2)),0.25,w=1.8,top=0.65,n=3)
    s.brackets(((-9.5,-8),(1.5,-8)),6.1,n=10)  # gingerbread vergeboard approx
    # stage-5: shutters, balconet brackets, vergeboard finials
    for u in (-3.55,4.55,6.85):  # flanking shutters on south sash
        s.box(u-0.85,u-0.58,-8.14,-8.02,1.3,3.5,mat='accent'); s.box(u+0.58,u+0.85,-8.14,-8.02,1.3,3.5,mat='accent')
    for u in (-5.0,-4.0,-3.0): s.box(u-0.09,u+0.09,-8.42,-8.1,3.65,4.15,mat='trim')  # balconet brackets
    s.box(-4.12,-3.88,-8.3,-8.05,8.0,8.75,mat='trim'); s.box(5.88,6.12,-8.3,-8.05,7.2,7.9,mat='trim')  # gable finials
    s.brackets(((-9.4,-8.35),(1.4,-8.35)),6.25,n=14); s.brackets(((1.4,-8.35),(11.4,-8.35)),5.65,n=12)  # gingerbread vergeboard
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 9.8 m from 1980 photo proportion (steep Gothic gables, balconet); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
