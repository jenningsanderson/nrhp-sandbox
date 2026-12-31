#!/usr/bin/env python3
"""Ludlow Graded School (79000276), Ludlow, Windsor County, VT.
Evidence: Former graded school: 2.5-story wood-frame clapboard main block perpendicular street, three-bay gable front/four-bay west, similarly scaled ell rear east (Section 7).
Evidence: Intersecting gable roofs slate (asbestos west slope main), exterior brick chimney south gable peak.
Evidence: Two-stage square bell tower mansard roof removed 1940s, not modelled; small concrete-block ell southwest. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 16.4m, 356m2 L-plan main+ell; named Black River Academy footprint adjacent rejected (separate ref). Chosen c7d8d63f-3a48-4db9-b625-d0e0229f121b score 23.6 dist 16.4m.
Footprint problem: assumptive match (score 23.6); shared lot with Academy, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -9.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="79000276"; NAME='Ludlow Graded School'; GERS="c7d8d63f-3a48-4db9-b625-d0e0229f121b"
ANG=-9.6; EAVE=7.0; TOTAL=10.2
WALL=[0.92, 0.9, 0.85]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="clapboard"
ANCHOR=(-72.69705551, 43.39679795)
FOOTPRINTS=[
 {'gersId': 'c7d8d63f-3a48-4db9-b625-d0e0229f121b', 'version': 2, 'outline': [[-72.6970509, 43.3968592], [-72.6971944, 43.396877], [-72.6972222, 43.3967584], [-72.69711, 43.3967445], [-72.6971183, 43.3967093], [-72.6969448, 43.3966878], [-72.6969185, 43.3968002], [-72.6969805, 43.3968078], [-72.6969677, 43.3968627], [-72.6970478, 43.3968726], [-72.6970509, 43.3968592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006ec9607b9c2c52c0f18e4248ccb2454014bd42d59e2c52c06ec493ddccb24540e4c2dc499f2c52c0e734b0fac8b24540bbed42739d2c52c0162f1686c8b245405cfc12969d2c52c070c2ce5ec7b2454081c75cbe9a2c52c071dc73aac6b245408d5e0d509a2c52c0ec055559cab24540c85c19549b2c52c01be61599cab245409377691e9b2c52c04ac09e65ccb24540ec2f606e9c2c52c0d9d6aab8ccb245406ec9607b9c2c52c0f18e4248ccb24540",-72.69705551,43.39679795)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-12.6,-0.8,-6.6,8.2,0,7.0)
    s.roof_gable(-12.6,-0.8,-6.6,8.2,7.0,10.2,axis='v')
    s.walls(-3.4,10.9,-10.5,2.1,0,6.6)
    s.roof_gable(-3.4,10.9,-10.5,2.1,6.6,9.6,axis='u')
    # openings / identity features
    W(((-12.6,-6.6),(-0.8,-6.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-0.8,8.2),(-12.6,8.2)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-12.6,8.2),(-12.6,-6.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-0.8,-6.6),(-0.8,8.2)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-12.6,-6.6),(-0.8,-6.6)),[0.167, 0.5, 0.833],1.05,4.4,6.6)
    W(((-0.8,8.2),(-12.6,8.2)),[0.167, 0.5, 0.833],1.05,4.4,6.6)
    W(((-12.6,8.2),(-12.6,-6.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.6)
    W(((-0.8,-6.6),(-0.8,8.2)),[0.125, 0.375, 0.625, 0.875],1.05,4.4,6.6)
    W(((-3.4,-10.5),(10.9,-10.5)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((10.9,2.1),(-3.4,2.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((-3.4,2.1),(-3.4,-10.5)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((10.9,-10.5),(10.9,2.1)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-3.4,-10.5),(10.9,-10.5)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2)
    W(((10.9,2.1),(-3.4,2.1)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2)
    W(((-3.4,2.1),(-3.4,-10.5)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    W(((10.9,-10.5),(10.9,2.1)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    s.win(((-0.8,8.2),(-12.6,8.2)),0.5,1.25,0.25,2.85,'door')
    s.chimney(-6.7,-6.1,7.2,10.9,w=0.95,mat='accent')
    s.box(-8.6,-4.8,8.2,9.8,3.1,3.4,mat='roof')
    for u in (-8.4,-5): s.column(u,9.6,0,3.1,r=0.11)
    # materials / refinement
    s.band(-12.6,-0.8,-6.6,8.2,6.5,7.0,mat='trim',off=0.1)

    # stage-5 fix: gabled entrance porch, regular sash, block ell, chimney
    s.roof_gable(-8.8,-4.6,8.2,10.0,3.4,4.7,axis='v',gable='trim',over=0.12)
    for u in (-8.45,-7.2,-5.9,-4.95): s.column(u,9.75,0,3.4,r=0.13)
    s.rail(((-8.6,9.85),(-4.8,9.85)),0.15,1.05,n=9)
    s.steps(((-8.6,10.05),(-4.8,10.05)),0.5,w=2.2,top=0.45,n=3)
    s.win(((-0.8,8.22),(-12.6,8.22)),0.5,1.5,2.9,3.7,'arch')
    for t in (0.25,0.75):
        for h0,h1 in ((1.0,3.2),(4.4,6.6)):
            s.win(((-12.6,8.2),(-0.8,8.2)),t,1.0,h0,h1)
    for t in (0.25,0.5,0.75):
        for h0,h1 in ((1.0,3.2),(4.4,6.6)):
            s.win(((-12.62,8.2),(-12.62,-6.6)),t,1.0,h0,h1)
    s.walls(-12.6,-8.2,-10.6,-6.6,0,3.1,mat='trim')
    s.roof_shed_v(-12.6,-8.2,-10.6,-6.6,3.35,2.95)
    for h in (0.8,1.6,2.4): s.band(-12.6,-8.2,-10.6,-6.6,h,h+0.14,mat='accent',off=0.06)
    s.win(((-12.6,-10.62),(-8.2,-10.62)),0.5,1.1,0.2,2.6,'door')
    s.band(-12.6,-0.8,-6.6,8.2,0,0.6,mat='accent',off=0.09)
    for u,v in ((-12.6,-6.6),(-0.8,-6.6),(-12.6,8.2),(-0.8,8.2)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,0,7.0,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.2m; Overture height 5.6m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
