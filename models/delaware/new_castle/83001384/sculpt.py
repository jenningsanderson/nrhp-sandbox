#!/usr/bin/env python3
"""Anderson House (50 W. Park Pl., Newark).
Evidence: Text: 'two and one half story L shaped structure with a gable roof and a five bay main facade'; west original 'random coursed ashlar', east half brick faced stucco; center entrance Doric pilasters, 'frame portico...semi-elliptical cornice and dentilled trim...two Doric columns'; 'slate covered roof has three gable dormers facing south and two interior parapet chimneys at east and west ends'; 6/1 sash; enclosed east porch flat roof, larger open west porch flat roof Doric columns; later text: 1806 3-bay stone + 1-story rear stone wing, 2-bay stuccoed brick east wing, post-1920 portico/porches/four pedimented dormers/1-story rear wing. Photos: SW facade (stone left, stucco right, portico), NW gable end with west porch+chimneys. Address in text 58 W. Park Pl. (index 50).
MATCH: Top candidate: exact name 'Anderson House', score 56.8, dist 8.2 m, area 273.8 m2. L footprint: south main block, NE notch, rear wing north, west porch protrusion.
Frame ANG=-10 deg: u along footprint long axis/facade, v across; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001384"; NAME='Anderson House'; GERS="5ebf2894-8926-4d4d-8862-319617344554"
ANG=-10; EAVE=6.6; TOTAL=10.2
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.75612324285714, 39.674989378571425)
FOOTPRINTS=[
 {'gersId': '5ebf2894-8926-4d4d-8862-319617344554', 'version': 2, 'outline': [[-75.756011, 39.6748754], [-75.7559908, 39.6749662], [-75.7560525, 39.6749745], [-75.7560418, 39.6750251], [-75.756082, 39.6750302], [-75.7560713, 39.6750788], [-75.7561598, 39.6750932], [-75.7561705, 39.6750499], [-75.7561537, 39.6750463], [-75.7561732, 39.6749673], [-75.7562194, 39.6749741], [-75.7562248, 39.6749369], [-75.7561826, 39.6749322], [-75.756192, 39.6749012], [-75.756011, 39.6748754]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000a41af67b62f052c0fdef2d5162d64340ec843c2762f052c0e473dd4a65d64340c763062a63f052c025917d9065d643402d5a25fd62f052c0543df43867d6434009c6c1a563f052c0fb67bc6367d643406ebce07863f052c0891c6cfb68d6434032e312ec64f052c041e0377469d64340ccecf31865f052c083d5fd0868d64340f60f7dd264f052c095e4caea67d643402607472465f052c049af175465d6434073e60de665f052c0d292228d65d64340251bb4fc65f052c08b2e145564d643407933b44b65f052c03802a72d64d64340cc5f217365f052c0fd039b2963d64340a41af67b62f052c0fdef2d5162d64340",-75.75612324285714,39.674989378571425)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-4.1,6.2,-10.6,5.0,0,6.6)  # stone west/original double-pile block
    s.walls(6.2,11.6,-10.6,-0.7,0,6.6)  # stuccoed brick east 2-bay wing (NE notch preserved)
    s.roof_gable(-4.1,11.6,-10.6,2.2,6.6,10.2,axis="u",over=0.35)  # slate gable, ridge E-W
    s.walls(-5.0,2.6,5.0,10.6,0,3.4)  # 1-story rear wing
    s.box(-5.2,2.8,4.8,10.8,3.4,3.65,mat='roof')
    s.box(-7.7,-4.1,-7.0,-3.2,0,0.3,mat='trim')  # west open porch deck
def openings(s):
    for t in (0.1,0.27,0.63,0.82): s.win(((-4.1,-10.6),(11.6,-10.6)),t,1.05,0.9,3.2); s.win(((-4.1,-10.6),(11.6,-10.6)),t,1.0,3.9,6.1)
    s.win(((-4.1,-10.6),(11.6,-10.6)),0.45,1.25,0.15,3.1,"door"); s.win(((-4.1,-10.6),(11.6,-10.6)),0.45,1.0,3.9,6.1)
    for t in (0.2,0.5,0.8): s.win(((6.2,5.0),(-4.1,5.0)),t,1.0,0.9,3.1); s.win(((6.2,5.0),(-4.1,5.0)),t,1.0,3.9,6.1)
    s.win(((11.6,-10.6),(11.6,-0.7)),0.5,1.05,0.9,3.2); s.win(((11.6,-10.6),(11.6,-0.7)),0.5,1.0,3.9,6.1)
    s.win(((-4.1,-3.2),(-4.1,-7.0)),0.5,1.1,0.3,2.9,"door")
    for t in (0.3,0.7): s.win(((-5.0,10.6),(2.6,10.6)),t,1.0,0.9,2.8)
def refine(s):
    for u in (-1.5,3.0,8.0): s.dormer(u,-9.2,"S",6.85,w=1.2,h=1.7,depth=1.7)  # 3 south gable dormers
    s.dormer(1.0,0.8,"N",6.85,w=1.2,h=1.7,depth=1.7)
    s.chimney(-3.6,-4.2,9.2,11.0,0.95); s.chimney(11.0,-4.2,9.2,11.0,0.95)  # parapet chimneys E/W ends
    for u in (2.2,4.4): s.column(u,-11.7,0.25,3.55,0.16)  # Doric portico columns (south of facade line, in setback)
    s.box(1.7,4.9,-12.1,-10.5,3.55,3.95,mat='trim')  # semi-elliptical portico roof approx
    for v in (-6.7,-3.5): s.column(-7.4,v,0.3,3.4,0.15)
    s.box(-7.9,-4.0,-7.2,-3.0,3.4,3.7,mat='roof')  # west porch flat roof
    s.band(-4.1,11.6,-10.6,2.2,6.35,6.6,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-and-half-story: eave 6.6 m, slate gable ridge 10.2 m, dormers; Overture height 5.27 m below ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
