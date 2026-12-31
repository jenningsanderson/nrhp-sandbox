#!/usr/bin/env python3
"""George Evans House (5 W. Main St., Newark).
Evidence: NPS Text Sec.7 + Photos 49-50 viewed. 2.5-story brick, stone foundation, T plan, cross-
gable roof, three bays north main facade, 2/2 sash 1st+2nd floors, circular-arched windows at cross-
gable ends, raised-panel door + transom, single-bay portico fluted Doric columns/flat pilasters/deep
molded cornice/flat roof, SE 1-story porch wrought-iron balustrade, deep boxed cornice with brackets
+ molded returns, centre cross gable, 1.5-story brick kitchen wing rear with frame porch west.
MATCH: top candidate chosen, 'George Evans House', point-in-footprint, score 106.7, dist 0, 235.8
m2. Identity confident. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import sys
from pathlib import Path
REF="82002342"; NAME='George Evans House'; GERS="0c7f94bb-6282-4116-be46-2f8cf389e28f"
ANG=0; EAVE=6.9; TOTAL=10.0
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.32, 0.32, 0.35, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.75395478888889, 39.68275953333333)
FOOTPRINTS=[
 {'gersId': '0c7f94bb-6282-4116-be46-2f8cf389e28f', 'version': 2, 'outline': [[-75.7538875, 39.682728], [-75.7538893, 39.6828641], [-75.7540434, 39.6828634], [-75.7540436, 39.6827865], [-75.7540149, 39.682786], [-75.7540098, 39.682676], [-75.7539085, 39.6826761], [-75.7539086, 39.6827277], [-75.7538875, 39.682728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000003f575bb13ff052c0200890a163d743407a13e8b83ff052c0668e401768d74340f0b03f3f42f052c05451611168d743408570164042f052c03dd34b8c65d74340970cb6c741f052c055151a8865d7434044f751b241f052c0cee15aed61d743404aeb6f0940f052c063a131ee61d74340154bdb0940f052c062c90b9f63d743403f575bb13ff052c0200890a163d74340',-75.75395478888889,39.68275953333333)
T,_th=uv_transform(ANG)

def massing(s):
    # u east, v north; north facade v=11.6, rear kitchen wing to south
    s.box(-7.8,6.0,-9.4,11.8,0,0.5,mat='trim')  # stone foundation plinth
    s.walls(-7.6,5.6,3.0,11.6,0,6.9)  # main block
    s.roof_gable(-7.6,5.6,3.0,11.6,6.9,9.7,axis="u",over=0.55)  # deep boxed cornice overhang
    s.walls(-3.4,1.4,8.0,11.7,6.9,7.6)  # centre cross-gable cheek block on north facade
    s.roof_gable(-3.4,1.4,7.6,11.7,7.6,10.0,axis="v",over=0.4)
    s.walls(-4.7,4.0,-9.2,3.0,0,4.6)  # 1.5-story brick kitchen wing rear
    s.roof_gable(-4.7,4.0,-9.2,3.0,4.6,7.2,axis="v",over=0.45)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    for u in (-5.4,3.4):  # north facade outer bays, 2/2 sash both floors (shutters in refine)
        W(((u,11.6),(u+0.9,11.6)),[0.5],1.0,1.1,3.3); W(((u,11.6),(u+0.9,11.6)),[0.5],1.0,4.3,6.4)
    W(((-1.45,11.6),(-0.55,11.6)),[0.5],1.0,4.3,6.4)  # centre bay upper
    s.win(((-1.6,11.6),(-0.4,11.6)),0.5,1.2,0.5,3.4,"door")  # raised-panel door + transom
    s.win(((-1.5,11.72),(-0.5,11.72)),0.5,0.75,7.9,9.2,"arch")  # circular-arched cross-gable window
    for v in (5.2,8.6):  # east + west sides main block
        for h0,h1 in ((1.1,3.3),(4.3,6.4)):
            W(((5.6,v),(5.6,v+0.9)),[0.5],1.0,h0,h1); W(((-7.6,v),(-7.6,v+0.9)),[0.5],1.0,h0,h1)
    s.win(((5.6,6.8),(5.6,7.7)),0.5,0.75,7.3,8.7,"arch"); s.win(((-7.6,6.8),(-7.6,7.7)),0.5,0.75,7.3,8.7,"arch")  # gable-end round-arch
    for v in (-7.0,-3.5,0.5):  # kitchen wing sides
        W(((4.0,v),(4.0,v+0.9)),[0.5],0.95,1.0,3.0); W(((-4.7,v),(-4.7,v+0.9)),[0.5],0.95,1.0,3.0)
    W(((-2.5,-9.2),(-1.6,-9.2)),[0.5],0.95,1.0,3.0); W(((1.5,-9.2),(2.4,-9.2)),[0.5],0.95,1.0,3.0)
def refine(s):
    # single-bay north portico: flat roof, deep cornice, fluted Doric columns (text/Photo 49)
    s.box(-3.2,1.2,11.6,13.9,3.75,4.15,mat='trim')
    for u in (-2.9,0.9): s.column(u,13.55,0.5,3.75,0.16)
    s.steps(((-1.6,11.6),(-0.4,11.6)),0.5,w=2.0,top=0.55,n=3)
    # SE 1-story porch with iron balustrade (footprint notch east of kitchen wing)
    s.box(4.0,5.9,-3.5,3.0,0,0.45,mat='trim'); s.roof_shed_u(4.0,6.0,-3.5,3.0,3.5,3.0,over=0.12)
    for v in (-3.2,0.0,2.7): s.column(5.75,v,0.45,3.05,0.07)
    s.rail(((5.8,-3.4),(5.8,2.9)),0.5,1.4,n=10)
    # frame porch west of kitchen wing
    s.roof_shed_u(-6.5,-4.7,-6.0,0.5,3.0,3.45,over=0.12)
    for v in (-5.7,0.2): s.column(-6.3,v,0.45,3.0,0.08)
    s.band(-7.6,5.6,3.0,11.6,6.55,6.9,mat='trim',off=0.12)  # boxed cornice
    s.brackets(((-7.6,11.75),(5.6,11.75)),6.55,n=11)  # cornice brackets, north
    for u in (-5.4,3.4):  # shutters, north outer bays (Photo 49)
        for h0,h1 in ((1.1,3.3),(4.3,6.4)):
            s.box(u-0.42,u-0.06,11.6,11.72,h0,h1,mat='accent'); s.box(u+0.96,u+1.32,11.6,11.72,h0,h1,mat='accent')
    s.chimney(-6.4,7.3,8.2,10.8,w=0.95); s.chimney(4.4,7.3,8.2,10.8,w=0.95); s.chimney(-0.3,-7.5,6.0,8.4,w=0.8)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.9 m (2.5 stories), cross-gable ridge 10.0 m from Photos 49-50; Overture height 4.29 m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
