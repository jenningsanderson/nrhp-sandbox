#!/usr/bin/env python3
"""Congregational Church of Ludlow (03001541), Ludlow, Windsor County, VT.
Evidence: 1891-92 Shingle Style church, asymmetrical 2.5 stories, wood-shingled walls, cross-gable slate roof, fieldstone foundation (Section 7).
Evidence: Steep side-gable main block, large centered cross-gable dormer, slightly tapered bell tower with open colonnaded belfry under slate bell roof.
Evidence: One-story side-gable projection, enclosed former porch, large brick ridge chimney, bank of gable windows. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 6.1m, 287m2 multi-block plan matching church+projection; named United Church footprint 198m away is same congregation's other building, rejected. Chosen 149a7c98-aa7b-4843-9977-68651a166156 score 33.9 dist 6.1m.
Footprint problem: assumptive match (score 33.9); tower position inferred at roof valley, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 84.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="03001541"; NAME='Congregational Church of Ludlow'; GERS="149a7c98-aa7b-4843-9977-68651a166156"
ANG=84.9; EAVE=5.4; TOTAL=9.6
WALL=[0.64, 0.54, 0.43]; ROOF=[0.36, 0.38, 0.42]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="shingle"
ANCHOR=(-72.69656653333332, 43.397309549999996)
FOOTPRINTS=[
 {'gersId': '149a7c98-aa7b-4843-9977-68651a166156', 'version': 1, 'outline': [[-72.6964302, 43.3973188], [-72.6964212, 43.3973958], [-72.6965302, 43.3974028], [-72.6965372, 43.3973468], [-72.6966172, 43.3973518], [-72.6966202, 43.3973228], [-72.6967132, 43.3973288], [-72.6967282, 43.3972058], [-72.6965822, 43.3971958], [-72.6965742, 43.3972618], [-72.6965262, 43.3972588], [-72.6965182, 43.3973248], [-72.6964302, 43.3973188]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000973cf94f922c52c0010baa57dbb245406e8f392a922c52c0ac4896ddddb24540496b67f3932c52c05fab4e18deb24540a29cc310942c52c0cb958b42dcb2454031f54e60952c52c0dd007d6cdcb24540e92ee46c952c52c042fa3779dbb24540422cf6f2962c52c024e18cabdbb24540dc4ce031972c52c00964c0a3d7b2454072fe81cd942c52c0e58ddd4fd7b24540310ff4ab942c52c09d798379d9b24540a873a0e2932c52c02c065960d9b24540678412c1932c52c0e3f1fe89dbb24540973cf94f922c52c0010baa57dbb24540",-72.69656653333332,43.397309549999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-12.6,1.1,0.1,12.0,0,5.4)
    s.roof_gable(-12.6,1.1,0.1,12.0,5.4,9.6,axis='u')
    s.walls(2.0,10.5,-10.9,-2.0,0,3.4)
    s.roof_gable(2.0,10.5,-10.9,-2.0,3.4,6.0,axis='v')
    s.walls(-5.3,4.3,-3.7,4.5,0,3.2)
    s.roof_gable(-5.3,4.3,-3.7,4.5,3.2,5.2,axis='u')
    # stage-2 identity/openings
    W(((-12.6,0.1),(1.1,0.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,4.2)
    W(((1.1,12.0),(-12.6,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,4.2)
    W(((-12.6,12.0),(-12.6,0.1)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((1.1,0.1),(1.1,12.0)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((2.0,-10.9),(10.5,-10.9)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((10.5,-2.0),(2.0,-2.0)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((2.0,-2.0),(2.0,-10.9)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((10.5,-10.9),(10.5,-2.0)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-5.3,-3.7),(4.3,-3.7)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((4.3,4.5),(-5.3,4.5)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-5.3,4.5),(-5.3,-3.7)),[0.25, 0.75],1.05,1.0,3.0)
    W(((4.3,-3.7),(4.3,4.5)),[0.25, 0.75],1.05,1.0,3.0)
    s.win(((-12.6,12.0),(-12.6,0.1)),0.5,1.25,0.25,2.85,'door')
    s.dormer(-6,0.6,'S',6.0,w=3.6,h=2.6,depth=2.4)
    # stage-3 materials/refinement
    s.chimney(-8,6,9.0,11.0,w=0.9,mat='roof'); s.band(-12.6,1.1,0.1,12.0,0,0.7,mat='roof',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: round tapered turret, open colonnaded belfry, bell roof
    s.cyl(-1.0,0,1.45,0,5.4,mat='wall',seg=14)
    s.cyl(-1.0,0,1.28,5.4,8.6,mat='wall',seg=14)  # taper
    s.cyl(-1.0,0,1.42,8.6,8.9,mat='trim',seg=14)
    import math as _m
    for k in range(10):  # open colonnade
        a=_m.radians(k*36); s.column(-1.0+1.18*_m.cos(a),1.18*_m.sin(a),8.9,10.9,r=0.11)
    s.cyl(-1.0,0,1.45,10.9,11.2,mat='trim',seg=14)
    s.cone(-1.0,0,1.85,11.2,13.4,mat='roof',seg=14)  # bell roof
    s.cyl(-1.0,0,0.09,13.4,14.3,mat='trim',seg=8)
    for t in (0.25,0.5,0.75):  # bank of windows in the cross-gable dormer
        s.win(((-7.8,0.6),(-4.2,0.6)),t,0.8,6.5,8.3,'arch')
    s.win(((-2.45,-0.0),(-2.45,0.0)),0.5,0.8,3.0,5.2,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/ridge 9.6m, tower 13.6m from 2.5 stories; Overture height 7.5m under-reads tower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
