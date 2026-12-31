#!/usr/bin/env python3
"""Numbers, Dr. J. R., House (82000379), 240 W. Main St., Weiser, Idaho.
Evidence read/viewed: Colonial Revival boxy house, symmetrically planned, pyramidal hipped roof, hip dormers front/rear with tripled small windows, cross-facade stone porch (random-coursed rock-faced stone walls/pillars, solid rough-hewn central posts, gabled overdoor with half-timber-like framework), brick first story, polygonal beveled bays left front/right rear, stone sills/continuous upper lintel, flared second floor with shaped-shingle bands, double-hung sash. Photo view from south-southwest.
MATCH: Chosen candidate 0 score 35.1 (>=34) dist 4.9m area 185.5m2 12.1x15.5m, margin 7.7, W. Main St frontage. No duplicate GERS.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -22deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000379"; NAME='Numbers, Dr. J. R., House'; GERS="413cc18c-0b22-4226-b273-2fa4743edb0b"
ANG=-22; EAVE=6.3; TOTAL=9.0
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.33, 0.3, 0.27, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.972804250,44.247445000)
FOOTPRINTS=[
 {'gersId': '413cc18c-0b22-4226-b273-2fa4743edb0b', 'version': 2, 'outline': [[-116.9726974, 44.2474888], [-116.9728374, 44.2475299], [-116.9729111, 44.2474012], [-116.9727711, 44.2473601], [-116.9726974, 44.2474888]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000df7998ac403e5dc02a1087b6ad1f4640d854ccf7423e5dc01ea44c0faf1f4640961aeb2c443e5dc0de7eafd7aa1f46409d3fb7e1413e5dc0ebeae97ea91f4640df7998ac403e5dc02a1087b6ad1f4640",-116.972804250,44.247445000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-5.2,7.7,0,3.55,mat='wall')  # brick first storey
    s.walls(-6.1,6.1,-5.2,7.7,3.55,6.3,mat='roof')  # flared shaped-shingle second floor
    s.roof_hip(-6.1,6.1,-5.2,7.7,6.3,9.0,4.8,over=0.35)
    s.box(-6.1,6.1,-7.7,-5.2,0,0.7,mat='trim')
    s.roof_hip(-6.1,6.1,-7.7,-5.2,3.6,4.45,1.1,over=0.22)
    s.column(-5.80,-7.45,0.7,3.6,0.13)
    s.column(-2.90,-7.45,0.7,3.6,0.13)
    s.column(0.00,-7.45,0.7,3.6,0.13)
    s.column(2.90,-7.45,0.7,3.6,0.13)
    s.column(5.80,-7.45,0.7,3.6,0.13)
    s.prism([(-6.1,-5.6),(-7.0,-4.6),(-7.0,-2.2),(-6.1,-1.2)],0,3.4,mat='wall')  # beveled bay left front
    s.prism([(6.1,3.4),(7.0,4.4),(7.0,6.8),(6.1,7.7)],0,3.4,mat='wall')  # beveled bay right rear
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.500,1.2,0.7,3.0,'door')
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.189,1.6,1.1,3.0,'rect')
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.811,1.6,1.1,3.0,'rect')
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.189,1.1,4.2,6.0,'rect')
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.500,1.1,4.2,6.0,'rect')
    s.win(((-6.1,-5.2),(6.1,-5.2)),0.811,1.1,4.2,6.0,'rect')
    s.win(((6.1,-5.2),(6.1,7.7)),0.403,1.2,1.1,3.0,'rect')
    s.win(((6.1,-5.2),(6.1,7.7)),0.403,1.1,4.2,6.0,'rect')
    s.win(((-6.1,7.7),(-6.1,-5.2)),0.403,1.2,1.1,3.0,'rect')
    s.win(((-6.1,7.7),(-6.1,-5.2)),0.403,1.1,4.2,6.0,'rect')
    s.band(-6.1,6.1,-5.2,7.7,3.55,3.8)
    s.walls(-2.3,2.3,-5.0,-3.1,6.0,7.55,mat='roof'); s.roof_hip(-2.3,2.3,-5.0,-3.1,7.55,8.4,1.0,over=0.18)  # large hip dormer
    s.walls(-2.3,2.3,5.6,7.55,6.0,7.55,mat='roof'); s.roof_hip(-2.3,2.3,5.6,7.55,7.55,8.4,1.0,over=0.18)
    for tt in (0.22,0.5,0.78):
        s.win(((-2.3,-5.0),(2.3,-5.0)),tt,0.8,6.3,7.3,'rect'); s.win(((-2.3,7.55),(2.3,7.55)),tt,0.8,6.3,7.3,'rect')
    s.chimney(3.5,4.0,7.2,9.6,0.85,mat='wall')
    s.steps(((-6.1,-7.7),(6.1,-7.7)),0.500,w=2.6,top=0.7,n=4)
    s.box(-6.3,6.3,-7.9,-7.45,0.0,0.7,mat='trim')
    # stage-5 judge fix
    s.band(-6.1,6.1,-5.2,7.7,3.55,4.15,mat='roof',off=0.24)  # flare
    # random-coursed stone porch: big pillars, low stone walls, rough central posts, gabled overdoor
    for u in (-5.9,5.9): s.box(u-0.38,u+0.38,-7.75,-7.0,0.7,3.6,mat='trim')
    for u in (-1.15,1.15): s.box(u-0.2,u+0.2,-7.65,-7.25,0.7,3.6,mat='trim')
    s.box(-6.1,-1.6,-7.8,-7.5,0.7,1.35,mat='trim'); s.box(1.6,6.1,-7.8,-7.5,0.7,1.35,mat='trim')
    s.roof_gable(-1.9,1.9,-8.0,-5.0,3.75,4.95,axis='v',over=0.15,gable='trim')
    for u in (-1.2,0,1.2): s.box(u-0.08,u+0.08,-8.12,-7.98,3.8,4.7,mat='roof')
    s.win(((-7.0,-4.6),(-7.0,-2.2)),0.5,1.3,1.1,3.0,'rect'); s.win(((7.0,4.4),(7.0,6.8)),0.5,1.3,1.1,3.0,'rect')
    for tt in (0.16,0.68,0.88):
        s.win(((6.1,-5.2),(6.1,7.7)),tt,1.05,1.1,3.0,'rect'); s.win(((6.1,-5.2),(6.1,7.7)),tt,1.0,4.2,6.0,'rect')
        s.win(((-6.1,7.7),(-6.1,-5.2)),tt,1.05,1.1,3.0,'rect'); s.win(((-6.1,7.7),(-6.1,-5.2)),tt,1.0,4.2,6.0,'rect')
    for tt in (0.25,0.75): s.win(((-6.1,7.7),(6.1,7.7)),tt,1.05,4.2,6.0,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
