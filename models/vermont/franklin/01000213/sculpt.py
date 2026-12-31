#!/usr/bin/env python3
"""Georgia Plain Baptist Church (01000213), Geogia, Franklin County, VT.
Evidence: 1877 High Victorian Gothic church, English-bond red brick with sandy brick accents, patterned slate roof, L-shaped main gable-front section + north ell (Section 7).
Evidence: Pointed Gothic windows/doors, large central stained-glass window, buttresses, entrance vestibule/belfry/steeple and smaller vestry/mansard-capped tower.
Evidence: Photos confirm brick Gothic church, tall steeple and ell.
Match: reassigned-confident from full Overture extract: footprint at corrected 1493 Stone Bridge Rd location; NRHP point displaced west. Chosen c68327ad-8073-40b2-9d95-a09adfa4a5ae score 0 dist Nonem.
Footprint problem: complex L footprint; tower/vestry simplified within footprint, ell merged in plan
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9.3 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.30 HELD): slender slate steeple on louvered belfry, mansard vestry tower, stepped buttresses, floating whole-complex band removed, stained glass."""
import sys
from pathlib import Path
REF="01000213"; NAME='Georgia Plain Baptist Church'; GERS="c68327ad-8073-40b2-9d95-a09adfa4a5ae"
ANG=-9.3; EAVE=6.8; TOTAL=19.0
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.15, 0.17, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-73.16578149, 44.7208015)
FOOTPRINTS=[
 {'gersId': 'c68327ad-8073-40b2-9d95-a09adfa4a5ae', 'version': 1, 'outline': [[-73.1656699, 44.7207345], [-73.1656483, 44.7208208], [-73.165786, 44.7208372], [-73.1657658, 44.7209203], [-73.1658702, 44.7209327], [-73.1659049, 44.7207967], [-73.1658837, 44.7207947], [-73.1659027, 44.7207331], [-73.1656938, 44.7207085], [-73.1656896, 44.7207365], [-73.1656699, 44.7207345]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009f9bec559a4a52c0a94c3107415c4640d5c853fb994a52c0662321db435c46409e08e23c9c4a52c0bfdeb364445c4640e67228e89b4a52c0e2c2cb1d475c464062180b9e9d4a52c0f98ed085475c4640c1ef952f9e4a52c049c8f610435c4640209caad69d4a52c0a8d02f00435c46405cb45b269e4a52c085d272fb405c464099092bba9a4a52c080b9162d405c464063528da89a4a52c04a44f817415c46409f9bec559a4a52c0a94c3107415c4640",-73.16578149,44.7208015)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-9.5,1.0,-9.0,13.2,0,6.8)
    s.roof_gable(-9.5,1.0,-9.0,13.2,6.8,11.2,axis='v')
    s.walls(1.0,10.0,-5.9,3.8,0,5.2)
    s.roof_gable(1.0,10.0,-5.9,3.8,5.2,8.6,axis='u')
    W(((-9.5,-9.0),(1.0,-9.0)),[0.167, 0.5, 0.833],1.25,1.4,5.2,'gothic')
    W(((1.0,13.2),(-9.5,13.2)),[0.167, 0.5, 0.833],1.25,1.4,5.2,'gothic')
    W(((-9.5,13.2),(-9.5,-9.0)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.25,1.4,5.2,'gothic')
    W(((1.0,-9.0),(1.0,13.2)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.25,1.4,5.2,'gothic')
    W(((1.0,-5.9),(10.0,-5.9)),[0.167, 0.5, 0.833],1.25,1.4,4.4,'gothic')
    W(((10.0,3.8),(1.0,3.8)),[0.167, 0.5, 0.833],1.25,1.4,4.4,'gothic')
    W(((1.0,3.8),(1.0,-5.9)),[0.167, 0.5, 0.833],1.25,1.4,4.4,'gothic')
    W(((10.0,-5.9),(10.0,3.8)),[0.167, 0.5, 0.833],1.25,1.4,4.4,'gothic')
    s.win(((-9.5,-9.0),(1.0,-9.0)),0.72,1.25,0.25,2.85,'door')
    # main vestibule rises to belfry + very steep slate steeple (Section 7)
    s.box(5.9,9.1,-9.0,-5.8,0,9.0,mat='wall')
    s.box(6.15,8.85,-8.85,-6.0,9.0,9.45,mat='trim')  # belt course below belfry
    s.box(6.3,8.7,-8.7,-6.3,9.45,11.6,mat='wall')  # louvered belfry level
    s.pyramid(7.5,-7.5,1.35,1.35,11.6,19.0,mat='roof')  # slender slate spire
    s.win(((5.9,-9.0),(9.1,-9.0)),0.5,1.5,0.25,3.4,'door')
    s.win(((6.3,-8.7),(8.7,-8.7)),0.5,1.15,9.7,11.35,'gothic')
    s.win(((8.7,-8.7),(8.7,-6.3)),0.5,1.15,9.7,11.35,'gothic')
    s.win(((-9.5,-9.0),(1.0,-9.0)),0.5,2.5,1.5,6.1,'gothic')  # large stained-glass window
    for u in (-8.8,-5.0,0.2):  # stepped brick buttresses, front
        s.box(u-0.42,u+0.42,-9.55,-8.9,0,2.6,mat='wall'); s.box(u-0.32,u+0.32,-9.4,-8.9,2.6,5.4,mat='wall')
    s.band(-9.5,1.0,-9.0,13.2,3.1,3.45,mat='trim',off=0.07)  # sandy-brick belt, main block only
    s.band(1.0,10.0,-5.9,3.8,3.1,3.45,mat='trim',off=0.07)  # ell belt
    s.chimney(-7.8,-6.5,7.5,10.5,w=1.0,mat='wall')
    # smaller hipped-roof vestibule + mansard-capped tower between vestry and main peak
    s.box(1.0,4.2,-9.0,-5.9,0,5.6,mat='wall'); s.roof_hip(1.0,4.2,-9.0,-5.9,5.6,7.6,1.1)
    s.win(((1.0,-9.0),(4.2,-9.0)),0.5,1.3,0.25,3.2,'door')
    s.box(3.4,5.6,-6.4,-4.2,0,9.8,mat='wall'); s.roof_hip(3.4,5.6,-6.4,-4.2,9.8,12.3,0.75)  # mansard cap
    s.win(((3.4,-6.4),(5.6,-6.4)),0.5,0.95,6.4,9.2,'gothic')
    for v in (-5.5,0.5,6.5,11.5):  # stepped side buttresses between Gothic bays
        s.box(-10.05,-9.4,v-0.4,v+0.4,0,2.6,mat='wall'); s.box(-9.9,-9.4,v-0.3,v+0.3,2.6,5.6,mat='wall')
        s.box(0.95,1.55,v-0.4,v+0.4,0,2.6,mat='wall'); s.box(0.95,1.4,v-0.3,v+0.3,2.6,5.6,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/main ridge 11.2m/steeple 15.5m from photos; Overture height 11.9m is roof/steeple-base scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
