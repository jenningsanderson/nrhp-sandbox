#!/usr/bin/env python3
"""Cheshire County Courthouse (78000210), 12 Court St., Keene. Evidence: NPS nomination Text Section 7 + Photos PDF viewed. 1858-59 two-story brick courthouse, rusticated granite foundation, round-headed windows, three-bay east front with arcaded central entry porch on brick pillars/pilasters, granite belt course, pilastered second story with corbelling, slate hip roof bracketed cornice, decorative gable wall dormer on front slope, octagonal louvered belfry gilded roof weathervane; 1911-12 rear vault extension. Photo p1 (belfry) viewed; text+photos. MATCH: CONFIDENT: top candidate score 139.5 dist 0.0m point-in-footprint, OSM name 'Cheshire County Court House' name-sim 0.98, 666.3m2. Next candidates are the separate county courthouse/hall buildings west, rejected by name/dist. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 7.2deg. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="78000210"; NAME="Cheshire County Courthouse"; GERS="6a3f0007-99da-4062-a557-898a0c5f7206"
ANG=7.2; EAVE=9.0; TOTAL=19.0
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-72.279665736,42.934436418)
FOOTPRINTS=[{'gersId': '6a3f0007-99da-4062-a557-898a0c5f7206', 'version': 2, 'outline': [[-72.2795298, 42.9345335], [-72.2799748, 42.9344779], [-72.2799715, 42.9344635], [-72.2799499, 42.9343712], [-72.2799376, 42.9343186], [-72.279491, 42.9343745], [-72.2795011, 42.9344175], [-72.2794755, 42.9344207], [-72.2794825, 42.9344508], [-72.2794911, 42.9344879], [-72.2795183, 42.9344845], [-72.2795298, 42.9345335]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000007a50f5d0e31152c01ac231cb9e774540116d6c1beb1152c0d9aac9f89c774540f913950deb1152c021e7fd7f9c7745402f41fcb2ea1152c08229b97999774540ed3a657fea1152c0b2857bc097774540af21382ee31152c0b1db6795997745408cec9458e31152c0b1a71dfe9a774540212235ede21152c04b9af5189b7745407a53910ae31152c04bdc74159c7745407a81a32ee31152c0fd80ac4c9d7745408c48b9a0e31152c0390f27309d7745407a50f5d0e31152c01ac231cb9e774540",-72.279665736,42.934436418)
T,_th=uv_transform(ANG)

def massing():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.0,14.4,-9.0,9.0,0,EAVE)  # main block, east front at +u
    s.roof_hip(-14.0,14.4,-9.0,9.0,EAVE,12.2,7.0,over=0.45)
    s.walls(-24.2,-14.0,-7.0,3.8,0,5.2)  # 1911-12 rear vault extension, west
    s.roof_hip(-24.2,-14.0,-7.0,3.8,5.2,6.6,3.4,over=0.3)
    s.walls(14.4,15.4,-3.4,3.4,0,5.6)  # arcaded entry porch projection
    s.box(14.2,15.7,-3.7,3.7,5.6,6.0,mat='trim')
    return s
def openings(s):
    F=((14.4,-9.0),(14.4,9.0)); N=((-14.0,9.0),(14.4,9.0)); S=((14.4,-9.0),(-14.0,-9.0)); Bk=((-14.0,9.0),(-14.0,-9.0))
    for v in (-6.2,6.2):
        s.win(F,(v+9)/18,1.25,1.6,4.6,'arch'); s.win(F,(v+9)/18,1.25,5.8,8.4,'arch')
    s.win(F,0.5,1.7,0.4,4.2,'door'); s.win(F,0.5,1.5,5.8,8.4,'arch')
    for seg in (N,S):
        for t in (0.14,0.30,0.46,0.62,0.78,0.92):
            s.win(seg,t,1.2,1.6,4.6,'arch'); s.win(seg,t,1.2,5.8,8.4,'arch')
    for t in (0.3,0.7): s.win(Bk,t,1.1,5.8,8.2,'arch')
    P=((15.4,-3.4),(15.4,3.4))
    for t in (0.22,0.5,0.78): s.win(P,t,1.35,0.5,4.9,'arch')
def refinement(s):
    s.band(-14.0,14.4,-9.0,9.0,0,1.1,mat='accent',off=0.09)  # granite foundation
    s.band(-14.0,14.4,-9.0,9.0,5.05,5.45,mat='trim',off=0.10)  # belt course
    s.band(-14.0,14.4,-9.0,9.0,8.55,9.0,mat='trim',off=0.12)
    s.brackets(((14.75,-9.0),(14.75,9.0)),8.95,n=16)
    for v in (-8.7,-3.1,3.1,8.7): s.box(14.35,14.62,v-0.28,v+0.28,5.45,8.55,mat='trim')  # pilasters
    s.dormer(10.5,0,'E',9.7,w=2.2,h=1.9,depth=2.6)  # front-slope gable wall dormer (faces +u approx via E)
    # octagonal belfry: square base, louvered cyl stage, gilded cone, vane
    s.box(-2.2,2.2,-2.2,2.2,11.6,12.6,mat='trim')
    s.cyl(0,0,1.85,12.6,15.6,mat='trim',seg=8)
    for a in range(8):
        u=1.86*math.cos(a*math.pi/4); v=1.86*math.sin(a*math.pi/4)
        s.box(u-0.32,u+0.32,v-0.32,v+0.32,13.1,15.2,mat='accent')
    s.cone(0,0,2.25,15.6,18.2,mat='trim',seg=8)
    s.column(0,0,18.2,19.0,0.05,mat='accent')
    s.steps(((15.4,-3.4),(15.4,3.4)),0.5,w=3.2,top=0.45,n=3)

def build():
    s=massing(); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 19.0m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
