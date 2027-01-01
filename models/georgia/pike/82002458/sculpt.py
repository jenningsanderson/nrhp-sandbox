#!/usr/bin/env python3
""" Strickland, R. F., Company (82002458), Railroad and McLendon Sts., Concord.
Evidence: 1907 two-story brick R.F. Strickland Co. store (principal building of complex; matched footprint only): two wood/plate-glass storefronts with diffusion glass, angled east-corner Concord Bank entrance under second-floor overhang on concrete-block post, original metal canopy, corbeled string course, segmental-arch 2/2 second-floor windows with keystones, row of porthole attic ventilators, brick cornice and parapet sign 'R.F. Strickland Co.' in slate letters. Photos 1+ viewed (front/north side, rear long wall).
MATCH: score 90.0 point-in-footprint, dist 0, area 1038.3 m2, margin 61.5; 27x40 m rectangle = store depth/front width, complex outbuildings not in footprint and not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 23deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002458"; NAME='Strickland, R. F., Company'; GERS="767e4309-d524-445d-ae08-f26d38fa6561"
ANG=23; EAVE=8.6; TOTAL=11.0
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-84.43943420,33.09143592)
FOOTPRINTS=[
 {'gersId': '767e4309-d524-445d-ae08-f26d38fa6561', 'version': 2, 'outline': [[-84.4393799, 33.0916438], [-84.4396454, 33.0915606], [-84.4394845, 33.0912236], [-84.439227, 33.0913157], [-84.4393799, 33.0916438]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004441dfcc1e1c55c0caf0e9fbba8b40408fb57526231c55c0134dfb41b88b404055a69883201c55c0cb4f0537ad8b40404b21904b1c1c55c0418e9c3bb08b40404441dfcc1e1c55c0caf0e9fbba8b4040",-84.43943420,33.09143592)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-13.2,13.2,-19.8,20.2,0,EAVE)
    s.box(-13.2,13.2,-19.8,20.2,EAVE,EAVE+0.25,mat='roof')
    s.band(-13.2,13.2,-19.8,20.2,EAVE,TOTAL,mat='wall',off=0.02)  # parapet
    # Stage 2: openings/features
    F=((-13.2,-19.8),(13.2,-19.8)); Lf=((-13.2,20.2),(-13.2,-19.8)); Rt=((13.2,-19.8),(13.2,20.2)); Bk=((13.2,20.2),(-13.2,20.2))
    for t in (0.16,0.30,0.52,0.66):
        s.win(F,t,2.6,0.7,3.6)  # plate-glass storefronts
    s.win(F,0.42,1.5,0.2,3.4,'door')  # store entrance; bank entrance is angled at east corner (stage 5)
    for t in (0.07,0.15,0.23,0.31,0.63,0.71,0.79,0.87,0.94):
        s.win(F,t,1.0,5.1,7.3,'arch'); s.win(F,t,0.5,7.9,8.4,'disc')  # porthole attic ventilators
    for t in (0.44,0.53):  # paired taller centre windows/portholes, Photos 1-2
        s.win(F,t,1.25,4.75,7.45,'arch'); s.win(F,t,0.55,7.9,8.45,'disc')
    for t in (0.12,0.26,0.40,0.54,0.68,0.82,0.93):
        s.win(Lf,t,1.05,1.1,3.2,'arch'); s.win(Lf,t,0.9,5.2,7.2)  # smaller rectangular side upper windows
        s.win(Rt,t,1.05,1.1,3.2,'arch'); s.win(Rt,t,0.9,5.2,7.2)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.1,1.1,3.2,'arch'); s.win(Bk,t,0.9,5.2,7.2)
    # Stage 3: materials/refinement
    s.roof_shed_v(-12.6,12.6,-21.9,-19.8,3.25,4.15,mat='trim')  # stage-5: sloped metal canopy, no columns (Photos 1-2)
    s.band(-13.2,13.2,-19.8,20.2,4.35,4.62,mat='trim',off=0.08)  # corbeled string course
    s.box(-7.6,7.6,-20.05,-19.65,9.55,TOTAL,mat='wall')  # raised central parapet sign (brick form)
    s.box(-9.4,-7.6,-20.05,-19.65,9.55,10.25,mat='wall'); s.box(7.6,9.4,-20.05,-19.65,9.55,10.25,mat='wall')  # stepped shoulders
    s.box(-7.0,7.0,-20.14,-20.05,10.05,10.7,mat='accent')  # slate-letter sign zone, lettering not modelled
    s.seg((10.0,-19.85),(13.25,-16.6),0,4.0,mat='wall')  # angled Concord Bank corner entrance wall
    s.win(((10.0,-19.85),(13.25,-16.6)),0.5,1.7,0.1,3.5,'arch')
    s.box(12.75,13.35,-20.15,-19.55,0,4.0,mat='trim')  # concrete-block corner post under overhang
    s.box(9.8,13.4,-20.2,-16.4,3.95,4.25,mat='wall')  # second-floor overhang over angled entry
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/raised parapet sign 11.0m from two-story commercial form and photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
