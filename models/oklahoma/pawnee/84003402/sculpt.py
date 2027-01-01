#!/usr/bin/env python3
"""Mullendore Mansion (84003402), 910 N. Phillips St., Cleveland.
Evidence read/viewed: 1910 Mullendore Mansion 2.5-story approx 35x55ft, hipped Spanish green tile roof, red brick running bond, east facade one-story red brick portico white masonry trim, three sets of four columns on square brick pedestals heavy entablature, first/second story three-sided bay 1/1 each side supporting pedimented gable fixed pane, main entrance wood paneled door light upper + fixed window left, hood-moulds lug sills, north two-story projecting bay pediment lunette, rear west two-story flat-roof projecting bay 9x15ft entrances all sides, south former porte-cochere enclosed 1934 bands of 1/1 windows, belt course, two end-wall pierced chimney stacks corbelled caps. Photo front+north viewed.
MATCH: score 90.0 point-in-footprint, area 260.8m2, complex outline incl. portico/bays; identity confident.
Frame: u at 0.89deg from east, u -9.94..11.83m, v -8.98..7.26m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003402"; NAME="Mullendore Mansion"; GERS="2c6653ff-eeb8-4776-9895-c1fb57907b74"
ANG=0.89; EAVE=7.05; TOTAL=10.3; U0=-9.94; U1=11.83; V0=-8.98; V1=7.26; W=U1-U0; D=V1-V0
WALL=[0.43,0.16,0.11,1]; ROOF=[0.24, 0.42, 0.34, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-96.46143391,36.31821076)
FOOTPRINTS=[
 {'gersId': '2c6653ff-eeb8-4776-9895-c1fb57907b74', 'version': 4, 'outline': [[-96.4614284, 36.318162], [-96.4613011, 36.3181636], [-96.4613031, 36.31826], [-96.4613755, 36.3182591], [-96.4613758, 36.3182772], [-96.4614482, 36.3182763], [-96.4614478, 36.3182568], [-96.4615456, 36.3182556], [-96.4615441, 36.3181799], [-96.4615053, 36.3181804], [-96.4615043, 36.3181286], [-96.4614277, 36.3181296], [-96.4614284, 36.318162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000085dcfb0a881d58c03c6a4c88b9284240f7860cf5851d58c08963b895b9284240c70270fd851d58c0ffcf61bebc2842403eeb1a2d871d58c0c313d5b6bc2842409d0a5d2e871d58c0fe87aa4ebd28424014f3075e881d58c0c3cb1d47bd284240ea735a5c881d58c064dd89a3bc28424036678ef6891d58c06ae27899bc2842405aca43f0891d58c04d5f741eba284240909b864d891d58c0361da622ba284240a8dd5449891d58c00d761e70b8284240fc3d0c08881d58c0ddf18178b828424085dcfb0a881d58c03c6a4c88b9284240",-96.46143391,36.31821076)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.6,7.6,-5.4,5.4,0,EAVE)
    s.roof_hip(-7.6,7.6,-5.4,5.4,EAVE,TOTAL,3.6,over=0.45)
    # Stage 2: openings/features
    for t in (0.18,0.38,0.62,0.82):
        s.win(F,t,1.0,1.0,2.75); s.win(F,t,1.0,4.15,5.9)
        s.win(Bk,t,1.0,1.0,2.75); s.win(Bk,t,1.0,4.15,5.9)
    s.win(Rt,0.5,1.25,0.15,2.85,'door')
    s.win(Rt,0.24,1.0,4.15,5.9); s.win(Rt,0.76,1.0,4.15,5.9)
    s.win(Lf,0.5,1.15,0.15,2.8,'door')
    # Stage 3: materials/refinement
    s.box(7.6,10.35,-5.4,5.4,3.28,3.62,mat='trim')
    for vv in (-4.9,-1.7,1.7,4.9):
        s.box(9.85,10.3,vv-0.34,vv+0.34,0,0.85,mat='wall')
        s.column(10.07,vv,0.85,3.28,0.16,mat='trim')
    s.box(7.6,10.35,-5.4,5.4,0,0.42,mat='wall')
    s.box(-2.1,2.1,5.4,7.05,0,6.55,mat='wall')
    s.roof_gable(-2.1,2.1,5.4,7.05,6.55,8.05,axis='v',over=0.22)
    s.win((( -2.1,7.06),(2.1,7.06)),0.5,1.5,6.75,7.45,'disc')
    s.box(-10.15,-7.6,-2.35,2.35,0,6.35,mat='wall')
    s.box(-10.3,-7.45,-2.5,2.5,6.35,6.58,mat='roof')
    s.band(-7.6,7.6,-5.4,5.4,3.42,3.66,mat='trim',off=0.08)
    for uu in (-6.9,6.9): s.chimney(uu,0,8.15,10.15,0.82,mat='wall')
# Stage 5 fix: brick pale tan; east portico columns/bay/pedimented gable barely read
    for vv in (-4.9,-1.7,1.7,4.9):
        for du in (-0.42,0.42): s.column(10.07+du,vv,0.85,3.45,0.19,mat='trim')
    s.box(7.5,10.6,-5.65,5.65,3.45,3.85,mat='trim'); s.pyramid(9.05,0,1.55,5.65,3.85,4.75,mat='trim')
    for t in (0.25,0.5,0.75): s.win(((-2.1,7.08),(2.1,7.08)),t,1.15,1.0,5.6,'arch')
    s.pyramid(0,6.25,2.35,0.95,8.0,9.15,mat='roof')
    s.band(-7.6,7.6,-5.4,5.4,3.35,3.75,mat='trim',off=0.18)
    s.band(-7.6,7.6,-5.4,5.4,6.55,7.05,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.05m/total 10.3m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
