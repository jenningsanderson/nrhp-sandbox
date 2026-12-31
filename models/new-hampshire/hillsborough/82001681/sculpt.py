#!/usr/bin/env python3
"""Cragin, Daniel, Mill (82001681), W of Wilton at Jct. of Davisville Rd. and Burton Hwy., Wilton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Connected mill complex 1817-late additions: original mortise-tenon on brick/stone, later dormer, late-19c first addition brick foundation, massive 70ft 1891 chimney + smaller brick chimney, sawmill addition pre-1902 dry stone, printing shop top floor, veneer/metal-lathe/kiln/gas-engine smaller additions, barn across stream excluded. Photos: garage/lumber shed/barns (separate) and SW view main mill NE elevation over pond - multi-gable shingled/clapboard blocks, many multi-pane windows, tall chimney.
MATCH: assumptive reassigned: REJECT top ddb01433 46m2 shed/garage dist21 and 4f10bc2c 124m2 barn dist22 (too small for complex); chosen 0ff25780 score1.3 dist38.7 area851 NW connected-complex footprint, size/form convergence in 25-50m band; identity_held=true. GERS 0ff25780-190d-46fa-a7ac-5e11cbf77db7 v2 score1.3 dist38.7m area851.0m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at 4.8deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 7.0m total 21.3m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="82001681"; NAME='Cragin, Daniel, Mill'; GERS="0ff25780-190d-46fa-a7ac-5e11cbf77db7"
ANG=4.8; EAVE=7.0; TOTAL=21.3
WALL=[0.55, 0.45, 0.36, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.5, 0.28, 0.22, 1]; TEXTURE="shingle-wall"
ANCHOR=(-71.78875415, 42.856639707142854)
FOOTPRINTS=[{'gersId': '0ff25780-190d-46fa-a7ac-5e11cbf77db7', 'version': 2, 'outline': [[-71.788648, 42.856729], [-71.788827, 42.856709], [-71.7888368, 42.856756], [-71.7890091, 42.8567367], [-71.7889786, 42.8565906], [-71.7889466, 42.8565942], [-71.7889301, 42.8565146], [-71.7887546, 42.8565343], [-71.7887728, 42.8566217], [-71.7887246, 42.8566271], [-71.7887086, 42.85655], [-71.7883773, 42.8565871], [-71.7884042, 42.856716], [-71.7886398, 42.8566896], [-71.788648, 42.856729]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000009203763579f251c07444be4ba96d4540eacc3d247cf251c02d98f8a3a86d45406778584d7cf251c06d533c2eaa6d4540c52f06207ff251c038e4558ca96d45409b0f19a07ef251c0cf87c2c2a46d45409652e1197ef251c0be78f5e0a46d45401f95acd47df251c0f4c53945a26d454074e492f47af251c07d337beaa26d45405cfee8407bf251c09f45a5c7a56d45403ea3be767af251c004aff1f4a56d4540bcc4a2337af251c0c4b12e6ea36d4540291a10c674f251c0765666a5a46d4540dcc1e33675f251c0dffab0dea86d4540bc54111379f251c063693b01a86d45409203763579f251c07444be4ba96d4540",-71.78875415,42.856639707142854)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-19,-8,-12,12,0,7.0); s.roof_gable(-19,-8,-12,12,7.0,10.2,axis='v',over=0.35)
    s.walls(-8,3,-10.2,8.2,0,6.4); s.roof_gable(-8,3,-10.2,8.2,6.4,9.4,axis='u',over=0.35)  # first addition, offset plan
    s.walls(3,12,-11.4,6.2,0,5.8); s.roof_gable(3,12,-11.4,6.2,5.8,8.6,axis='v',over=0.3)  # sawmill, projecting south
    s.walls(12,24,-7.2,5.5,0,5.2); s.roof_gable(12,24,-7.2,5.5,5.2,7.8,axis='u',over=0.3)  # printing-shop range
    s.walls(24,29.5,-8.6,3.8,0,4.4); s.roof_gable(24,29.5,-8.6,3.8,4.4,6.6,axis='v',over=0.3)  # kiln/smaller addition, stepped down
    s.walls(-4,2,8.2,11.6,0,3.6); s.roof_shed_v(-4,2,8.2,11.6,4.4,3.6,over=0.2)  # veneer/gas-engine shed, north
    s.walls(14,20,5.5,9.2,0,3.2); s.roof_shed_v(14,20,5.5,9.2,4.0,3.2,over=0.2)  # metal-lathe shed

    for u in (-16,-13,-10):
        s.win(((-19,-12),(-8,-12)),(u+19)/11,1.0,1.2,3.4); s.win(((-19,-12),(-8,-12)),(u+19)/11,1.0,4.2,6.3)
    for u in (-5,-2,1):
        s.win(((-8,-10.2),(3,-10.2)),(u+8)/11,1.3,1.1,3.3); s.win(((-8,-10.2),(3,-10.2)),(u+8)/11,1.3,4.0,6.0)
    for u in (14,17,20,23):
        s.win(((12,-7.2),(24,-7.2)),(u-12)/12,1.35,1.0,3.2); s.win(((12,-7.2),(24,-7.2)),(u-12)/12,1.35,3.7,5.0)
    for u in (25.5,28): s.win(((24,-8.6),(29.5,-8.6)),(u-24)/5.5,1.2,1.0,3.0)
    for u in (-16,-13,-10,-5,-2,1,6,9):  # dense multi-pane north elevation
        s.win(((-19,12),(12,12)) if u<-8 else ((-8,8.2),(12,8.2)),(u+19)/31 if u<-8 else (u+8)/20,1.3,1.2,3.4); s.win(((-19,12),(12,12)) if u<-8 else ((-8,8.2),(12,8.2)),(u+19)/31 if u<-8 else (u+8)/20,1.3,4.1,6.1)
    for v in (-5,-1,3): s.win(((29.5,3.8),(29.5,-8.6)),(3.8-v)/12.4,1.25,1.0,3.0)  # east end
    for u in (5,7.5,10): s.win(((3,-11.4),(12,-11.4)),(u-3)/9,1.35,1.0,3.3); s.win(((3,-11.4),(12,-11.4)),(u-3)/9,1.35,3.9,5.5)
    for v in (-8,-3,2,7):
        s.win(((-19,12),(-19,-12)),(12-v)/24,1.0,1.2,3.4); s.win(((-19,12),(-19,-12)),(12-v)/24,1.0,4.2,6.3)
    s.win(((-8,-10.2),(3,-10.2)),0.5,1.6,0.2,3.2,'door')
    s.win(((12,-7.2),(24,-7.2)),0.12,2.2,0.2,3.4,'door')

    s.box(7.2,10.4,4.4,7.6,0,2.2,mat='accent')  # 70ft chimney square base, attached to sawmill north wall
    s.cyl(8.8,6.0,1.15,0,21.3,mat='accent',seg=14); s.cyl(8.8,6.0,1.38,20.4,21.3,mat='trim',seg=14)  # attached 70 ft (21.3 m) stack
    s.chimney(-13,4,8.5,11.6,0.9,mat='accent')
    s.dormer(-13.5,-8.5,'S',7.6,w=1.6,h=1.5,depth=1.6); s.dormer(-2,-6.5,'S',6.9,w=1.5,h=1.4,depth=1.5)
    s.band(-19,3,-12,12,0,0.8,mat='accent',off=0.08)
    s.box(-1,3,-13.2,-11,0,3.4,mat='wall'); s.roof_shed_v(-1,3,-13.2,-11,3.4,4.0,over=0.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 21.3m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
