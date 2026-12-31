#!/usr/bin/env python3
"""Glimmerstone (78000253), Cavendish, Windsor County, VT.
Evidence: Glimmerstone: 1.5-story post-and-beam faced snecked ashlar gneiss/mica schist, fourteen roof gables imitation slate (Section 7).
Evidence: L-shaped main facade southwest, projecting entrance porch groin vault, chamfered posts, gabled bay oriel window, scroll bargeboards, pineapple finial.
Evidence: Two-story bay window balancing entry, steep gabled dormer Gothic windows, three paneled brick ridge chimneys. Photos viewed.
Match: confident-ish (nearest 4.4m, score 35.6). Chosen f02c5501-5deb-4fbb-ab28-f25c77e2d2ac score 35.6 dist 4.4m.
Footprint problem: fourteen gables simplified to cross-gable massing + dormer, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000253"; NAME='Glimmerstone'; GERS="f02c5501-5deb-4fbb-ab28-f25c77e2d2ac"
ANG=88.4; EAVE=4.8; TOTAL=8.0
WALL=[0.62, 0.58, 0.52]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.55, 0.3, 0.22]; TEXTURE="ashlar"
ANCHOR=(-72.6128407, 43.3829664)
FOOTPRINTS=[
 {'gersId': 'f02c5501-5deb-4fbb-ab28-f25c77e2d2ac', 'version': 1, 'outline': [[-72.6127591, 43.3830461], [-72.6128483, 43.3830479], [-72.6128506, 43.3829877], [-72.6129361, 43.3829894], [-72.6129401, 43.3828838], [-72.6128155, 43.3828813], [-72.612813, 43.382948], [-72.6127629, 43.382947], [-72.6127591, 43.3830461]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e4b4f171372752c0202e94a707b14540307a13e8382752c097a6adb607b145406015b9f1382752c09822afbd05b145406b0256583a2752c07adbf1cb05b145400cfa1c693a2752c088951b5602b14540d7be805e382752c0ffdf224102b1454013640454382752c0c808a87004b14540f0ece181372752c0f88c446804b14540e4b4f171372752c0202e94a707b14540",-72.6128407,43.3829664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-9.3,2.3,-2.3,7.8,0,4.8)
    s.roof_gable(-9.3,2.3,-2.3,7.8,4.8,8.0,axis='u')
    s.walls(-2.0,9.0,-6.4,0.9,0,4.4)
    s.roof_gable(-2.0,9.0,-6.4,0.9,4.4,7.4,axis='v')
    # openings / identity features
    W(((-9.3,-2.3),(2.3,-2.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((2.3,7.8),(-9.3,7.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((-9.3,7.8),(-9.3,-2.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((2.3,-2.3),(2.3,7.8)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-9.3,-2.3),(2.3,-2.3)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,4.6)
    W(((2.3,7.8),(-9.3,7.8)),[0.125, 0.375, 0.625, 0.875],1.05,3.8,4.6)
    W(((-9.3,7.8),(-9.3,-2.3)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    W(((2.3,-2.3),(2.3,7.8)),[0.167, 0.5, 0.833],1.05,3.8,4.6)
    W(((-2.0,-6.4),(9.0,-6.4)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((9.0,0.9),(-2.0,0.9)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-2.0,0.9),(-2.0,-6.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((9.0,-6.4),(9.0,0.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((-2.0,-6.4),(9.0,-6.4)),[0.167, 0.5, 0.833],1.05,3.6,4.3)
    W(((9.0,0.9),(-2.0,0.9)),[0.167, 0.5, 0.833],1.05,3.6,4.3)
    W(((-2.0,0.9),(-2.0,-6.4)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.3)
    W(((9.0,-6.4),(9.0,0.9)),[0.125, 0.375, 0.625, 0.875],1.05,3.6,4.3)
    s.win(((-9.3,-2.3),(2.3,-2.3)),0.4,1.25,0.25,2.85,'door')
    s.box(-6,-3,-3.8,-2.3,2.9,3.2,mat='roof')
    for u in (-5.8,-3.2): s.column(u,-3.6,0,2.9,r=0.11)
    s.dormer(0,-2.0,'S',5.6,w=1.4,h=1.6,depth=1.5)
    for u,v in ((-6,2.75),(0,2.75),(5.5,-2.75)): s.chimney(u,v,6.9,9.2,w=0.75,mat='accent')
    # materials / refinement
    s.band(-9.3,2.3,-2.3,7.8,4.4,4.8,mat='trim',off=0.08)

    # stage-5 fix: steep entrance gable + oriel + finial, arched porch,
    # two-story bay, extra steep dormers
    s.walls(-6.3,-3.0,-4.1,-2.3,0,5.4)
    s.roof_gable(-6.3,-3.0,-4.1,-2.3,5.4,8.8,axis='v',over=0.22)
    for i in range(6):
        z=5.6+i*0.52; inset=i*0.26
        s.box(-6.42+inset,-6.14+inset,-4.32,-4.08,z,z+0.34,mat='trim')
        s.box(-3.16-inset,-2.88-inset,-4.32,-4.08,z,z+0.34,mat='trim')
    s.box(-5.55,-3.75,-4.5,-4.05,3.3,5.15,mat='trim')
    s.win(((-5.55,-4.52),(-3.75,-4.52)),0.5,1.25,3.55,4.95)
    s.roof_gable(-5.7,-3.6,-4.6,-4.0,5.15,5.85,axis='v',gable='trim',over=0.1)
    s.cyl(-4.65,-4.15,0.16,8.75,9.25,mat='accent',seg=8)
    s.cone(-4.65,-4.15,0.34,9.25,9.95,mat='accent',seg=8)
    s.win(((-6.3,-4.12),(-3.0,-4.12)),0.5,1.7,0.2,3.15,'arch')
    for u in (-6.05,-3.25): s.box(u-0.17,u+0.17,-4.42,-4.08,0,3.3,mat='trim')
    s.steps(((-6.3,-4.35),(-3.0,-4.35)),0.5,w=2.0,top=0.4,n=3)
    s.cyl(5.2,-6.4,1.65,0,6.1,mat='wall',seg=12); s.cone(5.2,-6.4,2.0,6.1,7.7,mat='roof',seg=12)
    for h0,h1 in ((1.0,2.9),(3.7,5.6)):
        s.win(((4.1,-7.95),(6.3,-7.95)),0.5,1.3,h0,h1)
    s.dormer(-7.6,-2.0,'S',5.5,w=1.25,h=1.9,depth=1.5)
    s.dormer(1.2,-2.0,'S',5.5,w=1.25,h=1.9,depth=1.5)
    s.dormer(9.2,-2.8,'E',5.2,w=1.25,h=1.8,depth=1.5)
    s.dormer(-2.2,-2.8,'W',5.2,w=1.25,h=1.8,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/ridge 8.0m; Overture height 7.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
