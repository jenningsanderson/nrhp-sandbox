#!/usr/bin/env python3
"""Stevens Memorial Hall (04000963), Jct. NH 121 and NH 102, Chester.
Evidence: NPS nomination Section 7 + photos as noted. 1910 Stevens Memorial Hall, 2.5-story wood-frame Queen Anne/Colonial Revival, modified rectangle, raised granite foundation, bracketed slate hipped roof dormers chimneys, white clapboards pilasters, north facade: 3-story square bell tower NW corner copper bellcast roof, center Colonial Revival entry porch Tuscan columns, shallow 2-story NE pavilion canted bay, massive semicircular Gibbs windows 2nd story east+west, Palladian window tower north 2nd, diamond transoms. Photos viewed. Footprint south protrusion = rear/kitchen mass.
MATCH: Top d91dec99 score60.5 dist4.5m area348.7 name exact - confident. Rejected 7d8f297f Chester Public Library, bfcfcd7c post office.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 55deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000963"; NAME='Stevens Memorial Hall'; GERS="d91dec99-069b-48b1-ad5b-889c7552448c"
ANG=55; EAVE=8.0; TOTAL=11.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.35, 0.38, 0.42, 1]; ACCENT=[0.07, 0.26, 0.20, 1]; TEXTURE="clapboard"
ANCHOR=(-71.2573539375, 42.9569398875)
FOOTPRINTS=[
 {'gersId': 'd91dec99-069b-48b1-ad5b-889c7552448c', 'version': 2, 'outline': [[-71.2575343, 42.956927], [-71.2573945, 42.9568559], [-71.2573788, 42.9568725], [-71.2573489, 42.9568573], [-71.2572738, 42.9569364], [-71.2572994, 42.9569494], [-71.2572289, 42.9570237], [-71.2573729, 42.9570969], [-71.2575343, 42.956927]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004a0625717bd051c067d47c957c7a4540e6eac72679d051c009be0e417a7a4540c22beee478d051c08cf84ecc7a7a4540574a856778d051c02d38cd4c7a7a45408747872c77d051c00d2d57e47c7a4540f211e79777d051c0a27664517d7a45408245347076d051c09b7faac07f7a45401b182fcc78d051c02f4db626827a45404a0625717bd051c067d47c957c7a4540",-71.2573539375,42.9569398875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.6,13.3,-3.0,11.2,0,8.0); s.roof_hip(-9.6,13.3,-3.0,11.2,8.0,11.4,4.5,over=0.45)
    s.walls(-9.6,-5.1,7.4,11.6,0,11.6)  # NW bell tower (u- = SW end, v+ = NW front)
    s.walls(9.8,13.6,7.6,11.5,0,7.6)  # NE pavilion
    s.walls(-7.2,3.4,-5.6,-3.0,0,6.8)  # rear south protrusion
    for u in (-2.15,5.85):  # stage-5 regular bays either side of centre door, clear of porch/tower/pavilion
        s.win(((-9.6,11.2),(13.3,11.2)),(u+9.6)/22.9,1.05,1.4,3.9,mat='roof'); s.win(((-9.6,11.2),(13.3,11.2)),(u+9.6)/22.9,1.05,4.9,7.3,mat='roof')
    s.win(((-9.6,11.2),(13.3,11.2)),0.5,1.7,0.9,3.7,'door',mat='roof')
    for uend in (-9.6,13.3):
        s.win(((uend,-3.0),(uend,11.2)),0.5,2.6,4.7,7.6,'arch',mat='roof')
        s.win(((uend,-3.0),(uend,11.2)),0.28,1.0,1.4,3.8,mat='roof'); s.win(((uend,-3.0),(uend,11.2)),0.72,1.0,1.4,3.8,mat='roof')
    for u in (-4.0,1.0,6.0,10.5):
        s.win(((-9.6,-3.0),(13.3,-3.0)),(u+9.6)/22.9,1.0,1.4,3.8,mat='roof'); s.win(((-9.6,-3.0),(13.3,-3.0)),(u+9.6)/22.9,1.0,4.9,7.2,mat='roof')
    s.win(((-9.6,11.6),(-5.1,11.6)),0.5,1.6,4.9,7.4,'arch',mat='roof')
    for seg in (((-9.6,7.4),(-9.6,11.6)),((-5.1,7.4),(-5.1,11.6)),((-9.6,11.6),(-5.1,11.6))):
        s.win(seg,0.5,1.7,8.7,11.1,'arch',mat='roof')
    # stage-5 bellcast copper tower roof: flared skirt, steepening tiers, finial
    s.pyramid(-7.35,9.5,2.95,2.95,11.55,12.15,mat='accent')
    s.pyramid(-7.35,9.5,2.35,2.35,12.15,13.25,mat='accent')
    s.pyramid(-7.35,9.5,1.30,1.30,13.25,14.6,mat='accent')
    s.column(-7.35,9.5,14.6,15.35,0.09,mat='accent'); s.cone(-7.35,9.5,0.22,15.05,15.45,mat='accent',seg=8)
    for h in (9.25,9.85,10.45):  # belfry louvres, front + both sides
        s.box(-8.25,-6.45,11.58,11.70,h,h+0.10,mat='trim')
        s.box(-9.72,-9.60,8.6,10.4,h,h+0.10,mat='trim'); s.box(-5.10,-4.98,8.6,10.4,h,h+0.10,mat='trim')
    # stage-5 NE pavilion canted three-sided bay + pavilion roof
    s.prism([(10.7,11.4),(11.35,12.35),(12.85,12.35),(13.5,11.4)],0.9,6.9,mat='wall',cap='trim')
    s.roof_hip(9.8,13.6,7.6,11.5,7.6,9.1,1.3,over=0.3)
    for seg in (((11.35,12.35),(12.85,12.35)),((10.7,11.4),(11.35,12.35)),((13.5,11.4),(12.85,12.35))):
        s.win(seg,0.5,0.85,1.5,3.9,mat='roof'); s.win(seg,0.5,0.85,4.8,6.6,mat='roof')
    # stage-5 rear south protrusion articulated: roof, two floors of windows, rear door
    s.roof_shed_v(-7.2,3.4,-5.6,-3.0,6.55,7.55,over=0.3)
    for u in (-5.8,-3.2,-0.6):
        s.win(((3.4,-5.6),(-7.2,-5.6)),(3.4-u)/10.6,1.0,1.3,3.7,mat='roof')
        s.win(((3.4,-5.6),(-7.2,-5.6)),(3.4-u)/10.6,1.0,4.4,6.2,mat='roof')
    s.win(((3.4,-5.6),(-7.2,-5.6)),(3.4-1.9)/10.6,1.05,0.15,2.7,'door',mat='roof')
    for seg in (((-7.2,-3.0),(-7.2,-5.6)),((3.4,-5.6),(3.4,-3.0))):
        s.win(seg,0.5,0.95,1.3,3.7,mat='roof'); s.win(seg,0.5,0.95,4.4,6.2,mat='roof')
    s.box(-0.2,3.9,11.2,13.0,4.25,4.5,mat='trim')
    for u in (0.15,1.85,3.55): s.column(u,12.7,0.9,4.25,0.17)
    s.steps(((-9.6,11.2),(13.3,11.2)),0.5,w=3.0,top=0.9,n=4)
    s.dormer(-3.0,9.6,'N',8.7,w=1.7,h=1.6,depth=1.6); s.dormer(7.0,9.6,'N',8.7,w=1.7,h=1.6,depth=1.6)
    s.dormer(-1.0,-1.4,'S',8.7,w=1.7,h=1.6,depth=1.6); s.dormer(8.0,-1.4,'S',8.7,w=1.7,h=1.6,depth=1.6)
    s.chimney(10.5,1.5,9.5,12.6,0.9,mat='roof'); s.chimney(-2.5,0.5,9.5,12.4,0.9,mat='roof')
    s.band(-9.6,13.3,-3.0,11.2,0,0.9,mat='trim',off=0.08)  # granite foundation
    s.brackets(((-9.6,11.65),(13.3,11.65)),7.95,n=18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0/hip ridge 11.4m from 2.5-story form + photos; tower bellcast to 14.6 above total field.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
