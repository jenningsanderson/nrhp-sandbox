#!/usr/bin/env python3
"""Washington School (1901 N. White St., North Las Vegas).
Evidence: Washington School (1930s, 1901 N White St, North Las Vegas). NPS Text + Photos 1-2 viewed: one-story symmetrical cruciform two-classroom, basically rectangular 25x85 ft, stepped projecting entry + rear restroom wing, concrete foundation/block walls, Moderne pilasters, flat roof behind parapet asphalt, central paired metal doors in projecting frontispiece with stepped reveals, steel windows 8-lite casement/awning/fixed, concrete band courses cornice/parapets. Portable/frame rear buildings not modelled.
MATCH: ACCEPT assumptive: score 21.7 (<34) but nearest footprint 18.3 m (<=25 m), 252.3 m2, 25.6x12.3 m vs documented 85x25 ft (25.9x7.6 m) plus entry/restroom projections; all other candidates >400 m away, margin 21.7. Anchor unverified.
Frame u at -89 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000120"; NAME='Washington School'; GERS="5ae2c6b9-c172-46d4-9d7d-4b3bfc4a69c3"
ANG=-89; EAVE=4.4; TOTAL=5.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="ashlar"
ANCHOR=(-115.13230658333333, 36.19549791666667)
FOOTPRINTS=[
 {'gersId': '5ae2c6b9-c172-46d4-9d7d-4b3bfc4a69c3', 'version': 2, 'outline': [[-115.132261, 36.195526], [-115.132262, 36.195615], [-115.13235, 36.195614], [-115.13235, 36.195567], [-115.132377, 36.195566], [-115.132375, 36.195434], [-115.132351, 36.195435], [-115.13235, 36.195383], [-115.132262, 36.195383], [-115.132263, 36.195463], [-115.132239, 36.195463], [-115.132239, 36.195526], [-115.132261, 36.195526]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000005262d7f676c85cc044c2f7fe061942403a2009fb76c85cc0b3cd8de9091942400a68226c78c85cc0e3512ae1091942400a68226c78c85cc0a296e65608194240876f61dd78c85cc0d21a834e08194240b6f3fdd478c85cc0634337fb03194240f225547078c85cc034bf9a03041942400a68226c78c85cc0e198654f021942403a2009fb76c85cc0e198654f0219424022de3aff76c85cc0fd497cee041942405e10919a76c85cc0fd497cee041942405e10919a76c85cc044c2f7fe061942405262d7f676c85cc044c2f7fe06194240",-115.13230658333333,36.19549791666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-13.0,13.0,-6.3,6.3,0,0.5,mat='trim')
    s.walls(-12.8,12.8,-3.8,3.8,0.5,4.4)  # 85x25 ft main block
    s.walls(-2.6,2.6,3.8,6.1,0.5,4.9,sides='NESW')  # projecting entry frontispiece, E
    s.walls(-2.2,2.2,-6.1,-3.8,0.5,4.2,sides='NESW')  # rear restroom wing, W
    s.box(-13.05,13.05,-4.05,4.05,4.4,4.75,mat='trim')  # parapet cap
    s.box(-12.6,12.6,-3.6,3.6,4.35,4.55,mat='roof')
    W((-2.6,6.1),(2.6,6.1),[0.5],1.9,0.5,3.3,'door')  # paired metal doors
    W((-12.8,3.8),(-2.6,3.8),[0.22,0.55,0.85],1.7,1.5,3.9)
    W((2.6,3.8),(12.8,3.8),[0.18,0.5,0.82],1.7,1.5,3.9)
    W((-12.8,-3.8),(12.8,-3.8),[0.12,0.3,0.5,0.7,0.88],1.6,1.5,3.9)
    W((12.8,-3.8),(12.8,3.8),[0.5],1.5,1.5,3.9)
    W((-12.8,3.8),(-12.8,-3.8),[0.5],1.5,1.5,3.9)
    for i in range(7):
        u=-11.4+i*3.8; s.box(u-0.3,u+0.3,3.65,4.05,0.5,4.4,mat='trim')  # Moderne pilasters E
        s.box(u-0.3,u+0.3,-4.05,-3.65,0.5,4.4,mat='trim')
    s.band(-12.8,12.8,-3.8,3.8,3.95,4.25,mat='trim',off=0.07)  # cornice band
    s.steps(((-2.6,6.1),(2.6,6.1)),0.5,w=2.6,top=0.5,n=3)

    # Stage-5 fix: cruciform entry/restroom projections, Moderne pilasters with
    # caps, stepped entry reveals, band courses, 8-lite steel window rhythm.
    # Assumptive-anchor flag retained.
    for (half,h1) in [(2.6,4.9),(2.05,5.1),(1.5,5.3)]:
        s.box(-half,half,5.95,6.25,h1-0.28,h1,mat='trim')  # stepped frontispiece parapet
    for u in (-1.55,1.55):
        s.box(u-0.28,u+0.28,5.9,6.22,0.5,3.9,mat='trim')  # stepped entry reveals
    for i in range(7):
        u=-11.4+i*3.8
        s.box(u-0.42,u+0.42,3.6,4.1,4.05,4.4,mat='accent')  # pilaster caps
        s.box(u-0.42,u+0.42,-4.1,-3.6,4.05,4.4,mat='accent')
    s.band(-12.8,12.8,-3.8,3.8,1.05,1.32,mat='trim',off=0.07)  # lower band course
    for u in (-10.9,-7.5,-4.1,4.1,7.5,10.9):
        for du in (-0.42,0.0,0.42):
            s.box(u+du-0.04,u+du+0.04,3.72,3.9,1.5,3.9,mat='trim')  # 8-lite mullions, E
        s.box(u-0.8,u+0.8,3.72,3.9,2.62,2.78,mat='trim')
    W((-2.2,-6.1),(2.2,-6.1),[0.5],1.1,0.5,2.9,'door')  # restroom-wing door, W
    W((-2.2,-6.1),(2.2,-6.1),[0.16,0.84],0.8,1.7,3.4)
    s.box(-2.45,2.45,-6.35,-3.55,4.2,4.48,mat='trim')  # restroom-wing parapet cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet/eave 4.4 m, stepped frontispiece 5.3 m (stage-5) (tall one-story classrooms); Overture height 2.20 m rejected as ML error.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
