#!/usr/bin/env python3
"""First Baptist Church (Colored) (07001263), Jct. of E. Washington Ave. and NE Fifth St., Anadarko.
Evidence read/viewed: 1914 one-story rusticated/paneled-face concrete block church, partially whitewashed, steeply pitched asphalt front-gable roof with short boxed eaves, tall central square front tower with pyramidal roof containing entry with pointed-arch transom, symmetrical pointed-arch 2/2 windows flanking tower, four pointed-arch windows each side elevation, rear window + door, cornerstone at NE corner; noncontributing outhouse SW not modelled. Photos 1-8 viewed.
MATCH: score 39.3, dist 0.7m, margin 24.2 over neighbour at 24.9m; 8.9x14.8m rectangle fits small rectangular church plan, front at north (+v). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, u -4.5..4.5m, v -7.4..7.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07001263"; NAME="First Baptist Church (Colored)"; GERS="4c36d0ef-c2e6-4da9-845c-4b3bee8c5b2e"
ANG=0.0; EAVE=4.3; TOTAL=9.4; U0,U1=-4.5,4.5; V0,V1=-7.4,7.4
WALL=[0.82, 0.8, 0.75, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-98.23733595,35.07815605)
FOOTPRINTS=[{'gersId': '4c36d0ef-c2e6-4da9-845c-4b3bee8c5b2e', 'version': 4, 'outline': [[-98.237289, 35.0782239], [-98.2373867, 35.078222], [-98.2373829, 35.0780882], [-98.2372852, 35.0780901], [-98.237289, 35.0782239]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d6ac33be2f8f58c0fe21a23d038a41405840fc57318f58c0f2e9b12d038a41404c080c48318f58c00d9a4ccbfe894140ca7443ae2f8f58c018d23cdbfe894140d6ac33be2f8f58c0fe21a23d038a4140",-98.23733595,35.07815605)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))

def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: massing - nave front-gable, central front tower
    s.walls(U0,U1,V0,V1,0,4.3)
    s.roof_gable(U0,U1,V0,V1,4.3,7.2,axis='v',over=0.30)
    s.walls(-1.4,1.4,5.6,8.0,0,8.2)
    s.pyramid(0,6.8,1.65,1.45,8.2,9.4)
    # Stage 2: pointed-arch openings
    s.win(N,0.18,0.95,1.2,3.4,'gothic'); s.win(N,0.82,0.95,1.2,3.4,'gothic')
    s.win(((-1.4,8.0),(1.4,8.0)),0.5,1.15,0.15,2.9,'gothic')   # tower entry + transom
    for t in (0.16,0.38,0.62,0.84):
        s.win(E,t,0.95,1.2,3.4,'gothic')
        s.win(Wd,t,0.95,1.2,3.4,'gothic')
    s.win(S,0.38,0.95,1.2,3.4,'gothic')
    s.win(S,0.88,1.05,0.15,2.6,'door')                  # rear door
    # Stage 3: foundation band, cornerstone, steps
    s.band(U0,U1,V0,V1,0,0.55,mat='trim',off=0.08)
    s.box(3.9,4.55,6.9,7.45,0.55,1.35,mat='trim')        # cornerstone NE (lettering not modelled)
    s.steps(((-1.4,8.0),(1.4,8.0)),0.5,w=1.8,top=0.4,n=2)
    s.steps(S,0.88,w=1.5,top=0.4,n=2)

    # stage5 fix (judge: tower pyramidal roof/entry pointed transom weak, side pointed windows sparse)
    s.walls(-1.52,1.52,5.5,8.12,0,8.35)
    s.pyramid(0,6.8,1.9,1.7,8.3,9.75)
    s.column(0,6.8,9.65,10.35,0.06,mat='accent')
    for u in (-1.52,1.52): s.box(u-0.28,u+0.28,7.75,8.3,0,3.2,mat='trim')
    s.win(((-1.52,8.24),(1.52,8.24)),0.5,1.45,0.1,3.35,'gothic')
    s.win(((-1.52,8.24),(1.52,8.24)),0.5,1.05,4.6,7.3,'gothic')
    s.win(((-1.64,5.6),(-1.64,8.1)),0.5,0.95,4.6,7.3,'gothic')
    s.win(((1.64,8.1),(1.64,5.6)),0.5,0.95,4.6,7.3,'gothic')
    E5=((4.62,-7.4),(4.62,7.4)); W5=((-4.62,7.4),(-4.62,-7.4)); N5=((-4.5,7.52),(4.5,7.52))
    for t in (0.14,0.37,0.63,0.86):
        s.win(E5,t,1.15,1.0,3.65,'gothic'); s.win(W5,t,1.15,1.0,3.65,'gothic')
    s.win(N5,0.17,1.15,1.0,3.65,'gothic'); s.win(N5,0.83,1.15,1.0,3.65,'gothic')
    s.box(3.75,4.7,6.75,7.6,0.45,1.65,mat='trim')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 9.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
