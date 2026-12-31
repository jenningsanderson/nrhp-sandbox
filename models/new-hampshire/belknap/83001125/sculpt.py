#!/usr/bin/env python3
"""Centre Congregational Church (83001125), Province Rd., Gilmanton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
Late Federal wooden church: 1-story gable main block auditorium, 2-story pedimented entry pavilion south narrower, 2-stage square belfry above pavilion, convex metal tower roof; granite foundation, clapboard/flush-board south front, box cornice/frieze; large semicircular-arch 20/20 windows fanlights, 4 each east/west side, 2 rear + semielliptical gable louver; south double doors columns/entablature, arched window each side, swag panel above; belfry arched louvers pilasters. Photo 1 south/east viewed.
MATCH: ASSUMPTIVE identity_held: nearest candidate c7d8f96e score30 dist22.9m area381.8m2 named Gilmanton Community Church class church on Province Rd; academy footprint south rejected (that is 83001127).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 19deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001125"; NAME="Centre Congregational Church"; GERS="c7d8f96e-0016-4504-a36b-d9001f7b0fe6"
ANG=19; EAVE=6.0; TOTAL=15.55
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.3, 0.32, 0.34, 1]; ACCENT=[0.16, 0.2, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-71.413947725, 43.4255041375)
FOOTPRINTS=[{'gersId': 'c7d8f96e-0016-4504-a36b-d9001f7b0fe6', 'version': 2, 'outline': [[-71.4139174, 43.4256651], [-71.4141175, 43.4256143], [-71.4140335, 43.4254398], [-71.4139869, 43.4254517], [-71.4139732, 43.4254232], [-71.4138505, 43.4254544], [-71.4138668, 43.4254884], [-71.413836, 43.4254962], [-71.4139174, 43.4256651]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b40f689f7dda51c038c6a9317cb64540e2ccafe680da51c0df9a85877ab64540b37c5d867fda51c059b5b5cf74b645403c1ee9c27eda51c089c3883375b64540e9da72897eda51c0d67a754474b64540babbce867cda51c03bf82e4a75b645409cb92ccb7cda51c0e769656776b64540147afd497cda51c040c9d3a876b64540b40f689f7dda51c038c6a9317cb64540",-71.413947725,43.4255041375)
T,_th=uv_transform(ANG)

def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',cap=False):
    a=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4): s.B.roof_quad(mat,(s.T(*a[k]),h0),(s.T(*a[(k+1)%4]),h0),(s.T(*b[(k+1)%4]),h1),(s.T(*b[k]),h1))
    if cap: s.box(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.08,h1,mat=mat)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: slimmed to nomination church inside (assumptive) footprint, not filling it
    s.walls(-7.6,7.0,-4.5,14.6,0,6.0)
    s.roof_gable(-7.6,7.0,-4.5,14.6,6.0,10.0,axis='v',over=0.35)
    s.walls(-4.2,4.9,-7.8,-4.5,0,7.2)
    s.roof_gable(-4.2,4.9,-7.8,-4.5,7.2,9.5,axis='v',over=0.3)
    s.walls(-2.2,2.8,-7.2,-3.2,8.6,11.2)
    for t in (0.18,0.4,0.62,0.84):
        s.win(((-7.6,-4.5),(-7.6,14.6)),t,1.35,1.5,5.2,'arch')
        s.win(((7.0,-4.5),(7.0,14.6)),t,1.35,1.5,5.2,'arch')
    for t in (0.3,0.7): s.win(((-7.6,14.6),(7.0,14.6)),t,1.35,1.5,5.2,'arch')
    s.win(((-7.6,14.6),(7.0,14.6)),0.5,1.7,6.6,8.6,'arch')  # semielliptical rear gable louver (approx)
    s.win(((-4.2,-7.8),(4.9,-7.8)),0.5,1.9,0.4,3.6,'door')
    for t in (0.18,0.82): s.win(((-4.2,-7.8),(4.9,-7.8)),t,1.3,1.4,5.0,'arch')
    # swag panel above entry + pilasters (stage5 detail)
    s.box(-1.5,2.2,-7.95,-7.78,5.35,6.15,mat='trim')
    s.win(((-4.2,-7.8),(4.9,-7.8)),0.5,1.5,5.45,6.05,'disc')
    for u in (-3.9,4.6): s.box(u-0.18,u+0.18,-7.95,-7.75,0.4,6.9,mat='trim')
    s.walls(-1.9,2.5,-6.9,-3.5,11.2,13.8)
    for seg in [((-1.9,-6.9),(2.5,-6.9)),((-1.9,-3.5),(2.5,-3.5)),((-1.9,-6.9),(-1.9,-3.5)),((2.5,-6.9),(2.5,-3.5))]:
        s.win(seg,0.5,1.15,11.7,13.4,'arch')
    # stage5: convex (bell) metal tower roof, stacked frustums, not pyramid
    frustum(s,-2.15,2.75,-7.15,-3.25,13.8,14.35,0.55)
    frustum(s,-1.6,2.2,-6.6,-3.8,14.35,14.8,0.85)
    frustum(s,-0.75,1.35,-5.75,-4.65,14.8,15.15,0.95,cap=True)
    s.cyl(0.3,-5.2,0.07,15.1,15.55,mat='accent',seg=8)
    s.band(-7.6,7.0,-4.5,14.6,5.65,6.05,mat='trim',off=0.1)
    s.band(-7.6,7.0,-4.5,14.6,0,0.75,mat='trim',off=0.09)  # granite foundation
    s.band(-4.2,4.9,-7.8,-4.5,6.85,7.25,mat='trim',off=0.1)
    s.band(-1.9,2.5,-6.9,-3.5,13.45,13.85,mat='trim',off=0.12)
    for u in (-1.4,2.0): s.column(u,-8.15,0.4,3.9,r=0.16)
    s.box(-2.0,2.6,-8.35,-7.75,3.9,4.3,mat='trim')
    s.steps(((-4.2,-7.8),(4.9,-7.8)),0.5,w=4.5,top=0.45,n=3)
    s.chimney(-0.3,15.05,0,8.6,w=0.85,mat='trim')  # stage5: exterior chimney on rear facade
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0 main/total 15.0m tower from Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
