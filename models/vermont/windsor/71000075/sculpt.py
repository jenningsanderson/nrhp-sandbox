#!/usr/bin/env python3
"""Old Constitution House (71000075), Windsor, Windsor County, VT.
Evidence: Old Constitution House, 16 N Main St Windsor, state-owned museum (Section 7 form; description sparse in OCR).
Evidence: Two-story clapboard gable-roof house form from photos, five-bay front, central entrance porch, twin chimneys.
Evidence: Photos viewed; bays/colours from photos, flagged for judge.
Match: confident (named, point-in-footprint, score 115). Chosen 315eabb5-de32-41df-b8f2-167ff93fd742 score 115.0 dist 0.0m.
Footprint problem: nomination OCR description thin; form from photos+footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -88.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="71000075"; NAME='Old Constitution House'; GERS="315eabb5-de32-41df-b8f2-167ff93fd742"
ANG=-88.6; EAVE=6.4; TOTAL=9.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.3856264, 43.48422945)
FOOTPRINTS=[
 {'gersId': '315eabb5-de32-41df-b8f2-167ff93fd742', 'version': 1, 'outline': [[-72.3855597, 43.4843035], [-72.3856981, 43.484301], [-72.3856931, 43.4841554], [-72.3855547, 43.4841579], [-72.3855597, 43.4843035]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f5899702ad1852c04feb36a8fdbd454047681547af1852c0c6353e93fdbd4540beb21c32af1852c04597dccdf8bd45406cd49eedac1852c0ce4cd5e2f8bd4540f5899702ad1852c04feb36a8fdbd4540",-72.3856264,43.48422945)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.1,8.1,-5.6,5.6,0,6.4)
    s.roof_gable(-8.1,8.1,-5.6,5.6,6.4,9.4,axis='u')
    # stage-2 identity/openings
    W(((-8.1,-5.6),(8.1,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((8.1,5.6),(-8.1,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-8.1,5.6),(-8.1,-5.6)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((8.1,-5.6),(8.1,5.6)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-8.1,-5.6),(8.1,-5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((8.1,5.6),(-8.1,5.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((-8.1,5.6),(-8.1,-5.6)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    W(((8.1,-5.6),(8.1,5.6)),[0.167, 0.5, 0.833],1.05,4.0,6.0)
    s.win(((-8.1,-5.6),(8.1,-5.6)),0.5,1.25,0.25,2.85,'door')
    for u in (-4.5,4.5): s.chimney(u,0,8.8,10.4,w=0.8,mat='roof')
    # stage-3 materials/refinement
    s.band(-8.1,8.1,-5.6,5.6,5.9,6.4,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: full-width front porch, side ell, entrance surround
    s.box(-8.3,8.3,-7.35,-5.55,3.15,3.5,mat='roof')
    s.box(-8.1,8.1,-7.2,-5.6,0,0.2,mat='trim')
    for u in (-7.6,-4.6,-1.6,1.6,4.6,7.6):
        s.column(u,-7.05,0.2,3.15,r=0.15)
        s.box(u-0.22,u+0.22,-7.27,-6.83,2.8,3.15,mat='trim')
    s.rail(((-7.9,-7.05),(-0.9,-7.05)),0.2,1.05,n=12)
    s.rail(((0.9,-7.05),(7.9,-7.05)),0.2,1.05,n=12)
    s.walls(8.1,13.2,-3.1,3.1,0,3.6)  # side ell from photo
    s.roof_gable(8.1,13.2,-3.1,3.1,3.6,5.8,axis='u')
    W(((8.1,-3.1),(13.2,-3.1)),[0.3,0.7],1.0,0.9,2.8)
    W(((13.2,3.1),(8.1,3.1)),[0.3,0.7],1.0,0.9,2.8)
    W(((13.2,-3.1),(13.2,3.1)),[0.5],1.0,0.9,2.8)
    for u in (-0.92,0.92): s.box(u-0.15,u+0.15,-5.86,-5.6,0,3.05,mat='trim')
    s.box(-1.25,1.25,-5.9,-5.6,3.05,3.28,mat='trim')
    s.win(((-8.1,-5.6),(8.1,-5.6)),0.5,1.1,2.9,3.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.4m; Overture height 8.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
