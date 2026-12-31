#!/usr/bin/env python3
"""Dewey House (99001051), Hartford, Windsor County, VT.
Evidence: 2.5-story clapboard house front-gabled main block, ell, porches, attached shed, fifteen rooms (Section 7).
Evidence: 1876 footprint 2.5-story 3x3-bay front-gabled main + 2.5-story 5x2-bay east ell; roof raised, gabled/shed dormers west, east gable block added.
Evidence: One-story west porch projects 8ft street, asphalt porch roofs, stone/brick basement. Photos viewed.
Match: confident-ish (nearest 4.5m, score 35.5). Chosen ca03e3f0-52b9-47b5-b61e-dbc5ef3466f7 score 35.5 dist 4.5m.
Footprint problem: footprint merges main+ell+additions; sub-blocks modelled, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="99001051"; NAME='Dewey House'; GERS="ca03e3f0-52b9-47b5-b61e-dbc5ef3466f7"
ANG=8.6; EAVE=7.0; TOTAL=10.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.40473511, 43.641755620000005)
FOOTPRINTS=[
 {'gersId': 'ca03e3f0-52b9-47b5-b61e-dbc5ef3466f7', 'version': 2, 'outline': [[-72.4046805, 43.6417028], [-72.4046228, 43.6417092], [-72.4046425, 43.6418022], [-72.4047106, 43.6417946], [-72.404715, 43.6418155], [-72.4047727, 43.6418091], [-72.4047673, 43.6417835], [-72.4048905, 43.6417699], [-72.4048703, 43.6416741], [-72.4046789, 43.6416953], [-72.4046805, 43.6417028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000d350a49e61952c035e03d5123d24540d24d0757e51952c06bc5ed8623d245409604a8a9e51952c01cc0119326d245400dd649c7e61952c0ecdf505326d24540d74cbed9e61952c06f48a30227d245401234c1cbe71952c03a63f3cc26d2454060ff1ab5e71952c064ce33f625d2454082fdd7b9e91952c052071e8425d24540ca671e65e91952c05a187d6022d2454066385442e61952c09bbf531223d245400d350a49e61952c035e03d5123d24540",-72.40473511,43.641755620000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-12.1,3.5,-7.3,3.4,0,7.0)
    s.roof_gable(-12.1,3.5,-7.3,3.4,7.0,10.4,axis='v')
    s.walls(2.6,8.2,-6.4,6.3,0,6.6)
    s.roof_gable(2.6,8.2,-6.4,6.3,6.6,9.8,axis='u')
    # openings / identity features
    W(((-12.1,-7.3),(3.5,-7.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((3.5,3.4),(-12.1,3.4)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-12.1,3.4),(-12.1,-7.3)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((3.5,-7.3),(3.5,3.4)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-12.1,-7.3),(3.5,-7.3)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((3.5,3.4),(-12.1,3.4)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((-12.1,3.4),(-12.1,-7.3)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((3.5,-7.3),(3.5,3.4)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((2.6,-6.4),(8.2,-6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((8.2,6.3),(2.6,6.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.1)
    W(((2.6,6.3),(2.6,-6.4)),[0.25, 0.75],1.05,1.0,3.1)
    W(((8.2,-6.4),(8.2,6.3)),[0.25, 0.75],1.05,1.0,3.1)
    W(((2.6,-6.4),(8.2,-6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.3)
    W(((8.2,6.3),(2.6,6.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,6.3)
    W(((2.6,6.3),(2.6,-6.4)),[0.25, 0.75],1.05,4.0,6.3)
    W(((8.2,-6.4),(8.2,6.3)),[0.25, 0.75],1.05,4.0,6.3)
    s.win(((-12.1,3.4),(-12.1,-7.3)),0.5,1.25,0.25,2.85,'door')
    s.box(-13.9,-12.1,-5.5,-0.5,3.3,3.6,mat='roof')
    for v in (-5.3,-3,-0.7): s.column(-13.7,v,0,3.3,r=0.11)
    for v in (-4.2,0.2): s.dormer(-12.0,v,'W',7.35,w=1.85,h=2.2,depth=1.9)
    s.chimney(-4,-2,9.8,11.4,w=0.8,mat='accent')
    # materials / refinement
    s.band(-12.1,3.5,-7.3,3.4,6.5,7.0,mat='trim',off=0.1)

    # stage-5 fix: wraparound arched porch, dormers, shutters, shed
    s.box(-13.9,-12.1,-7.3,3.4,3.3,3.6,mat='roof')
    s.box(-12.1,3.5,-9.1,-7.3,3.3,3.6,mat='roof')
    s.box(-12.1,0.5,3.4,5.2,3.3,3.6,mat='roof')
    for v in (-6.9,-4.6,-2.3,0.0,2.3,3.1):
        s.box(-13.85,-13.53,v-0.16,v+0.16,0,3.3,mat='trim')
    for u in (-11.0,-8.0,-5.0,-2.0,1.0,3.1):
        s.box(u-0.16,u+0.16,-9.05,-8.73,0,3.3,mat='trim')
    for u in (-11.0,-8.0,-5.0,-2.0,0.2):
        s.box(u-0.16,u+0.16,4.85,5.17,0,3.3,mat='trim')
    for v in (-5.75,-3.45,-1.15,1.15):
        s.win(((-13.9,v-1.05),(-13.9,v+1.05)),0.5,1.75,1.2,3.25,'arch')
    for u in (-9.5,-6.5,-3.5,-0.5,2.05):
        s.win(((u-1.35,-9.12),(u+1.35,-9.12)),0.5,2.25,1.2,3.25,'arch')
    s.rail(((-13.82,-7.1),(-13.82,3.2)),0.15,1.05,n=16)
    s.rail(((-11.9,-8.98),(3.3,-8.98)),0.15,1.05,n=24)
    s.rail(((-11.9,5.08),(0.3,5.08)),0.15,1.05,n=18)
    s.brackets(((-13.9,-7.1),(-13.9,3.2)),3.3,n=14)
    s.dormer(5.4,-6.0,'S',7.2,w=1.7,h=2.0,depth=1.8)
    for v in (-4.6,-2.0,0.6):
        for h0,h1 in ((1.0,3.2),(4.2,6.7)):
            for dv in (-0.82,0.82):
                s.box(-12.2,-12.08,v+dv-0.17,v+dv+0.17,h0,h1,mat='accent')
    for v in (-7.3,3.4): s.box(3.32,3.68,v-0.18,v+0.18,0,7.0,mat='trim')
    s.band(-12.1,3.5,-7.3,3.4,0,0.75,mat='roof',off=0.1)
    s.walls(8.2,11.6,-2.5,3.5,0,3.0,mat='trim')
    s.roof_shed_u(8.2,11.6,-2.5,3.5,3.6,3.0)
    s.box(9.2,10.6,3.48,3.62,0.2,2.5,mat='accent')
    s.steps(((-14.15,-3.6),(-14.15,-0.4)),0.5,w=2.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m; Overture height 4.5m ML error ignored.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
