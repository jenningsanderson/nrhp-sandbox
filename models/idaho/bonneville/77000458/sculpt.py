#!/usr/bin/env python3
"""Trinity Methodist Church (77000458), 237 N. Water Ave., Idaho Falls, Idaho.
Evidence read/viewed: Massive rusticated-stone Tudor-Gothic church 1916-17, local stone quarried north of Heise, no steeples, flattened arches over large stained-glass windows with tracery, short towers/clerestory/side aisles symmetrically placed, Sunday-school wing north (1948, matching stone), octagonal tower SW corner, stone buttresses/pilasters, decorative Gothic panels in towers/above entrance, stone Celtic cross in gable (cross modelled, not statue/spire), stained-glass front/clerestory/aisle windows. Photo front/side.
MATCH: Chosen candidate 0 score 111.8 dist 0 point-in-footprint name 'Trinity United Methodist Church' area 968m2 merged sanctuary+1948 wing, modelled nave+towers+wing within extents. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 62deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000458"; NAME='Trinity Methodist Church'; GERS="7c29881b-5003-4796-8e8e-798a69f2e0d1"
ANG=62; EAVE=8.6; TOTAL=13.5
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-112.037668475,43.490263238)
FOOTPRINTS=[
 {'gersId': '7c29881b-5003-4796-8e8e-798a69f2e0d1', 'version': 2, 'outline': [[-112.0375207, 43.4904613], [-112.037678, 43.4905216], [-112.0379, 43.490217], [-112.037802, 43.4901794], [-112.0378216, 43.4901526], [-112.0375564, 43.4900509], [-112.0374316, 43.4902221], [-112.0376375, 43.490301], [-112.0375207, 43.4904613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000013db38bd66025cc011ba956fc7be4540d671fc5069025cc0a5fd6a69c9be45402d211ff46c025cc0bc783f6ebfbe45404c6e14596b025cc02216d632bebe454046c549ab6b025cc052860552bdbe45405a70f55267025cc00c70e6fcb9be45409175824765025cc062a30799bfbe45409be61da768025cc01a19e42ec2be454013db38bd66025cc011ba956fc7be4540",-112.037668475,43.490263238)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-15.0,3.0,-19.0,5.2,0,8.6)
    s.roof_gable(-15.0,3.0,-19.0,5.2,8.6,13.5,axis='v',over=0.35)
    s.walls(-16.6,-11.5,-19.0,-13.5,0,13.2)
    s.box(-16.75,-11.35,-19.15,-13.35,12.5,12.68,mat='roof')
    s.band(-16.6,-11.5,-19.0,-13.5,12.85,13.2)
    s.walls(-0.5,5.0,-19.0,-13.5,0,13.2)
    s.box(-0.65,5.15,-19.15,-13.35,12.5,12.68,mat='roof')
    s.band(-0.5,5.0,-19.0,-13.5,12.85,13.2)
    s.cyl(-15.5,-16.5,2.6,0,11.5,mat='wall',seg=14)
    s.cone(-15.5,-16.5,3.0,11.5,13.8,mat='roof',seg=14)
    s.walls(5.0,24.9,-0.3,14.1,0,6.8)
    s.roof_gable(5.0,24.9,-0.3,14.1,6.8,9.6,axis='u',over=0.35)
    s.walls(-16.6,-15.0,-13.5,5.2,0,5.6)
    s.roof_shed_v(-16.6,-15.0,-13.5,5.2,5.6,6.4,over=0.25)
    s.walls(3.0,5.0,-13.5,5.2,0,5.6)
    s.roof_shed_v(3.0,5.0,-13.5,5.2,6.4,5.6,over=0.25)
    s.win(((-15.0,-19.0),(3.0,-19.0)),0.500,2.2,0.4,4.2,'gothic')
    s.win(((-15.0,-19.0),(3.0,-19.0)),0.500,3.4,5.4,10.8,'gothic')
    s.win(((-16.6,-19.0),(-11.5,-19.0)),0.510,1.0,6.0,10.5,'gothic')
    s.win(((-0.5,-19.0),(5.0,-19.0)),0.491,1.0,6.0,10.5,'gothic')
    s.win(((-16.6,5.2),(-16.6,-13.5)),0.187,1.3,2.2,5.2,'gothic')
    s.win(((-16.6,5.2),(-16.6,-13.5)),0.508,1.3,2.2,5.2,'gothic')
    s.win(((-16.6,5.2),(-16.6,-13.5)),0.829,1.3,2.2,5.2,'gothic')
    s.win(((5.0,-13.5),(5.0,5.2)),0.187,1.3,2.2,5.2,'gothic')
    s.win(((5.0,-13.5),(5.0,5.2)),0.508,1.3,2.2,5.2,'gothic')
    s.win(((5.0,-13.5),(5.0,5.2)),0.829,1.3,2.2,5.2,'gothic')
    s.win(((5.0,-0.3),(24.9,-0.3)),0.201,1.2,1.6,4.6,'gothic')
    s.win(((5.0,-0.3),(24.9,-0.3)),0.452,1.2,1.6,4.6,'gothic')
    s.win(((5.0,-0.3),(24.9,-0.3)),0.704,1.2,1.6,4.6,'gothic')
    s.win(((5.0,-0.3),(24.9,-0.3)),0.905,1.2,1.6,4.6,'gothic')
    s.box(-6.09,-5.91,-19.29,-19.11,13.3,14.6,mat='trim')
    s.box(-6.42,-5.58,-19.29,-19.11,14.02,14.20,mat='trim')
    s.steps(((-15.0,-19.0),(3.0,-19.0)),0.500,w=4.4,top=0.5,n=4)
    s.box(-16.9,-16.1,-12.0,-11.2,0,6.4,mat='wall')
    s.box(-16.9,-16.1,-5.0,-4.2,0,6.4,mat='wall')
    s.box(4.7,5.5,-12.0,-11.2,0,6.4,mat='wall')
    s.box(4.7,5.5,-5.0,-4.2,0,6.4,mat='wall')
    # stage-5 judge fix
    # clerestory, aisle buttresses, tracery, Gothic panels, wing openings
    for tt in (0.2,0.4,0.6,0.8):
        s.win(((-15.0,-13.5),(-15.0,5.2)),tt,1.0,6.3,8.3,'gothic'); s.win(((3.0,5.2),(3.0,-13.5)),tt,1.0,6.3,8.3,'gothic')
    for v in (-10.0,-4.0,2.0):
        s.box(-17.05,-16.35,v-0.42,v+0.42,0,5.9,mat='wall'); s.box(-17.12,-16.3,v-0.5,v+0.5,5.9,6.35,mat='trim')
        s.box(4.75,5.45,v-0.42,v+0.42,0,5.9,mat='wall'); s.box(4.68,5.52,v-0.5,v+0.5,5.9,6.35,mat='trim')
    for u in (-7.3,-6.0,-4.7): s.box(u-0.07,u+0.07,-19.32,-19.14,5.6,10.4,mat='trim')  # front tracery
    s.box(-7.65,-4.35,-19.32,-19.14,8.0,8.22,mat='trim')
    for cu in (-14.05,2.25): s.win(((cu-1.6,-19.0),(cu+1.6,-19.0)),0.5,1.15,2.2,5.4,'gothic')  # tower Gothic panels
    s.win(((-15.0,-19.0),(3.0,-19.0)),0.5,1.3,10.95,12.35,'gothic')
    for tt in (0.18,0.42,0.66,0.88):
        s.win(((5.0,14.1),(24.9,14.1)),tt,1.15,1.6,4.6,'gothic'); s.win(((24.9,-0.3),(24.9,14.1)),tt,1.1,1.6,4.6,'rect')
    s.win(((5.0,-0.3),(24.9,-0.3)),0.58,1.25,0.25,3.4,'gothic')
    s.win(((-18.0,-19.12),(-13.0,-19.12)),0.5,1.0,5.5,9.5,'gothic')  # octagonal tower light
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 13.5m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
