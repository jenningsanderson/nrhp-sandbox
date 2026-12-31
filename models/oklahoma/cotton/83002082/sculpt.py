#!/usr/bin/env python3
"""First United Methodist Church (83002082), 202 E. Oklahoma, Walters.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 two-story handmade-brick Romanesque Revival church, arched stained-glass windows N/S/W with triple rowlock arches, gabled roof over each large window, central octagonal dome (two windows per side, brick parapet), NW-corner curved entrance with four square brick pillars, east Sunday-school rooms hipped green-shingle roof; 1960 one-story concrete-block education/fellowship building beside sanctuary. Photos 1-2 viewed (SE main entrance, NE/south elevation).
MATCH: ASSUMPTIVE identity_held: nearest 20.8m score 19.2 (<=25m, SE corner Oklahoma/Third per nomination, point at NW intersection), margin 16.0; 44.1x39.5m L footprint is merged sanctuary (west) + education wing (east/south), modelled as such with sanctuary dominant. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002082"; NAME='First United Methodist Church'; GERS="0e9f04b0-6f71-4575-8d98-cfc3a7d580ef"
ANG=0; EAVE=7.4; TOTAL=14.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.34, 0.32, 1]; ACCENT=[0.13, 0.3, 0.55, 1]; TEXTURE="brick"  # stage5: stained-glass blue, legible
ANCHOR=(-98.30717729,34.35977929)
FOOTPRINTS=[
 {'gersId': '0e9f04b0-6f71-4575-8d98-cfc3a7d580ef', 'version': 4, 'outline': [[-98.307164, 34.35957], [-98.306952, 34.359569], [-98.306952, 34.359926], [-98.307145, 34.359926], [-98.307432, 34.359926], [-98.307432, 34.359769], [-98.307164, 34.359769], [-98.307164, 34.35957]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000008ca03193a89358c0b54fc763062e4140465c001aa59358c0e5d3635b062e4140465c001aa59358c0747d1f0e122e414051888043a89358c0747d1f0e122e41409c6f44f7ac9358c0747d1f0e122e41409c6f44f7ac9358c0ac8e1ce90c2e41408ca03193a89358c0ac8e1ce90c2e41408ca03193a89358c0b54fc763062e4140",-98.30717729,34.35977929)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-23.4,1.0,-1.1,16.2,0,7.4)
    s.roof_hip(-23.4,1.0,-1.1,16.2,7.4,9.3,5.0,over=0.55)
    s.walls(1.0,20.7,-1.1,16.2,0,4.2); s.roof_hip(1.0,20.7,-1.1,16.2,4.2,5.2,4.5,over=0.25)  # stage5: education wing subordinated
    s.walls(1.2,20.7,-23.2,-1.1,0,4.0); s.roof_hip(1.2,20.7,-23.2,-1.1,4.0,5.0,5.0,over=0.25)
    s.cyl(-11.2,7.6,4.65,7.9,8.45,mat='wall',seg=8)  # brick parapet ring
    s.cyl(-11.2,7.6,4.3,8.2,11.7,mat='wall',seg=8); s.cone(-11.2,7.6,4.8,11.7,14.1,mat='roof',seg=8)  # taller octagonal dome drum
    # openings/features
    for t in (0.22,0.5,0.78):  # stage5: large arched stained-glass bays, triple-rowlock trim via arch surround
        s.win(((1.0,-1.1),(-23.4,-1.1)),t,2.7,1.15,6.65,'arch'); s.win(((-23.4,16.2),(1.0,16.2)),t,2.7,1.15,6.65,'arch')
    s.win(((-23.4,16.2),(-23.4,-1.1)),0.5,2.7,1.15,6.65,'arch')
    s.win(((-23.4,16.2),(-23.4,-1.1)),0.88,1.9,0.35,3.9,'arch')
    s.win(((-23.4,16.2),(1.0,16.2)),0.94,1.9,0.35,3.9,'arch')
    for t in (0.18,0.38,0.58,0.78,0.93):
        s.win(((20.7,-23.2),(1.2,-23.2)),t,1.2,1.2,3.1); s.win(((20.7,-23.2),(20.7,16.2)),t,1.2,1.2,3.1)
    for a in range(8):  # two windows per dome side, proud of drum
        import math as _m
        for da in (-0.16,0.16):
            ang=a*_m.pi/4+da; u=-11.2+4.38*_m.cos(ang); v=7.6+4.38*_m.sin(ang); s.box(u-0.3,u+0.3,v-0.3,v+0.3,9.3,11.0,mat='accent')
    # materials/refinement
    for u,v in ((-23.7,14.2),(-23.1,16.5),(-20.9,16.9),(-19.4,15.6)): s.box(u-0.48,u+0.48,v-0.48,v+0.48,0,5.1,mat='wall')  # stage5: four square pillars on NW curve, proud of corner
    s.prism([(-24.1,13.6),(-23.9,16.2),(-22.6,17.3),(-19.8,17.2),(-18.9,16.0),(-21.0,15.9),(-22.9,15.2),(-23.4,13.8)],5.1,5.55,mat='roof',cap='roof')  # curved entrance canopy
    s.win(((-23.4,16.2),(-19.5,16.2)),0.18,2.0,0.3,4.1,'arch')
    s.steps(((-23.4,16.2),(-19.5,16.2)),0.18,w=2.6,top=0.5,n=3)
    for u in (-18.0,-11.2,-4.4):  # gablets aligned over each large window
        s.roof_gable(u-2.7,u+2.7,-2.1,1.8,6.8,8.7,axis='v',over=0.25); s.roof_gable(u-2.7,u+2.7,13.4,17.2,6.8,8.7,axis='v',over=0.25)
    s.roof_gable(-24.4,-20.6,4.9,10.3,6.8,8.7,axis='u',over=0.25)
    s.column(-11.2,7.6,13.9,14.2,0.09,mat='trim')
    s.band(-23.4,1.0,-1.1,16.2,6.95,7.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 14.2m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
