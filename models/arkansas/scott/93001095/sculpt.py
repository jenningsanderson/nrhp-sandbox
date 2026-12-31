#!/usr/bin/env python3
"""Poteau Work Center Residence No. 2 (93001095), Poteau Work Center Access Rd., off AR 80, Waldron.
Evidence: c.1939 CCC single-story frame residence, rectangular plan, gable roof, continuous stone foundation, novelty siding, asphalt shingles. North elevation: two sets of 6/6 double-hung windows with metal awnings, one-bay central front porch with stone steps, three columns at front corners, classical pediment with returns under gabled porch roof intersecting main roof. West: covered garage addition with utility shed at north end. South: screened porch on rear L under shed roof, door and 6/6 window. East: gabled side projection with pair of 6/6 windows, rear L window with awning. Interior brick chimney east of center on south roof slope. Section 7 text read; Photos PDF placeholder.
MATCH: Chosen score 34.0, dist 6.0 m, area 162 m2, margin 33.5. Near-square 12.9x12.5 m footprint merges house, garage and rear L; main house modelled within it, complex flagged.
Frame: u width 12.9 m at 35.0 deg, v depth 12.5 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93001095"; NAME="Poteau Work Center Residence No. 2"; GERS="3eef6317-ab2d-4326-922a-1128ef6535eb"
ANG=35.0; EAVE=3.4; TOTAL=5.8; W=12.9; D=12.5
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.45, 0.32, 0.24, 1]; TEXTURE="weatherboard"
ANCHOR=(-94.0690900,34.8947535)
FOOTPRINTS=[{'gersId': '3eef6317-ab2d-4326-922a-1128ef6535eb', 'version': 4, 'outline': [[-94.069188, 34.894766], [-94.069108, 34.894674], [-94.068992, 34.894741], [-94.069072, 34.894833], [-94.069188, 34.894766]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a45181936d8457c04fc939b18772414016f9f5436c8457c06f4a79ad84724140e1eb6b5d6a8457c0f7b182df867241407044f7ac6b8457c0d73043e389724140a45181936d8457c04fc939b187724140",-94.0690900,34.8947535)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.6,3.4,-3.2,4.6,0,EAVE)
    s.roof_gable(-5.6,3.4,-3.2,4.6,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(3.4,6.2,-3.2,3.4,0,2.7)
    s.roof_gable(3.4,6.2,-3.2,3.4,2.7,4.1,axis='v',over=0.25)
    s.walls(-5.6,-1.2,-6.0,-3.2,0,2.8)
    s.roof_shed_v(-5.6,-1.2,-6.0,-3.2,2.5,3.1,over=0.2)
    # Stage 2: openings/features
    NF=((-5.6,4.6),(3.4,4.6)); s.win(NF,0.5,1.1,0.15,2.45,'door')
    s.win(NF,0.2,1.2,1.0,2.5); s.win(NF,0.8,1.2,1.0,2.5)
    s.win(((3.4,-3.2),(3.4,3.4)),0.5,2.6,0.1,2.4,'door')
    s.win(((-5.6,-3.2),(-5.6,4.6)),0.5,1.0,1.0,2.5)
    s.win(((-5.6,-6.0),(-1.2,-6.0)),0.35,1.0,0.15,2.3,'door'); s.win(((-5.6,-6.0),(-1.2,-6.0)),0.7,1.0,1.0,2.4)
    # Stage 3: materials/refinement
    s.box(-2.3,0.1,4.6,6.1,0.25,0.45,mat='trim')
    for u in (-2.1,-1.1,0.0): s.column(u,5.9,0.45,3.1,0.09)
    s.roof_gable(-2.4,0.2,4.5,6.2,3.1,4.2,axis='v',over=0.2)
    s.chimney(1.2,-1.4,4.6,6.4,0.65,mat='accent')
    s.steps(((-2.3,6.1),(0.1,6.1)),0.5,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4 m/ridge 5.8 m from single-story form and porch pediment description.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
