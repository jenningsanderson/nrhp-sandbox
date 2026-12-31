#!/usr/bin/env python3
"""Abbott Memorial Library (14001141), Pomfret, Windsor County, VT.
Evidence: Queen Anne/Colonial Revival one-story brick library, granite/terra cotta trim, modest rectangular form, raised fieldstone foundation with brownstone water table (Section 7).
Evidence: Dominating hipped roof square-butt red slate, overhanging boxed eaves, hipped dormers north/south, paired front-gabled dormers west.
Evidence: Paired classic columns with entablature, pedimented entry porch, fanlight, ornamental sash, roof cresting/acroteria. Photos in Text PDF.
Match: confident (named, point-in-footprint, score 115). Chosen c7648d5f-45f0-48ea-b9bf-535bbc389833 score 115.0 dist 0.0m.
Footprint problem: none major
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 70.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="14001141"; NAME='Abbott Memorial Library'; GERS="c7648d5f-45f0-48ea-b9bf-535bbc389833"
ANG=70.4; EAVE=4.6; TOTAL=8.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.4, 0.2, 0.18]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.53926875, 43.6651301)
FOOTPRINTS=[
 {'gersId': 'c7648d5f-45f0-48ea-b9bf-535bbc389833', 'version': 1, 'outline': [[-72.5391889, 43.6651713], [-72.5392951, 43.6651985], [-72.5393486, 43.6650889], [-72.5392424, 43.6650617], [-72.5391889, 43.6651713]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000070f72812822252c070de495524d54540285998cf832252c0946c753925d545402d89fdaf842252c0603711a221d5454076278ef2822252c03da9e5bd20d5454070f72812822252c070de495524d54540",-72.53926875,43.6651301)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.4,6.4,-4.5,4.5,0,4.6)
    s.roof_hip(-6.4,6.4,-4.5,4.5,4.6,8.2,2.9)
    # stage-2 identity/openings
    W(((-6.4,-4.5),(6.4,-4.5)),[0.125, 0.375, 0.625, 0.875],1.05,1.3,3.9)
    W(((6.4,4.5),(-6.4,4.5)),[0.125, 0.375, 0.625, 0.875],1.05,1.3,3.9)
    W(((-6.4,4.5),(-6.4,-4.5)),[0.167, 0.5, 0.833],1.05,1.3,3.9)
    W(((6.4,-4.5),(6.4,4.5)),[0.167, 0.5, 0.833],1.05,1.3,3.9)
    s.win(((-6.4,4.5),(-6.4,-4.5)),0.5,1.25,0.25,2.85,'door')
    s.box(-8.0,-6.4,-1.8,1.8,3.4,3.8,mat='roof')
    for v in (-1.5,-0.5,0.5,1.5): s.column(-7.8,v,0,3.4,r=0.13)
    s.pyramid(-7.2,0,1.2,2.2,3.8,5.2,mat='roof')
    for u in (-3.5,0,3.5): s.dormer(u,-4.0,'S',5.5,w=0.95,h=1.15,depth=1.25)
    for u in (-3.5,3.5): s.dormer(u,4.0,'N',5.5,w=0.95,h=1.15,depth=1.25)
    # stage-3 materials/refinement
    s.band(-6.4,6.4,-4.5,4.5,0,0.9,mat='trim',off=0.1); s.band(-6.4,6.4,-4.5,4.5,4.1,4.6,mat='trim',off=0.1)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: pedimented entry, fanlight, cresting/acroteria, terra-cotta trim
    tri('trim',(-8.08,-2.0,3.8),(-8.08,2.0,3.8),(-8.08,0,5.0))  # entry pediment
    s.box(-8.1,-6.4,-2.0,2.0,3.45,3.8,mat='trim')  # entablature
    s.win(((-6.4,4.5),(-6.4,-4.5)),0.5,1.15,2.9,3.55,'arch')  # fanlight
    for v in (-0.85,0.85): s.column(-7.8,v,0,3.45,r=0.15)  # paired columns
    u=-3.4
    while u<=3.4:  # ornamental cresting along the ridge
        s.box(u-0.09,u+0.09,-0.09,0.09,8.15,8.55,mat='trim'); u+=0.68
    for u in (-6.2,6.2):
        for v in (-4.3,4.3): s.box(u-0.22,u+0.22,v-0.22,v+0.22,4.6,5.25,mat='trim')  # acroteria
    s.band(-6.4,6.4,-4.5,4.5,3.85,4.12,mat='roof',off=0.11)  # terra-cotta trim band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/hip 8.2m tall single story; Overture height 8.7m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
