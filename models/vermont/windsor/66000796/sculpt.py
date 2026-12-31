#!/usr/bin/env python3
"""Robbins and Lawrence Armory and Machine Shop (66000796), Windsor, Windsor County, VT.
Evidence: 3.5-story brick armory c.100x45ft rectangular, pitched slate roof, eyebrow dormers, open hexagonal wooden cupola (Section 7).
Evidence: Square brick tower at west corner with loading doors each floor; 12/12 sash with stone lintels throughout.
Evidence: Two-story brick office wing c.35x40ft gabled roof at southern corner. Photos viewed.
Match: confident (named American Precision Museum, point-in-footprint+polygon, score 120). Chosen 02a922bb-760e-4137-904c-09fe01e89848 score 120.0 dist 0.0m.
Footprint problem: footprint merges armory+office wing+tower; modelled as sub-blocks
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -35.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="66000796"; NAME='Robbins and Lawrence Armory and Machine Shop'; GERS="02a922bb-760e-4137-904c-09fe01e89848"
ANG=-35.7; EAVE=10.6; TOTAL=13.5
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.38954638, 43.47475655)
FOOTPRINTS=[
 {'gersId': '02a922bb-760e-4137-904c-09fe01e89848', 'version': 1, 'outline': [[-72.3893632, 43.4747935], [-72.3896723, 43.474956], [-72.3897966, 43.4748315], [-72.3897571, 43.4748107], [-72.3897306, 43.4748372], [-72.3894599, 43.4746948], [-72.3895177, 43.4746369], [-72.3894212, 43.4745861], [-72.3893237, 43.4746837], [-72.3894215, 43.4747351], [-72.3893632, 43.4747935]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000000591a053eb1852c03b6d8d08c6bc45400e2a1664f01852c0fd84b35bcbbc4540e345706df21852c029ce5147c7bc45409078c3c7f11852c03b25d698c6bc454007509d58f11852c04d762277c7bc45409f6637e9ec1852c067ca98ccc2bc4540a4ada5dbed1852c0c77ce5e6c0bc45409f97e546ec1852c06f51c13cbfbc4540b2c3f3adea1852c0deb87b6fc2bc4540feb62748ec1852c0b361a81ec4bc45400591a053eb1852c03b6d8d08c6bc4540",-72.38954638,43.47475655)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-21.2,9.7,-5.1,12.0,0,10.6)
    s.roof_gable(-21.2,9.7,-5.1,12.0,10.6,13.5,axis='u')
    s.walls(9.6,19.3,-9.4,4.0,0,6.4)
    s.roof_gable(9.6,19.3,-9.4,4.0,6.4,9.2,axis='v')
    # stage-2 identity/openings
    W(((-21.2,-5.1),(9.7,-5.1)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,1.2,3.8)
    W(((9.7,12.0),(-21.2,12.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,1.2,3.8)
    W(((-21.2,12.0),(-21.2,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.8)
    W(((9.7,-5.1),(9.7,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.8)
    W(((-21.2,-5.1),(9.7,-5.1)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.0,7.6)
    W(((9.7,12.0),(-21.2,12.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,5.0,7.6)
    W(((-21.2,12.0),(-21.2,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,5.0,7.6)
    W(((9.7,-5.1),(9.7,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,5.0,7.6)
    W(((-21.2,-5.1),(9.7,-5.1)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,8.6,10.4)
    W(((9.7,12.0),(-21.2,12.0)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.05,8.6,10.4)
    W(((-21.2,12.0),(-21.2,-5.1)),[0.125, 0.375, 0.625, 0.875],1.05,8.6,10.4)
    W(((9.7,-5.1),(9.7,12.0)),[0.125, 0.375, 0.625, 0.875],1.05,8.6,10.4)
    W(((9.6,-9.4),(19.3,-9.4)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((19.3,4.0),(9.6,4.0)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((9.6,4.0),(9.6,-9.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((19.3,-9.4),(19.3,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.2)
    W(((9.6,-9.4),(19.3,-9.4)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    W(((19.3,4.0),(9.6,4.0)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    W(((9.6,4.0),(9.6,-9.4)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2)
    W(((19.3,-9.4),(19.3,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.2,6.2)
    s.win(((-21.2,-5.1),(9.7,-5.1)),0.5,1.25,0.25,2.85,'door')
    s.box(-21.2,-17.3,-5.1,-1.5,0,13.6,mat='wall'); s.box(-21.5,-17.0,-5.4,-1.2,13.6,14.0,mat='roof')
    for u in (-16,-10,-4,2,8): s.dormer(u,-4.6,'S',11.0,w=1.2,h=1.2,depth=1.3)
    # stage-3 materials/refinement
    s.band(-21.2,9.7,-5.1,12.0,10.0,10.6,mat='trim',off=0.12)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: open hexagonal cupola, west tower loading doors, wing connection
    s.cyl(-6,3.5,2.1,13.1,13.7,mat='trim',seg=6)
    import math as _m
    for k in range(6):
        a=_m.radians(k*60+30); s.column(-6+1.8*_m.cos(a),3.5+1.8*_m.sin(a),13.7,15.9,r=0.16)
    s.cyl(-6,3.5,2.15,15.9,16.3,mat='trim',seg=6)
    s.cone(-6,3.5,2.6,16.3,18.5,mat='roof',seg=6)
    s.cyl(-6,3.5,0.08,18.5,19.5,mat='trim',seg=8)
    for h0 in (0.3,4.0,7.6):  # loading doors each floor, west tower
        s.win(((-21.2,-5.1),(-21.2,-1.5)),0.5,1.9,h0,h0+2.7,'door')
        s.box(-21.45,-21.2,-4.45,-2.15,h0+2.7,h0+2.95,mat='trim')
    s.band(-21.2,-17.3,-5.1,-1.5,13.1,13.6,mat='trim',off=0.14)
    s.walls(8.6,11.0,-6.2,-2.0,0,6.4)  # office wing connector bay
    s.roof_gable(8.6,11.0,-6.2,-2.0,6.4,8.0,axis='v')
    W(((8.6,-6.2),(11.0,-6.2)),[0.5],1.05,1.0,3.2)
    W(((8.6,-6.2),(11.0,-6.2)),[0.5],1.05,4.2,6.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/ridge 14.6m, cupola 18.8m; Overture height 19.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
