#!/usr/bin/env python3
"""Meeting House Farm (100005061), Norwich, Windsor County, VT.
Evidence: Nomination Text/Photos PDFs placeholders (not digitized); substitute web sources 2026-12-30: Wikipedia/VT SHPO summary.
Evidence: c.1788 Georgian farmhouse, two stories, timber frame, hipped roof, two interior chimneys, symmetrical front with center entrance, Doric pilasters + multilight transom.
Evidence: Early 19th-century barn and later farm complex separate, not modelled.
Match: weak polygon reassigned: f1fadd79 (180m2, 18.2x9.8m rect) is Georgian farmhouse; 602m2 candidate is barn complex, rejected. Chosen f1fadd79-759d-4fa3-8f8f-d25b34d8b892 score 30.0 dist 337.2m.
Footprint problem: assumptive within farm polygon, substitute sources only; colours/bays inferred Georgian, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 87.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="100005061"; NAME='Meeting House Farm'; GERS="f1fadd79-759d-4fa3-8f8f-d25b34d8b892"
ANG=87.5; EAVE=6.0; TOTAL=8.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.3086836, 43.72816505)
FOOTPRINTS=[
 {'gersId': 'f1fadd79-759d-4fa3-8f8f-d25b34d8b892', 'version': 1, 'outline': [[-72.3086273, 43.7280812], [-72.3086173, 43.728245], [-72.3087399, 43.7282489], [-72.3087499, 43.7280851], [-72.3086273, 43.7280812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000c709b88cc01352c08d6ac7c331dd4540b59ec662c01352c0de3cd52137dd45401a5eff64c21352c08a6c8c4237dd45402bc9f08ec21352c03a9a7ee431dd4540c709b88cc01352c08d6ac7c331dd4540",-72.3086836,43.72816505)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-9.1,9.1,-4.9,4.9,0,6.0)
    s.roof_hip(-9.1,9.1,-4.9,4.9,6.0,8.8,3.1)
    # stage-2 identity/openings
    W(((-9.1,-4.9),(9.1,-4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((9.1,4.9),(-9.1,4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-9.1,4.9),(-9.1,-4.9)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((9.1,-4.9),(9.1,4.9)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-9.1,-4.9),(9.1,-4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.7)
    W(((9.1,4.9),(-9.1,4.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.7)
    W(((-9.1,4.9),(-9.1,-4.9)),[0.167, 0.5, 0.833],1.05,3.9,5.7)
    W(((9.1,-4.9),(9.1,4.9)),[0.167, 0.5, 0.833],1.05,3.9,5.7)
    s.win(((-9.1,-4.9),(9.1,-4.9)),0.5,1.25,0.25,2.85,'door')
    for u in (-4.5,4.5): s.chimney(u,0,8.2,9.8,w=0.8,mat='roof')
    s.box(-1.6,1.6,-5.9,-4.9,2.9,3.15,mat='roof')
    for u in (-1.4,1.4): s.column(u,-5.7,0,2.9,r=0.1)
    # stage-3 materials/refinement
    s.band(-9.1,9.1,-4.9,4.9,5.6,6.0,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: Doric pilasters, transom, pedimented porch (substitute-source form)
    for u in (-0.95,0.95): s.box(u-0.16,u+0.16,-5.18,-4.9,0,3.2,mat='trim')
    s.win(((-9.1,-4.9),(9.1,-4.9)),0.5,1.1,2.9,3.4,'arch')  # multilight transom
    s.box(-1.75,1.75,-6.05,-4.9,3.15,3.42,mat='trim')  # entablature
    tri('trim',(-1.75,-6.0,3.42),(1.75,-6.0,3.42),(0,-6.0,4.15))  # pediment
    for u in (-1.4,1.4):
        s.column(u,-5.7,0,3.15,r=0.17)
        s.box(u-0.24,u+0.24,-5.94,-5.46,2.8,3.15,mat='trim')
    s.rail(((-1.4,-5.7),(-1.4,-4.95)),0,0.95,n=4); s.rail(((1.4,-5.7),(1.4,-4.95)),0,0.95,n=4)
    for u in (-9.1,9.1): s.box(u-0.2,u+0.2,-5.1,-4.9,0,6.0,mat='trim')  # corner pilasters
    s.steps(((-9.1,-4.9),(9.1,-4.9)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/hip top 8.8m from 2 stories; Overture height 6.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
