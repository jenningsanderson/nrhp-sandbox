#!/usr/bin/env python3
"""Fessenden, Joseph, House (02000953), Royalton, Windsor County, VT.
Evidence: Georgian/Federal house built into hillside, 2.5 stories front / 3.5 rear, symmetrical five-bay front under eave side of slate gable roof, clapboard (Section 7).
Evidence: Two large brick ridge chimneys, 12/12 sash, elaborate lintels, Tuscan door surround with pediment + semicircular transom; gable facades four bays + attic pair.
Evidence: Rear shed-roof porch on Tuscan columns, centered gable dormer rear slope; moved barns non-contributing, not modelled. Photos viewed.
Match: confident (named footprint, 1.7m, score 55.3). Chosen aad634a8-5224-4a5c-a85d-222860ce53ba score 55.3 dist 1.7m.
Footprint problem: none major: 16.6x15.2m footprint is main block; rear porch modelled projecting, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -58.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="02000953"; NAME='Fessenden, Joseph, House'; GERS="aad634a8-5224-4a5c-a85d-222860ce53ba"
ANG=-58.7; EAVE=6.4; TOTAL=8.9
WALL=[0.92, 0.9, 0.85]; ROOF=[0.4, 0.42, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.546685325, 43.8152494)
FOOTPRINTS=[
 {'gersId': 'aad634a8-5224-4a5c-a85d-222860ce53ba', 'version': 2, 'outline': [[-72.5466578, 43.8153483], [-72.5468194, 43.8152778], [-72.5467129, 43.8151505], [-72.5465512, 43.815221], [-72.5466578, 43.8153483]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000009d46ff70fc2252c0b2ac45555de8454060f4cb16ff2252c0d113e0055be8454049731a58fd2252c0b66801da56e84540bb65e2b1fa2252c09701672959e845409d46ff70fc2252c0b2ac45555de84540",-72.546685325,43.8152494)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.3,8.3,-7.6,7.6,0,6.4)
    s.roof_gable(-8.3,8.3,-7.6,7.6,6.4,8.9,axis='u')
    # stage-2 identity/openings
    W(((-8.3,-7.6),(8.3,-7.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((8.3,7.6),(-8.3,7.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-8.3,7.6),(-8.3,-7.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((8.3,-7.6),(8.3,7.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-8.3,-7.6),(8.3,-7.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((8.3,7.6),(-8.3,7.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.0)
    W(((-8.3,7.6),(-8.3,-7.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0)
    W(((8.3,-7.6),(8.3,7.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0)
    s.win(((-8.3,-7.6),(8.3,-7.6)),0.5,1.25,0.25,2.85,'door')
    s.box(-8.3,8.3,-9.2,-7.6,3.2,3.55,mat='roof')
    for u in (-7.5,-4.5,-1.5,1.5,4.5,7.5): s.column(u,-9.0,0,3.2,r=0.11)
    s.dormer(0,-7.0,'S',6.7,w=1.1,h=1.5,depth=1.5)
    # stage-3 materials/refinement
    s.band(-8.3,8.3,-7.6,7.6,5.9,6.4,mat='trim',off=0.1)
    for u in (-4.5,4.5): s.chimney(u,0,8.4,10.2,w=0.9,mat='roof')
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: front/rear corrected - Tuscan pedimented door on 5-bay front (+v),
    # columned porch stays as the documented rear porch (-v)
    front=((8.3,7.6),(-8.3,7.6))
    s.win(front,0.5,1.25,0.15,2.85,'door')
    s.win(front,0.5,1.1,2.9,3.45,'arch')  # semicircular transom
    for u in (-0.95,0.95): s.box(u-0.16,u+0.16,7.6,7.88,0,3.35,mat='trim')  # Tuscan pilasters
    s.box(-1.35,1.35,7.6,7.92,3.35,3.58,mat='trim')  # entablature
    tri('trim',(-1.35,7.9,3.58),(1.35,7.9,3.58),(0,7.9,4.2))  # pediment
    for u in (-6.64,-3.32,0,3.32,6.64):  # elaborate lintels, front both floors
        s.box(u-0.68,u+0.68,7.6,7.74,3.05,3.28,mat='trim')
        s.box(u-0.68,u+0.68,7.6,7.74,6.05,6.28,mat='trim')
    s.steps(front,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.8m from 2.5 stories; Overture height 10.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
