#!/usr/bin/env python3
"""Douglass, Robert L., House (10 S. Carson St., Fallon).
Evidence: Queen Anne house (1904), 10 S Carson St, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (historic views). 2,605 sq ft, roughly rectangular, primary facade east, free-classic wrap porch around SE corner on six Doric columns, two-story turret NE corner with hexagonal hipped roof+finial and gablets, cross-gabled/hipped complex roof (composition shingle, orig. wood shake), shallow hipped dormer over foyer, 1/1 double-hung lower, cottage windows leaded upper, stained glass south, bull's-eye/three-part gable vents, stucco lower/shingle upper walls, stone foundation, central brick chimney (north chimney replaced by pipe). Cottage Hospital/garage south is a separate contributing building, NOT modelled.
MATCH: REASSIGNED: top f1c17ab4 (990 m2, point-in, 54x18 m rectangle) rejected as merged lot/complex outline covering house+hospital+garage; chosen 7887a68f (220 m2, 5.7 m, score 34.3) irregular house footprint north of NRHP point, size-convergent with 2,605 sq ft two-story house+porch/turret; rejected 8482cb61 (329 m2 south rectangle) as Cottage Hospital block. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000822"; NAME="Douglass, Robert L., House"; GERS="7887a68f-5c33-497d-a036-c46aaa5c42ad"
ANG=0; EAVE=6.2; TOTAL=9.6
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.36, 0.3, 0.27, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-118.77668401000001, 39.47464395)
FOOTPRINTS=[
 {'gersId': '7887a68f-5c33-497d-a036-c46aaa5c42ad', 'version': 2, 'outline': [[-118.776753, 39.4745583], [-118.7766109, 39.4745561], [-118.7766088, 39.4746389], [-118.7765712, 39.4746383], [-118.7765695, 39.4747066], [-118.7766901, 39.4747084], [-118.7766911, 39.4746701], [-118.776797, 39.4746717], [-118.7767977, 39.4746459], [-118.7767508, 39.4746452], [-118.776753, 39.4745583]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000079043752b6b15dc0ce458d53bebc4340e54d34feb3b15dc004cf1841bebc43404b7265f5b3b15dc06874acf7c0bc4340fec0b057b3b15dc0ebf6a3f2c0bc43408c648f50b3b15dc00119952fc3bc434020a8644ab5b15dc07891ae3ec3bc43400866964eb5b15dc0ccf165fdc1bc434061a8c30ab7b15dc01aebd10ac2bc4340ea46b30db7b15dc01ad76432c1bc434014c9fc48b6b15dc0089a852cc1bc434079043752b6b15dc0ce458d53bebc4340",-118.77668401000001,39.47464395)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-9,7,-7.5,7.5,0,0.7,mat='trim')
    s.walls(-8.5,6.5,-7,7,0.7,6.2)
    s.cyl(6.5,5.2,2.3,0.7,6.2,seg=6)  # NE turret
    s.roof_gable(-8.5,6.5,-7,7,6.2,8.6,axis='u',over=0.55)
    s.roof_gable(-2,4,-7,7,6.2,8.3,axis='v',over=0.45)  # cross gable
    s.cone(6.5,5.2,2.75,6.2,9.2,seg=6)  # hexagonal turret roof
    s.box(6.38,6.62,5.08,5.32,9.2,9.85,mat='accent'); s.cone(6.5,5.2,0.32,9.55,10.05,seg=6)  # turret finial
    # stage-5: open wrap porch (no solid slab walls); columns/rail below carry it
    s.roof_hip(6.5,9.3,-7,1.5,3.4,4.15,1.2,over=0.35)
    for v in (-6.4,-4.2,-2.0,0.2): s.column(9.05,v,0.7,3.4,0.17); s.box(8.82,9.28,v-0.23,v+0.23,3.16,3.42,mat='trim')  # Doric capitals
    for u in (7.2,8.4): s.column(u,-6.75,0.7,3.4,0.17); s.box(u-0.23,u+0.23,-6.98,-6.52,3.16,3.42,mat='trim')
    W((6.5,-7),(6.5,1.5),[0.32],1.25,0.75,3.0,'door')
    W((6.5,-7),(6.5,7),[0.62,0.85],1.0,1.1,3.2); W((6.5,-7),(6.5,7),[0.62,0.85],1.0,3.9,5.7)
    W((-8.5,-7),(6.5,-7),[0.18,0.42,0.68,0.88],1.0,1.1,3.2); W((-8.5,-7),(6.5,-7),[0.18,0.42,0.68,0.88],1.0,3.9,5.7)
    W((-8.5,7),(6.5,7),[0.2,0.5,0.8],1.0,1.1,3.2); W((-8.5,7),(6.5,7),[0.2,0.5,0.8],1.0,3.9,5.7)
    W((-8.5,7),(-8.5,-7),[0.3,0.7],1.0,1.1,3.2); W((-8.5,7),(-8.5,-7),[0.3,0.7],1.0,3.9,5.7)
    W((8.8,3.6),(8.8,6.8),[0.5],0.95,1.1,3.2); W((8.8,3.6),(8.8,6.8),[0.5],0.95,3.9,5.7)  # turret windows
    s.band(-8.5,6.5,-7,7,3.55,3.85,mat='trim',off=0.07)  # belt course / shingle-stucco break
    s.dormer(1,7,'N',5.0,w=1.6,h=1.6,depth=1.5)  # shallow foyer dormer (stage-5 arg fix)
    s.chimney(-1,0,7.6,9.0,0.8,mat='accent')
    s.win(((6.5,-7),(6.5,7)),0.5,0.7,6.7,7.5,'disc')  # gable vent
    s.rail(((9.05,-6.8),(9.05,1.2)),0.7,1.65,n=14); s.rail(((6.7,-6.75),(9.05,-6.75)),0.7,1.65,n=5)
    s.steps(((9.3,-7),(9.3,1.5)),0.32,w=1.8,top=0.7,n=4)
    s.brackets(((9.4,-7),(9.4,1.5)),3.35,n=8)
    # stage-5: stucco lower / shingle upper break, turret bands + gablets, porch deck
    s.seg((-8.5,-7.03),(6.5,-7.03),0.7,3.55,'trim',0.02); s.seg((6.53,-7),(6.53,7),0.7,3.55,'trim',0.02)
    for h in (3.55,6.05): s.cyl(6.5,5.2,2.38,h,h+0.28,mat='trim',seg=6)
    s.box(6.5,9.35,-7,1.5,0.45,0.72,mat='trim')  # porch deck
    s.pyramid(8.55,5.2,0.55,0.75,6.35,7.35); s.pyramid(6.5,7.35,0.75,0.5,6.35,7.3)  # turret gablets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 8.6, turret finial 9.6 m from historic photo proportion (two stories+porch columns); no Overture height (3.45 m ML rejected).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
