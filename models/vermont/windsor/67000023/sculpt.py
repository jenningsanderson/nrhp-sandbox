#!/usr/bin/env python3
"""Marsh, George Perkins, Boyhood Home (67000023), Woodstock, Windsor County, VT.
Evidence: Marsh boyhood home enlarged by Billings: 3.5 stories, c.78x129ft excl. porches, mansard roof added raising a full story, large southeast wing (Section 7).
Evidence: Queen Anne appearance: numerous gables, bay windows, offsets, broad porches with lattice/spindle ornament, upper loggias, tall ornamental brick chimneys.
Evidence: Original 50x40ft two-story five-bay house core inside; caretaker cottage separate. Photos viewed.
Match: confident-ish (named, polygon-overlap, score 50.5, dist 124m is polygon centroid offset). Chosen 49eeed90-b8f7-4615-bb9d-c9d5711ca6ee score 50.5 dist 124.0m.
Footprint problem: merged mansion footprint; mansard modelled as hip + dormers, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -7.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="67000023"; NAME='Marsh, George Perkins, Boyhood Home'; GERS="49eeed90-b8f7-4615-bb9d-c9d5711ca6ee"
ANG=-7.9; EAVE=9.6; TOTAL=13.4
WALL=[0.72, 0.6, 0.48]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="shingle"
ANCHOR=(-72.518217475, 43.630138925)
FOOTPRINTS=[
 {'gersId': '49eeed90-b8f7-4615-bb9d-c9d5711ca6ee', 'version': 1, 'outline': [[-72.5179831, 43.630225], [-72.5183942, 43.6302668], [-72.5184096, 43.6301871], [-72.5182748, 43.6301734], [-72.5182968, 43.6300596], [-72.5181872, 43.6300485], [-72.5181803, 43.630084], [-72.5180138, 43.630067], [-72.5179831, 43.630225]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000005d9896a2262152c0910f7a36abd04540e9dbdd5e2d2152c096e01e95acd04540ad7b759f2d2152c0386e8cf8a9d04540d215116a2b2152c091e79f85a9d04540c66757c62b2152c0f34300cba5d045402c4da5fa292152c06a32e36da5d045409d7bb4dd292152c0ceddae97a6d045401c785a23272152c0f8a41309a6d045405d9896a2262152c0910f7a36abd04540",-72.518217475,43.630138925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-16.1,17.4,-5.6,12.0,0,9.6)
    s.box(-16.1,17.4,-5.6,12.0,9.6,12.1,mat='roof')
    s.roof_hip(-14.7,16.0,-4.2,10.6,12.1,14.1,4.2)
    s.walls(-5.1,3.8,-9.6,3.1,0,7.6)
    s.roof_gable(-5.1,3.8,-9.6,3.1,7.6,10.6,axis='v')
    # stage-2 identity/openings
    W(((-16.1,-5.6),(17.4,-5.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.4)
    W(((17.4,12.0),(-16.1,12.0)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.0,3.4)
    W(((-16.1,12.0),(-16.1,-5.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((17.4,-5.6),(17.4,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.4)
    W(((-16.1,-5.6),(17.4,-5.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.6,7.0)
    W(((17.4,12.0),(-16.1,12.0)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.6,7.0)
    W(((-16.1,12.0),(-16.1,-5.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)
    W(((17.4,-5.6),(17.4,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.0)
    W(((-16.1,-5.6),(17.4,-5.6)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,8.0,9.4)
    W(((17.4,12.0),(-16.1,12.0)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,8.0,9.4)
    W(((-16.1,12.0),(-16.1,-5.6)),[0.125, 0.375, 0.625, 0.875],1.05,8.0,9.4)
    W(((17.4,-5.6),(17.4,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,8.0,9.4)
    W(((-5.1,-9.6),(3.8,-9.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((3.8,3.1),(-5.1,3.1)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-5.1,3.1),(-5.1,-9.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((3.8,-9.6),(3.8,3.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-5.1,-9.6),(3.8,-9.6)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    W(((3.8,3.1),(-5.1,3.1)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    W(((-5.1,3.1),(-5.1,-9.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.8)
    W(((3.8,-9.6),(3.8,3.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.8)
    s.win(((-16.1,-5.6),(17.4,-5.6)),0.5,1.25,0.25,2.85,'door')
    s.cyl(15.5,-3.5,2.2,0,11.6,mat='wall',seg=12); s.cone(15.5,-3.5,2.7,11.6,14.8,mat='roof',seg=12)
    s.box(-16.1,17.4,-7.4,-5.6,3.4,3.7,mat='roof')
    for u in (-14,-8,-2,4,10,16): s.column(u,-7.2,0,3.4,r=0.12)
    for u in (-10,0,10): s.dormer(u,-5.2,'S',10.4,w=1.4,h=1.8,depth=1.6)
    for u in (-8,6): s.chimney(u,3,12.8,15.4,w=1.15,mat='wall')
    # stage-3 materials/refinement
    s.band(-16.1,17.4,-5.6,12.0,7.2,7.6,mat='trim',off=0.1)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: mansard story with dormers, bay windows, loggia tier, gables
    for u in (-13,-9.5,-6,-2.5,1,4.5,8,11.5,15):  # mansard dormers, front
        s.dormer(u,-5.35,'S',10.15,w=1.15,h=1.55,depth=1.1)
    for u in (-10,0,10):
        s.dormer(u,11.75,'N',10.15,w=1.15,h=1.55,depth=1.1)
    s.band(-16.1,17.4,-5.6,12.0,11.8,12.1,mat='trim',off=0.14)  # mansard crown
    for uc in (-12.5,12.5):  # bay windows
        s.walls(uc-1.6,uc+1.6,-6.9,-5.6,0,7.4)
        s.roof_hip(uc-1.6,uc+1.6,-6.9,-5.6,7.4,8.7,0.9)
        W(((uc-1.6,-6.9),(uc+1.6,-6.9)),[0.28,0.72],1.0,1.0,3.4)
        W(((uc-1.6,-6.9),(uc+1.6,-6.9)),[0.28,0.72],1.0,4.6,7.0)
    s.box(-16.1,17.4,-7.4,-5.6,7.0,7.3,mat='roof')  # upper loggia roof
    for u in (-14,-8,-2,4,10,16):
        s.column(u,-7.2,3.7,7.0,r=0.11)
        s.box(u-0.2,u+0.2,-7.4,-7.0,6.6,7.0,mat='trim')
    s.rail(((-15.8,-7.2),(17.0,-7.2)),3.7,4.6,n=30)
    s.rail(((-15.8,-7.2),(17.0,-7.2)),0.15,1.05,n=30)
    for uc in (-10,10):  # cross gables breaking the mansard
        tri('wall',(uc-2.2,-5.65,9.6),(uc+2.2,-5.65,9.6),(uc,-5.65,12.6))
        s.win(((uc-1.1,-5.7),(uc+1.1,-5.7)),0.5,1.0,10.1,11.9,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m/mansard top 13.4m from 3.5 stories; Overture height 14.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
