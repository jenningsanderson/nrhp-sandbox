#!/usr/bin/env python3
""" Warren County Courthouse (80001259), Courthouse Sq., Warrenton.
Evidence: Neo-Classical cross-plan brick/concrete courthouse, amphi-prostyle tetrastyle in-antis facade, projecting corner pavilions, crisp white detailing on red brick, four double-door entrances, rectangular flat-arch windows both stories, interior chimneys, hipped roof with shallow octagonal dome and knobbed cupola. Photos PDF not digitized; text-only. South central portico protrusion is in footprint.
MATCH: score 90.0 point-in-footprint, dist 0, area 1022.6 m2, margin 73.3; 53.3x21.2 m outline with south portico notch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001259"; NAME='Warren County Courthouse'; GERS="c32a0d95-8601-426f-bb34-8df8d9b522a5"
ANG=0; EAVE=8.5; TOTAL=16.3
WALL=[0.6, 0.33, 0.26, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-82.66228202,33.40664648)
FOOTPRINTS=[
 {'gersId': 'c32a0d95-8601-426f-bb34-8df8d9b522a5', 'version': 3, 'outline': [[-82.6620036, 33.406785], [-82.6625718, 33.4067719], [-82.6625659, 33.4065929], [-82.6623381, 33.4065982], [-82.662338, 33.4065959], [-82.6622201, 33.4065986], [-82.6622206, 33.4066121], [-82.6619981, 33.4066172], [-82.6620036, 33.406785]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000065f558445eaa54c06ec0e78711b440401e108d9367aa54c045b7031a11b4404078fccd7a67aa54c09524743c0bb44040449957bf63aa54c065cee9680bb440407a39ecbe63aa54c006989e550bb440403f106ad061aa54c0b9cc446c0bb4404033ef82d261aa54c035d483dd0bb44040e860472d5eaa54c0dcfe4b080cb4404065f558445eaa54c06ec0e78711b44040",-82.66228202,33.40664648)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-26.6,26.4,-3.4,14.6,0,EAVE)
    s.roof_hip(-26.6,26.4,-3.4,14.6,EAVE,11.2,7.0)
    for (u0,u1) in ((-26.6,-19.5),(19.5,26.4)):  # stage-5: corner pavilions project clear of slab, cross-plan reading
        s.walls(u0,u1,-5.6,16.4,0,9.0); s.roof_hip(u0,u1,-5.6,16.4,9.0,11.5,3.0)
    s.walls(-5.2,5.8,-5.9,-3.4,0,EAVE)  # south portico block in footprint
    s.walls(-5.2,5.8,14.6,16.9,0,EAVE)  # north arm of cross plan (amphi-prostyle)
    # Stage 2: openings/features
    F=((-26.6,-3.4),(26.4,-3.4)); Bk=((26.4,14.6),(-26.6,14.6))
    for t in (0.06,0.13,0.20,0.30,0.70,0.80,0.87,0.94):
        s.win(F,t,1.25,1.3,3.7); s.win(F,t,1.25,5.1,7.5)
        s.win(Bk,t,1.25,1.3,3.7); s.win(Bk,t,1.25,5.1,7.5)
    s.win(((-5.2,-5.9),(5.8,-5.9)),0.5,2.4,0.2,3.9,'door')
    s.win(Bk,0.5,2.4,0.2,3.9,'door')
    for seg in (((-26.6,14.6),(-26.6,-3.4)),((26.4,-3.4),(26.4,14.6))):
        s.win(seg,0.5,2.2,0.2,3.9,'door')
        for t in (0.22,0.78): s.win(seg,t,1.2,1.3,3.7); s.win(seg,t,1.2,5.1,7.5)
    # Stage 3: materials/refinement
    for u in (-4.4,-1.5,1.8,4.9): s.column(u,-6.6,0.6,7.6,0.36)
    s.box(-5.6,6.2,-7.0,-3.4,7.6,8.35,mat='trim')
    s.roof_gable(-5.6,6.2,-7.0,-3.4,8.35,9.9,axis='v',over=0.15,mat='trim',gable='trim')  # pediment, not pyramid
    for u in (-4.4,-1.5,1.8,4.9): s.column(u,17.3,0.6,7.6,0.36)  # north tetrastyle (amphi-prostyle)
    s.box(-5.6,6.2,14.6,17.7,7.6,8.35,mat='trim')
    s.roof_gable(-5.6,6.2,14.6,17.7,8.35,9.9,axis='v',over=0.15,mat='trim',gable='trim')
    s.cyl(0,5.6,4.6,10.3,12.2,mat='trim',seg=8)  # stage-5: legible shallow octagonal dome drum
    s.cone(0,5.6,5.0,12.2,14.7,mat='roof',seg=8)
    s.cyl(0,5.6,0.95,14.7,15.5,mat='trim',seg=8); s.cone(0,5.6,1.15,15.5,16.05,mat='roof',seg=8)
    s.cyl(0,5.6,0.28,16.05,TOTAL,mat='trim',seg=8)  # knobbed cupola finial
    s.band(-26.6,26.4,-3.4,14.6,8.15,8.5,mat='trim',off=0.08)
    for u,v in ((-14,8),(14,8)): s.chimney(u,v,9.8,12.0,0.85)
    s.steps(((-5.6,-7.0),(6.2,-7.0)),0.5,w=5.0,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m/hip 11m/dome-cupola 16.3m from two-story form; Overture height 4.61m rejected as under-read.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
