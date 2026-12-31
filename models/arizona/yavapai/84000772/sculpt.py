#!/usr/bin/env python3
"""Hill, Samuel, Hardware Company Warehouse (84000772), 232 N. McCormick St., Prescott.
Evidence: Samuel Hill Hardware warehouse, 1-story brick, partial basement, pitched metal roof, stepped parapets at gable ends, E-W longitudinal, plastered south/west walls, granite foundation, open eaves, 6 skylights (3/slope), west central freight opening 9x9.3ft + sash window + post-1924 brick chimney, south freight doors incl 18ft segmental-arch opening, east painted logo, north 3 segmental-arch basement doors. Text + plan photo viewed; exterior photo pages are plans/captions.
MATCH: score39.7 dist0.3m margin37.6, 631m2. identity confident: score39.7 dist0.3m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.4deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="84000772"; NAME="Hill, Samuel, Hardware Company Warehouse"; GERS="b3da945d-67cf-450d-900b-051f5048cffc"
ANG=-0.4; EAVE=5.2; TOTAL=8.6
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.22, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-112.47192736,34.5456437)
FOOTPRINTS=[{'gersId': 'b3da945d-67cf-450d-900b-051f5048cffc', 'version': 2, 'outline': [[-112.471769, 34.5457059], [-112.4721635, 34.5457083], [-112.4721649, 34.5455504], [-112.4717704, 34.545548], [-112.471769, 34.5457059]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000010919a76311e5cc0fcdde0b0d94541405ab741ed371e5cc0f0d302c5d94541406cf420f3371e5cc0ed287398d445414022ce797c311e5cc0f8325184d445414010919a76311e5cc0fcdde0b0d9454140",-112.47192736,34.5456437)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: brick-red walls with plastered south/west elevations overlaid,
    # granite foundation, skylights flush in roof slopes (3 per slope).
    s.walls(-21.7,14.5,-10.5,7.0,0,EAVE); s.roof_gable(-21.7,14.5,-10.5,7.0,EAVE,8.6,axis='u',over=0.4)
    s.band(-21.7,14.5,-10.5,7.0,0,0.75,mat='trim',off=0.09)  # granite foundation
    s.seg((14.5,-10.5),(-21.7,-10.5),0.75,EAVE,mat='trim',off=0.03)   # plastered south
    s.seg((-21.7,7.0),(-21.7,-10.5),0.75,EAVE,mat='trim',off=0.03)    # plastered west
    s.box(-21.9,14.7,-2.05,-1.45,8.5,8.75,mat='accent')               # ridge cap
    Wd=((-21.7,7.0),(-21.7,-10.5)); S=((14.5,-10.5),(-21.7,-10.5)); N=((-21.7,7.0),(14.5,7.0)); E=((14.5,-10.5),(14.5,7.0))
    W_(Wd,0.5,2.8,0.2,3.0,'door'); W_(Wd,0.82,1.0,1.2,3.0)
    W_(S,0.78,1.0,1.2,3.0); W_(S,0.62,3.2,0.2,3.0,'door'); W_(S,0.28,5.4,0.2,3.0,'arch')
    for t in (0.25,0.5,0.75): W_(N,t,1.8,0.15,2.4,'arch')
    W_(E,0.5,1.1,1.2,3.0)
    # stepped gable parapets with pale caps
    for u in (-21.95,14.75):
     s.box(u-0.25,u+0.25,-10.7,7.2,5.2,6.0,mat='wall'); s.box(u-0.25,u+0.25,-7.5,4.0,6.0,7.0,mat='wall'); s.box(u-0.25,u+0.25,-4.2,0.7,7.0,8.2,mat='wall')
     s.box(u-0.3,u+0.3,-10.75,7.25,5.95,6.12,mat='trim'); s.box(u-0.3,u+0.3,-4.25,0.75,8.15,8.32,mat='trim')
    # flush skylights: sloped quads following each roof pitch, framed
    def sky(u,v0,v1):
        def h(v): return 8.6-abs(v+1.75)*(3.4/8.75)+0.06
        s.B.roof_quad('accent',(T(u-1.15,v0),h(v0)),(T(u+1.15,v0),h(v0)),(T(u+1.15,v1),h(v1)),(T(u-1.15,v1),h(v1)))
        s.B.roof_quad('trim',(T(u-0.06,v0),h(v0)+0.02),(T(u+0.06,v0),h(v0)+0.02),(T(u+0.06,v1),h(v1)+0.02),(T(u-0.06,v1),h(v1)+0.02))
    for u in (-14.0,-3.6,6.8):
        sky(u,-6.6,-4.1); sky(u,0.6,3.1)
    s.chimney(-21.2,-8.8,4.2,7.6,0.85,mat='wall')
    s.box(14.55,14.8,-5.5,2.0,2.8,4.2,mat='trim')  # east painted-logo band, lettering not modelled
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
