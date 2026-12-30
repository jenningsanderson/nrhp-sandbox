#!/usr/bin/env python3
"""Curtis, Uri B., House/Tasker L. Oddie House (Ellis St., Tonopah).
Evidence: Single-story wood frame, series of stacked gable-roofed units, asymmetrical intersecting double-pitched roof, three gabled walls at main facade each with bayed window under hipped roof, fourth bay at north intersecting gable, original 2/2 double-hung sash, recessed shed-roof entry separating south two bays (1902) from third bay (ca.1905), contemporary siding/asphalt shingles (c.1906 front photo viewed).
MATCH: REASSIGNED to avoid duplicate GERS: NRHP point identical to Boak House 82003217 whose size-exact footprint is 18ec4e8c; chosen next footprint 39d04529 14.6 m/126 m2 assumptive, flagged unverified.
Frame u at 49.92 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -6.89..6.9 m, V -4.3..4.3 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003228"; NAME='Curtis, Uri B., House/Tasker L. Oddie House'; GERS="39d04529-1f14-4d9b-8258-02fe44c5dbe5"
ANG=49.92; EAVE=3.6; TOTAL=6.1
U0,U1,V0,V1=-6.89,6.9,-4.3,4.3
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.36, 0.31, 0.27, 1]; ACCENT=[0.46, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-117.231005375, 38.063397875)
FOOTPRINTS=[
 {'gersId': '39d04529-1f14-4d9b-8258-02fe44c5dbe5', 'version': 1, 'outline': [[-117.2309145, 38.0634213], [-117.2309923, 38.0634724], [-117.2310962, 38.0633745], [-117.2310185, 38.0633233], [-117.2309145, 38.0634213]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000056b9c4dc74e5dc056af6c301e0843402e88ed93c84e5dc06d1915dd1f084340b64eb747ca4e5dc03f73d6a71c0843405891d101c94e5dc0934957fa1a084340056b9c4dc74e5dc056af6c301e084340",-117.231005375,38.063397875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,0.45,mat='accent')
    s.walls(U0,U1,V0,V1,0.45,3.6)
    s.roof_gable(U0,U1,V0,V1,3.6,5.2,axis='v',over=0.4)
    # stage 2: openings / identity features
    W(((U0,V0),(U1,V0)),[0.25, 0.5, 0.75],1.0,1.1,2.8); W(((U1,V1),(U0,V1)),[0.25, 0.5, 0.75],1.0,1.1,2.8)
    W(((U1,V0),(U1,V1)),[0.333, 0.667],1.0,1.1,2.8); W(((U0,V1),(U0,V0)),[0.333, 0.667],1.0,1.1,2.8)
    for u in [-4.2,0,4.2]:
        s.walls(u-1.7,u+1.7,V0-0.9,V0+1.2,0,3.4,sides='SEW'); s.roof_gable(u-1.7,u+1.7,V0-0.9,V0+2.2,3.4,5.2,axis='v',over=0.35)
        s.walls(u-1.1,u+1.1,V0-1.7,V0-0.9,0.5,2.9,sides='SEW'); s.roof_hip(u-1.1,u+1.1,V0-1.7,V0-0.7,2.9,3.6,0.9,over=0.25)
        W(((u-1.1,V0-1.7),(u+1.1,V0-1.7)),[0.5],1.2,1.0,2.6)
    W(((U0,V0),(U1,V0)),[0.62],1.1,0.05,2.6,'door')
    s.roof_shed_v(1.6,3.4,V0-1.6,V0,2.9,3.4)
    # stage 3: materials / refinement
    s.chimney(-4.2,1.5,4.8,6.1,0.55,mat='accent'); s.chimney(4.2,1.5,4.8,6.1,0.55,mat='accent')

    # stage 5 fix: form polish only - identity/footprint remain UNVERIFIED
    # (identical NRHP point + Ellis St. only; no cache evidence distinguishes
    # 39d04529 from Boak's size-exact 18ec4e8c, so no verification is claimed)
    for _u in [-4.2,0,4.2]:
        s.win(((_u-1.1,V0-1.7),(_u+1.1,V0-1.7)),0.5,1.25,1.0,2.6,mat='roof')
        s.band(_u-1.7,_u+1.7,V0-0.9,V0+1.2,3.28,3.45,mat='trim',off=0.10)
    s.box(1.55,3.45,V0-1.75,V0,0,0.3,mat='trim')
    s.win(((U0,V0),(U1,V0)),0.62,1.15,0.3,2.7,'door')
    s.steps(((U0,V0-1.75),(U1,V0-1.75)),0.62,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stacked gables; ridge/chimney heights from c.1906 photo, inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
