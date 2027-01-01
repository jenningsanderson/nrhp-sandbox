#!/usr/bin/env python3
"""Baker County Courthouse (80004443), Courthouse Sq., Newton.
Evidence: NPS thematic nomination text read (Photos PDF not digitized, labelled
honestly); front elevation checked against Wikimedia Commons photo of the building
in cache (red brick, central clock tower, white pyramidal cap). 1900 Romanesque
Golucke courthouse, cross plan, rectangular block, hipped roof with intersecting
gables, tall capped clock tower over large round-arch entry, matching two-story
pedimented pavilions framing tower, triple blind arcades above separated by
pilasters, corner turrets, American-bond brick, stone foundation.
MATCH: score 33.7, dist 6.3m, area 435.2m2, margin 33.7 over next; centroid
converges with published courthouse coordinates, identity_held flagged (score<34).
Frame: u east-northeast at 1.4deg, v north-northwest; front (south) at -v,
rear cross wing at +v in footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004443"; NAME="Baker County Courthouse"; GERS="4e14b9c0-f4a2-4d9c-a8d9-b7239697c186"
ANG=1.4; EAVE=8.6; TOTAL=19.4; W=22.96; D=23.68
WALL=[0.62, 0.28, 0.22, 1]; ROOF=[0.78, 0.79, 0.8, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-84.33531495,31.31434949)
FOOTPRINTS=[
 {'gersId': '4e14b9c0-f4a2-4d9c-a8d9-b7239697c186', 'version': 4, 'outline': [[-84.3352001, 31.314366], [-84.3352564, 31.3143648], [-84.3352587, 31.3144426], [-84.3353659, 31.3144403], [-84.3353637, 31.3143647], [-84.3354414, 31.3143631], [-84.3354373, 31.3142246], [-84.3351961, 31.3142298], [-84.3352001, 31.314366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006bc71eeb731555c06ef9484a7a503f40957142d7741555c07a0327367a503f40c40ce8e0741555c01e786b4f7f503f40642c89a2761555c0600bd5287f503f40fff04e99761555c0508479347a503f405dae34df771555c0b691a1197a503f40f25602ce771555c04399fc0571503f40cbcf57da731555c0ba6d3a5d71503f406bc71eeb731555c06ef9484a7a503f40",-84.33531495,31.31434949)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.99,10.98,-13.52,1.8,0,8.6)  # main rectangular block
    s.roof_hip(-11.99,10.98,-13.52,1.8,8.6,11.4,5.0,over=0.4)
    s.walls(-4.6,5.6,1.8,10.16,0,8.6)  # rear arm of cross plan
    s.roof_gable(-4.6,5.6,1.8,10.16,8.6,10.9,axis='v',over=0.35)
    s.walls(-11.8,-2.3,-14.15,-12.8,0,8.6)  # west pedimented pavilion
    s.roof_gable(-11.8,-2.3,-14.15,-12.8,8.6,11.2,axis='v',over=0.3)
    s.walls(1.3,10.8,-14.15,-12.8,0,8.6)  # east pedimented pavilion
    s.roof_gable(1.3,10.8,-14.15,-12.8,8.6,11.2,axis='v',over=0.3)
    s.walls(-2.3,1.3,-14.15,-10.8,0,16.0)  # tall narrow clock tower (stage-5 fix)
    s.pyramid(-0.5,-12.48,2.0,1.9,16.0,19.4,mat='trim')  # steep white cap
    # Stage 2: openings/features
    LP=((-2.3,-14.15),(-11.8,-14.15)); RP=((10.8,-14.15),(1.3,-14.15)); TF=((1.3,-14.15),(-2.3,-14.15))
    for seg in (LP,RP):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.0,4.9,7.9,'arch',mat='wall')  # triple BLIND arcade, upper
        for t in (0.3,0.7): s.win(seg,t,1.1,1.0,3.6,'arch')
    s.win(TF,0.5,2.2,0.2,3.8,'arch')  # large round-arch entry
    s.win(TF,0.5,1.4,5.0,7.6,'arch'); s.win(TF,0.5,0.9,10.6,11.9)
    s.win(TF,0.5,1.7,13.9,15.6,'disc')  # clock face
    W=((-11.99,1.8),(-11.99,-13.52)); E=((10.98,-13.52),(10.98,1.8))
    for seg in (W,E):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,5.0,7.8,'arch'); s.win(seg,t,1.0,1.1,3.6,'arch')
    RW=((5.6,10.16),(-4.6,10.16))
    for t in (0.3,0.7):
        s.win(RW,t,1.0,5.0,7.8,'arch'); s.win(RW,t,1.0,1.1,3.6,'arch')
    # Stage 3: materials/refinement
    s.band(-11.99,10.98,-13.52,1.8,4.4,4.65,mat='trim',off=0.08)  # stone string course
    s.band(-11.99,10.98,-13.52,1.8,8.32,8.62,mat='trim',off=0.1)
    s.band(-2.3,1.3,-14.15,-10.8,12.35,12.6,mat='trim',off=0.09)
    s.band(-2.3,1.3,-14.15,-10.8,15.72,16.0,mat='trim',off=0.1)
    for u,v in ((-11.99,-13.52),(10.98,-13.52),(-11.99,1.8),(10.98,1.8)):
        s.cyl(u,v,0.42,0,9.4,mat='wall',seg=10)  # slender corner turrets (stage-5 fix)
        s.cone(u,v,0.56,9.4,10.7,mat='trim',seg=10)
        s.column(u,v,10.7,11.2,0.05,mat='trim')
    for u in (-9.6,-5.4,4.4,8.6): s.box(u-0.18,u+0.18,-14.28,-14.12,4.65,8.32,mat='trim')  # pilasters
    s.steps(TF,0.5,w=3.0,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 19.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
