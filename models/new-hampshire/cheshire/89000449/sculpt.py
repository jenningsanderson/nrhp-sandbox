#!/usr/bin/env python3
"""Adams, Dr. Daniel, House (89000449), 324 Main St., Keene.
Evidence read/viewed: NPS Section 7 + Photos (west gable facade, SW view along south facade). c.1795 2-story gable-end-to-street Federal/Greek Revival house, weatherboard, slate roof, granite foundation; west facade 5 bays both stories, 2 gable windows, projecting 1-story entrance porch with pediment; smaller 2-story ell east, then 1.5-story 3-bay garage (reworked barn) east; 6 south 2nd-story windows; three brick chimneys; basement exposed east/north.
MATCH: ASSUMPTIVE identity_held (strong convergence): chosen 42fd1d8b 502.7m2 dist7.4m score32.6, long E-W outline = main block+ell+garage amalgam east of Main St as documented. REJECTED e0b8d59e 188.0m2 dist15.2m south neighbour (too small/short for documented amalgam, wrong side).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at +5deg (stage-5) from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000449"; NAME='Adams, Dr. Daniel, House'; GERS="42fd1d8b-346e-43c7-8f18-c96990961f71"
ANG=5; EAVE=6.8; TOTAL=9.6
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.42, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.2765224, 42.9251852)
FOOTPRINTS=[
 {'gersId': '42fd1d8b-346e-43c7-8f18-c96990961f71', 'version': 4, 'outline': [[-72.276325, 42.925152], [-72.27634, 42.925269], [-72.276819, 42.925235], [-72.276803, 42.925118], [-72.276325, 42.925152]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004d840d4faf1152c01cea77616b764540e8a4f78daf1152c05680ef366f76454055fa0967b71152c0aa0eb9196e764540d21bee23b71152c0707841446a7645404d840d4faf1152c01cea77616b764540",-72.2765224,42.9251852)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: frame rotated to footprint long axis (ANG +5, was -6 crossing
    # it diagonally) and blocks re-rooted/widened to fill the amalgam
    # outline (u -23.6..15.7, v -5.4..7.9); garage lowered to 1.5 story.
    s.walls(-23.6,-12.5,-5.2,7.4,0,6.8); s.roof_gable(-23.6,-12.5,-5.2,7.4,6.8,9.6,axis='u',over=0.35)
    s.walls(-12.5,1.0,-4.4,6.6,0,6.0); s.roof_gable(-12.5,1.0,-4.4,6.6,6.0,8.4,axis='u',over=0.3)
    s.walls(1.0,15.7,-3.9,6.1,0,3.4); s.roof_gable(1.0,15.7,-3.9,6.1,3.4,5.8,axis='u',over=0.3)
    Wf=((-23.6,7.4),(-23.6,-5.2)); S=((-23.6,-5.2),(-12.5,-5.2)); N=((-12.5,7.4),(-23.6,7.4))
    for t in (0.14,0.32,0.68,0.86): s.win(Wf,t,0.95,1.1,2.9); s.win(Wf,t,0.95,4.0,5.9)
    s.win(Wf,0.5,1.15,0.15,2.9,'door'); s.win(Wf,0.5,0.95,4.0,5.9)
    for t in (0.38,0.62): s.win(Wf,t,0.8,7.2,8.6)
    # shutters (brick-brown accent) flanking west facade windows, regular
    for t in (0.14,0.32,0.5,0.68,0.86):
        v=7.4-12.6*t
        for dv in (-0.75,0.75):
            s.box(-23.78,-23.62,v+dv-0.22,v+dv+0.22,1.05,2.95,mat='accent')
            s.box(-23.78,-23.62,v+dv-0.22,v+dv+0.22,3.95,5.95,mat='accent')
    for k in range(6):
        t=(k+0.5)/6; s.win(S,t,0.9,4.0,5.8)
        if k<5: s.win(S,t,0.9,1.1,2.9); s.win(N,t,0.9,1.1,2.9); s.win(N,t,0.9,4.0,5.8)
    S2=((-12.5,-4.4),(1.0,-4.4)); N2=((1.0,6.6),(-12.5,6.6))
    for t in (0.2,0.5,0.8): s.win(S2,t,0.9,1.1,2.8); s.win(S2,t,0.9,3.9,5.6); s.win(N2,t,0.9,1.1,2.8); s.win(N2,t,0.9,3.9,5.6)
    s.win(S2,0.35,1.05,0.15,2.7,'door')
    # ell south porch (documented, was missing)
    s.box(-11.5,-1.0,-6.1,-4.4,2.85,3.05,mat='trim')
    for u in (-11.2,-8.5,-5.5,-2.5,-1.3): s.column(u,-5.9,0,2.85,0.09)
    s.rail(((-11.2,-5.9),(-1.3,-5.9)),0.1,0.95,n=14)
    # entrance porch, west (centred on facade v=1.1)
    s.box(-25.2,-23.6,-0.6,2.8,3.15,3.35,mat='trim'); s.roof_gable(-25.2,-23.6,-0.6,2.8,3.35,4.15,axis='u',over=0.15)
    s.column(-24.95,-0.35,0,3.15,0.09); s.column(-24.95,2.55,0,3.15,0.09)
    # garage three bays south
    G=((1.0,-3.9),(15.7,-3.9))
    for t in (0.2,0.5,0.8): s.win(G,t,2.6,0.15,2.9,'door')
    for t in (0.35,0.65): s.win(G,t,0.8,3.6,4.6)
    s.band(-23.6,-12.5,-5.2,7.4,6.45,6.8,mat='trim',off=0.1)
    s.band(-23.6,-12.5,-5.2,7.4,0,0.7,mat='roof',off=0.06)  # granite foundation (grey)
    # brick chimneys (accent now brick-brown, was near-black)
    s.chimney(-20.0,1.1,8.6,10.6,0.95,mat='accent'); s.chimney(-15.0,1.1,8.6,10.6,0.95,mat='accent'); s.chimney(-6.0,1.1,7.6,9.4,0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
