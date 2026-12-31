#!/usr/bin/env python3
"""Searles School and Chapel (82001694), Range and Searles Rds., Windham.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. 1909 L-shaped school+chapel, stone lower walls to sill level, simulated half-timber upper walls, steep red-slate gable roofs with flaring eaves/pinnacles, ranges of mullioned windows, leaded gable windows, tall crenellated random-ashlar tower at wing junction with pointed-arch doors, paired narrow 2nd-floor windows, louvered belfry. Photo 1 viewed (snow).
MATCH: Chosen named 'Searles School and Chapel' 3d96e41d score56.2 dist33.8m 434.5m2, exact name; others >79m unnamed. Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 12.4deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="82001694"; NAME="Searles School and Chapel"; GERS="3d96e41d-9102-49fa-8fe2-c763e1571831"
ANG=12.4; EAVE=5.2; TOTAL=14.0
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.5, 0.22, 0.18, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-71.257328063,42.808909747)
FOOTPRINTS=[{'gersId': '3d96e41d-9102-49fa-8fe2-c763e1571831', 'version': 1, 'outline': [[-71.2575199, 42.8089735], [-71.2574661, 42.8087961], [-71.2573371, 42.8088171], [-71.2573426, 42.8088351], [-71.257307, 42.8088409], [-71.2573143, 42.8088651], [-71.2573524, 42.8088589], [-71.2573662, 42.8089043], [-71.2573153, 42.8089126], [-71.257302, 42.808869], [-71.2572375, 42.8088795], [-71.2572438, 42.8089003], [-71.2570847, 42.8089263], [-71.2571091, 42.8090068], [-71.2573191, 42.8089725], [-71.2573227, 42.8089845], [-71.2573837, 42.8089745], [-71.2573898, 42.8089947], [-71.2575199, 42.8089735]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000006e24bf347bd051c053ea92718c67454009d517537ad051c0f1506fa1866745400a23073678d051c0087998518767454087b7184d78d051c0af2d97e8876745400a82c7b777d051c067953e1988674540c3d265d677d051c019b03fe4886745400463337678d051c00d4a3db088674540220615b078d051c0010c152d8a674540ab9097da77d051c04229b5728a67454081cccea277d051c0c6dff604896745408273469476d051c0d2730b5d896745405206b3ae76d051c0bf1c870b8a67454053b3621374d051c0e9afa1e58a6745404100ba7974d051c0ed1eea888d674540b7c887ea77d051c0836e2f698c6745402e41a1f977d051c0473cd9cd8c67454081817bf978d051c02366f6798c674540bc54111379d051c0949169238d6745406e24bf347bd051c053ea92718c674540",-71.257328063,42.808909747)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-13.8,-2.9,-9.8,10.3,0,EAVE)  # west (school) wing, long v axis
    s.roof_gable(-13.8,-2.9,-9.8,10.3,EAVE,9.2,axis='v',over=0.4)
    s.walls(1.1,19.8,-2.5,6.6,0,EAVE)  # east (chapel) wing, long u axis
    s.roof_gable(1.1,19.8,-2.5,6.6,EAVE,9.0,axis='u',over=0.4)
    s.walls(-3.2,2.2,0.0,8.0,0,12.6,mat='accent')  # ashlar tower at junction
    s.box(-3.6,2.6,-0.4,8.4,12.6,13.1,mat='accent')
#STAGE2
    for t in (0.12,0.30,0.48,0.66,0.84):  # mullioned ranges, regular rhythm
        s.win(((-13.8,-9.8),(-13.8,10.3)),t,2.3,1.5,4.6,'gothic')
        s.win(((1.1,-2.5),(19.8,-2.5)),t,2.3,1.5,4.6,'gothic')
    # stage-5: steep cross-gables breaking both long roof slopes
    for v in (-6.0,0.5,7.0):  # school wing, west slope
        s.walls(-14.3,-8.2,v-1.7,v+1.7,3.6,5.7); s.roof_gable(-14.3,-8.2,v-1.7,v+1.7,5.7,8.0,axis='u',over=0.25)
        s.win(((-14.3,v-1.7),(-14.3,v+1.7)),0.5,1.5,3.9,6.9,'gothic'); s.cone(-14.3,v,0.18,8.0,8.7)
    for u in (5.5,11.5,17.0):  # chapel wing, south slope
        s.walls(u-1.7,u+1.7,-3.0,2.0,3.6,5.7); s.roof_gable(u-1.7,u+1.7,-3.0,2.0,5.7,8.0,axis='v',over=0.25)
        s.win(((u-1.7,-3.0),(u+1.7,-3.0)),0.5,1.5,3.9,6.9,'gothic'); s.cone(u,-3.0,0.18,8.0,8.7)
    s.win(((-13.8,10.3),(-2.9,10.3)),0.5,2.2,2.0,6.8,'gothic')  # leaded gable windows
    s.win(((-13.8,-9.8),(-2.9,-9.8)),0.5,2.2,2.0,6.8,'gothic')
    s.win(((19.8,-2.5),(19.8,6.6)),0.5,2.2,2.0,6.6,'gothic')
    s.win(((-3.2,8.0),(2.2,8.0)),0.5,1.4,0.2,3.2,'gothic')  # tower pointed doors N/S
    s.win(((-3.2,0.0),(2.2,0.0)),0.5,1.4,0.2,3.2,'gothic')
    for seg in [((-3.2,8.0),(2.2,8.0)),((-3.2,0.0),(2.2,0.0)),((-3.2,0.0),(-3.2,8.0)),((2.2,0.0),(2.2,8.0))]:
        s.win(seg,0.5,2.4,9.6,12.2,'gothic')  # louvered belfry
        s.win(seg,0.38,0.55,5.6,7.6,'gothic'); s.win(seg,0.62,0.55,5.6,7.6,'gothic')
#STAGE3
    s.band(-13.8,-2.9,-9.8,10.3,0,1.5,mat='accent',off=0.08)  # stone lower walls
    s.band(1.1,19.8,-2.5,6.6,0,1.5,mat='accent',off=0.08)
    # stage-5: real half-timbering = vertical studs + rails on outer upper walls (not long slabs)
    for v in [x*2.5-9.8 for x in range(9)]:
        s.box(-13.95,-13.65,v-0.13,v+0.13,1.5,EAVE,mat='accent')
        s.box(-3.05,-2.75,v-0.13,v+0.13,1.5,EAVE,mat='accent')
    for u in [x*2.67+1.1 for x in range(8)]:
        s.box(u-0.13,u+0.13,-2.65,-2.35,1.5,EAVE,mat='accent')
        s.box(u-0.13,u+0.13,6.45,6.75,1.5,EAVE,mat='accent')
    for z in (1.5,3.35,5.0):
        s.box(-13.95,-13.65,-9.8,10.3,z,z+0.22,mat='accent'); s.box(1.1,19.8,-2.65,-2.35,z,z+0.22,mat='accent')
    for i in range(6):  # crenellations
        s.box(-3.5+i*1.05,-2.9+i*1.05,7.9,8.4,13.1,TOTAL,mat='accent')
        s.box(-3.5+i*1.05,-2.9+i*1.05,-0.4,0.1,13.1,TOTAL,mat='accent')
    s.cone(-8.35,10.3,0.22,9.2,10.1); s.cone(19.8,2.05,0.22,9.0,9.9)  # gable pinnacles
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 14.0m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
