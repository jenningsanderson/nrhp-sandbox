#!/usr/bin/env python3
"""Root School (13000375), Norwich, Windsor County, VT.
Evidence: One-story hipped pyramidal asphalt-roof frame Colonial Revival school, 32x38ft (Section 7).
Evidence: Classically detailed 5x8ft entry porch: gable roof, full pediment, entablature on battered square Tuscan columns, concrete step walls.
Evidence: Brick chimney front roof slope, bulkhead cellar entrance west of front facade. Photos in Text PDF viewed.
Match: confident (point-in-footprint, score 90); footprint 12x9.6m matches 38x32ft. Chosen e304c033-f567-436a-8391-35e459f8f5a1 score 90.0 dist 0.0m.
Footprint problem: none major
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 33.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="13000375"; NAME='Root School'; GERS="e304c033-f567-436a-8391-35e459f8f5a1"
ANG=33.4; EAVE=3.8; TOTAL=7.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.27703547499999, 43.75622835)
FOOTPRINTS=[
 {'gersId': 'e304c033-f567-436a-8391-35e459f8f5a1', 'version': 1, 'outline': [[-72.2770068, 43.7562945], [-72.2771309, 43.756235], [-72.2770642, 43.7561622], [-72.27694, 43.7562217], [-72.2770068, 43.7562945]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000041b1ba7aba1152c085d21742cee04540820d3e83bc1152c0978bf84ecce045401d797b6bbb1152c057bc47ecc9e0454012bd8c62b91152c0440367dfcbe0454041b1ba7aba1152c085d21742cee04540",-72.27703547499999,43.75622835)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.0,6.0,-4.8,4.8,0,3.8)
    s.roof_hip(-6.0,6.0,-4.8,4.8,3.8,7.0,3.1)
    # stage-2 identity/openings
    W(((-6.0,-4.8),(6.0,-4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.3)
    W(((6.0,4.8),(-6.0,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.3)
    W(((-6.0,4.8),(-6.0,-4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((6.0,-4.8),(6.0,4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    s.win(((-6.0,-4.8),(6.0,-4.8)),0.5,1.25,0.25,2.85,'door')
    s.box(-1.2,1.2,-6.4,-4.8,2.9,3.3,mat='roof')
    for u in (-1.0,1.0): s.column(u,-6.2,0,2.9,r=0.14)
    s.pyramid(0,-5.6,1.5,1.0,3.3,4.3,mat='roof')
    s.chimney(2.5,-2.5,5.8,7.6,w=0.7,mat='roof')
    # stage-3 materials/refinement
    s.band(-6.0,6.0,-4.8,4.8,3.4,3.8,mat='trim',off=0.08)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: classical entry porch - pediment, entablature, battered columns
    s.box(-1.55,1.55,-6.65,-4.8,2.95,3.28,mat='trim')  # entablature
    tri('trim',(-1.55,-6.6,3.28),(1.55,-6.6,3.28),(0,-6.6,4.15))  # full pediment
    for u in (-1.0,1.0):  # battered square Tuscan columns (wide base, capital)
        s.box(u-0.3,u+0.3,-6.5,-5.9,0,0.75,mat='trim')
        s.column(u,-6.2,0.75,2.95,r=0.21)
        s.box(u-0.27,u+0.27,-6.47,-5.93,2.6,2.95,mat='trim')
    for u in (-1.45,1.45):  # concrete step walls
        s.box(u-0.18,u+0.18,-6.9,-4.8,0,0.75,mat='trim')
    s.steps(((-6.0,-4.8),(6.0,-4.8)),0.5,w=2.2,top=0.6,n=3)
    s.box(-5.5,-3.7,-6.3,-4.85,0,0.55,mat='roof')  # bulkhead cellar entrance
    s.box(-5.5,-3.7,-5.65,-5.5,0.55,0.72,mat='trim')
    s.box(-4.68,-4.52,-6.3,-4.85,0.5,0.66,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/hip top 7.0m; Overture height 8.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
