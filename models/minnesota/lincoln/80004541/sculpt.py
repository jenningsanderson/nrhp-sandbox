#!/usr/bin/env python3
"""Lincoln County Courthouse and Jail (80004541), 319 N. Rebecca St., Ivanhoe.
Evidence: 1919 three-story Bedford limestone Neo-Classical courthouse, rectangular, symmetrical facades, first story striated bands high base, upper floors bays divided by two-story pilasters, wide frieze dentilated projecting cornice, stone parapet, central two-story projecting Ionic portico front, pediment oculus/bulls-eye surmounted by eagle, low dome over central atrium, paired corner columns. Jail (1904 red brick, dormered hip, 3-story crenelated tower) west on block - separate building, not in matched footprint. Photos courthouse front/side + jail viewed.
MATCH: score 50.7 name-sim 'Lincoln County Court', dist 7.8m, area 684m2, margin 21.0; footprint 24.5x32.9m is courthouse only (jail west excluded) - complex flagged, matched building only modelled.
Frame: u width 24.5m at -1.2deg, v depth 32.9m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004541"; NAME="Lincoln County Courthouse and Jail"; GERS="6612dc35-6351-42d1-8c06-746a4996d5ba"
ANG=-1.2; EAVE=13.2; TOTAL=14.6; W=24.5; D=32.9
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.35, 0.38, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-96.25216018, 44.46279049)
FOOTPRINTS=[
 {'gersId': '6612dc35-6351-42d1-8c06-746a4996d5ba', 'version': 1, 'outline': [[-96.2520837, 44.4629347], [-96.2523084, 44.4629371], [-96.2523111, 44.4628658], [-96.2523465, 44.4628645], [-96.252345, 44.4627204], [-96.2523098, 44.4627185], [-96.2523112, 44.4626432], [-96.2520826, 44.4626399], [-96.252082, 44.4627173], [-96.2520519, 44.4627196], [-96.2520547, 44.4627511], [-96.2520396, 44.4627535], [-96.252038, 44.46283], [-96.2520586, 44.4628284], [-96.252058, 44.4628622], [-96.2520817, 44.4628617], [-96.2520837, 44.4629347]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000b3d6ab23221058c07f57ba71413b464064a021d2251058c0734ddc85413b4640bdba74dd251058c0ecb7c02f3f3b4640a530ef71261058c05dfdd8243f3b4640c993a46b261058c095980c6c3a3b464076dd00d8251058c089601c5c3a3b4640871ae0dd251058c0c0db72e4373b464000b90e1f221058c09029c4c8373b4640427a8a1c221058c08f650b523a3b464042d94a9e211058c0ee9b56653a3b4640665309aa211058c01158946d3b3b464001d3b36a211058c0054eb6813b3b46405ad6fd63211058c0c8cd70033e3b46403ceb64ba211058c07bd404f63d3b46407eace0b7211058c0fdc68d113f3b4640e35a481b221058c015095c0d3f3b4640b3d6ab23221058c07f57ba71413b4640",-96.25216018,44.46279049)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - courthouse block (u -12..8.5), flat roof parapet, dome
    s.walls(-12,8.5,-16,16,0,EAVE)
    s.box(-12,8.5,-16,16,EAVE,TOTAL,mat='wall')
    s.box(-11.6,8.1,-15.6,15.6,TOTAL-0.04,TOTAL+0.02,mat='roof')
    s.cyl(-1.8,0,4.2,TOTAL,15.6,mat='wall',seg=16)
    s.cone(-1.8,0,4.6,15.6,17.2,seg=16)  # low dome (approx)
    E=((8.5,-16),(8.5,16)); S=((-12,-16),(8.5,-16)); N=((8.5,16),(-12,16)); Wf=((-12,16),(-12,-16))
    # Stage 2: openings - symmetrical bays, 3 floors
    for t in (0.12,0.26,0.74,0.88):
        s.win(E,t,1.3,1.2,3.6); s.win(E,t,1.3,5.6,9.4); s.win(E,t,1.3,10.2,12.6)
    s.win(E,0.5,2.2,0.3,3.8,'door'); s.win(E,0.5,2.6,5.6,9.6)
    for seg in (S,N):
        for t in (0.14,0.3,0.46,0.62,0.78,0.92):
            s.win(seg,t,1.3,1.2,3.6); s.win(seg,t,1.3,5.6,9.4); s.win(seg,t,1.3,10.2,12.6)
    for t in (0.2,0.4,0.6,0.8): s.win(Wf,t,1.2,5.6,9.4); s.win(Wf,t,1.2,10.2,12.6)
    # Stage 3: Ionic portico east, pediment+oculus, pilasters, cornice, base
    for v in (-5.2,-3.1,-1.05,1.05,3.1,5.2): s.column(10.6,v,4.2,12.4,0.42,mat='trim')
    s.box(8.5,11.2,-6.4,6.4,12.4,13.1,mat='trim')
    s.prism([(8.5,-6.4),(11.2,-6.4),(11.2,6.4),(8.5,6.4)],13.1,13.35,mat='trim',cap='trim')
    s.win(((11.2,-6.4),(11.2,6.4)),0.5,1.1,13.35,14.2,'disc')  # oculus (eagle not modelled)
    s.box(8.5,11.2,-6.4,6.4,3.9,4.2,mat='trim')
    s.steps(E,0.5,w=5.0,top=0.4,n=3)
    for u in (-9,-5.5,-2,1.5,5): s.box(u-0.4,u+0.4,-16.22,-15.95,4.4,12.8,mat='trim')
    s.band(-12,8.5,-16,16,12.85,13.2,mat='trim',off=0.14)
    s.band(-12,8.5,-16,16,0,4.3,mat='wall',off=0.08)
    s.band(-12,8.5,-16,16,4.3,4.65,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 14.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
