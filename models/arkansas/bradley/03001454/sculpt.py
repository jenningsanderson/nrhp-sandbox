#!/usr/bin/env python3
"""Mt. Olive Rosenwald School (03001454), Bradley Rd. 45, Mt. Olive.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1927 one-storey T-shaped frame Rosenwald school, weatherboard, concrete foundation, gable roof asphalt shingles (standing-seam metal on part of auditorium wing), Colonial Revival. Front/east symmetrical facade: recessed porch with front-facing gable (vertical siding, cornice returns, octagonal attic vent) on two square posts, pair of panel doors flanked by 6/6 windows and benches, two 2/2 replacement windows each side. Classroom side-gable section north/south: two groups of three large windows each, rectangular louvered gable vents, cornice returns. Rear auditorium wing: three groups of three large windows each side, side entrances with steps and shed awnings on knee braces, rear gable vent, no rear fenestration. Photo of gable end viewed.
MATCH: nearest 7.4 m, score 32.6, margin 32.6 over 156.7 m2 neighbour 65.8 m NE; ML outline is a clear T (classroom block east, auditorium wing west) rotated ~10 deg, west of Bradley Rd 45 as described. Assumptive identity_held per brief, confidence moderate-high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="03001454"; NAME="Mt. Olive Rosenwald School"; GERS="a2c99739-534e-414d-8a17-9a2d8b4c4d30"
ANG=10; EAVE=3.6; TOTAL=6.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-92.05951895,33.42835992)
FOOTPRINTS=[
 {'gersId': 'a2c99739-534e-414d-8a17-9a2d8b4c4d30', 'version': 4, 'outline': [[-92.059401, 33.428478], [-92.0595286, 33.4284595], [-92.0595177, 33.4284074], [-92.0597026, 33.4283806], [-92.0596818, 33.4282806], [-92.0594827, 33.4283095], [-92.0594753, 33.4282737], [-92.0593619, 33.4282901], [-92.059401, 33.428478]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006116da39cd0357c01a87fa5dd8b640404e8b0b51cf0357c08c14cac2d7b640401fc25323cf0357c0a42ebe0dd6b640401d9fda2ad20357c0d49eed2cd5b64040a7ca9cd3d10357c0714111e6d1b6404061cb8690ce0357c076887fd8d2b64040de1a7d71ce0357c0539e2facd1b6404038c8da95cc0357c0ac59c235d2b640406116da39cd0357c01a87fa5dd8b64040",-92.05951895,33.42835992)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: T massing - classroom block (east) + auditorium wing (west)
    s.walls(1,13,-10,11,0,3.6); s.roof_gable(1,13,-10,11,3.6,6.2,axis='v',over=0.4)
    s.walls(-16,2,-6,5,0,3.6); s.roof_gable(-16,2,-6,5,3.6,5.8,axis='u',over=0.4)
    # Stage 2: openings
    F=seg(13,-10,13,11); N=seg(13,11,1,11); S=seg(1,-10,13,-10)
    s.win(F,0.5,1.8,0.3,2.7,'door')
    for t in (0.12,0.24,0.76,0.88): s.win(F,t,1.1,1.0,2.8)
    for t in (0.38,0.62): s.win(F,t,1.0,1.0,2.8)
    for t in (0.3,0.42,0.54,0.68,0.8,0.92): s.win(N,t,1.0,1.0,2.9); s.win(S,t,1.0,1.0,2.9)
    AN=seg(2,5,-16,5); AS=seg(-16,-6,2,-6)
    for t in (0.18,0.28,0.38,0.52,0.62,0.72,0.86,0.93,0.98): s.win(AN,t,1.0,1.0,2.9); s.win(AS,t,1.0,1.0,2.9)
    s.win(AN,0.08,1.0,0.3,2.5,'door'); s.win(AS,0.92,1.0,0.3,2.5,'door')
    # Stage 3: recessed porch, front gable, vents, awnings, steps
    s.box(11.2,13.6,-2.2,2.2,3.1,3.35,mat='roof')
    s.roof_gable(11.2,13.6,-2.2,2.2,3.35,4.6,axis='u',over=0.2)
    for v in (-1.8,1.8): s.column(13.3,v,0.3,3.1,0.14,mat='trim')
    s.win(F,0.5,0.7,3.8,4.4,'disc')
    s.win(N,0.5,0.8,4.4,5.3); s.win(S,0.5,0.8,4.4,5.3)
    s.win(seg(-16,5,-16,-6),0.5,0.8,4.2,5.0)
    s.box(-15.5,-13.5,5,6.1,2.7,2.9,mat='roof'); s.box(-15.5,-13.5,-7.1,-6,2.7,2.9,mat='roof')
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m inferred from nomination form, storeys and photo proportion; Overture height 5.115149021148682 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
