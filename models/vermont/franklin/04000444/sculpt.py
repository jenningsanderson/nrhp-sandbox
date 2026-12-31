#!/usr/bin/env python3
"""Sweat--Comings Company House (04000444), Richford, Franklin County, VT.
Evidence: 1909 two-story 3x3-bay Colonial Revival duplex, nearly square wood frame, truncated hip roof, clapboard (Section 7).
Evidence: Twin centre front entries, broad front wall dormer, full-width hip porch on half-height columns.
Evidence: Symmetrical three-bay elevations; photo confirms square duplex, porch, dormer and hip roof.
Match: reassigned within candidates: 83bedb86 square 10.6x8.6m chosen; point-in 2be75a0f fragment rejected as too small. Chosen 83bedb86-3e83-49f0-a8ba-5dcbf60ef53f score 38.5 dist 1.5m.
Footprint problem: duplicate/overlapping footprints; chosen footprint excludes porch depth
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 66.1 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.50 HELD): windowed broad front wall dormer, full-width hip porch on half-height piers with deck and rails, twin centre entries, white clapboard."""
import sys
from pathlib import Path
REF="04000444"; NAME='Sweat--Comings Company House'; GERS="83bedb86-3e83-49f0-a8ba-5dcbf60ef53f"
ANG=66.1; EAVE=6.0; TOTAL=9.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-72.6736091, 44.9962218)
FOOTPRINTS=[
 {'gersId': '83bedb86-3e83-49f0-a8ba-5dcbf60ef53f', 'version': 1, 'outline': [[-72.6735316, 44.9962498], [-72.6736322, 44.9962811], [-72.6736866, 44.9961938], [-72.673586, 44.9961625], [-72.6735316, 44.9962498]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a5b448241b2b52c0c2d20a1d857f464015223bca1c2b52c0bb0f9b23867f464038b066ae1d2b52c02ebd4747837f4640c84274081c2b52c03480b740827f4640a5b448241b2b52c0c2d20a1d857f4640",-72.6736091,44.9962218)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-5.3,5.3,-4.3,4.3,0,6.0)
    s.roof_hip(-5.3,5.3,-4.3,4.3,6.0,8.6,2.8)
    W(((-5.3,-4.3),(5.3,-4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((5.3,4.3),(-5.3,4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((-5.3,4.3),(-5.3,-4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((5.3,-4.3),(5.3,4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.0,'rect')
    W(((-5.3,-4.3),(5.3,-4.3)),[0.167, 0.5, 0.833],1.05,4.1,5.7,'rect')
    W(((5.3,4.3),(-5.3,4.3)),[0.167, 0.5, 0.833],1.05,4.1,5.7,'rect')
    W(((-5.3,4.3),(-5.3,-4.3)),[0.167, 0.5, 0.833],1.05,4.1,5.7,'rect')
    W(((5.3,-4.3),(5.3,4.3)),[0.167, 0.5, 0.833],1.05,4.1,5.7,'rect')
    s.win(((-5.3,-4.3),(5.3,-4.3)),0.38,1.25,0.25,2.85,'door')
    # full-width hip porch: deck, half-height piers, columns, rails
    s.box(-5.3,5.3,-6.1,-4.3,0,0.45,mat='trim')
    s.roof_hip(-5.3,5.3,-6.1,-4.3,3.05,4.15,1.5)
    for u in (-4.8,-2.4,0,2.4,4.8):
        s.box(u-0.34,u+0.34,-6.05,-5.45,0.45,1.65,mat='trim')  # half-height pier
        s.column(u,-5.75,1.65,3.05,r=0.13)
    s.rail(((-4.8,-5.9),(4.8,-5.9)),0.45,1.35,n=21)
    s.win(((-5.3,-4.3),(5.3,-4.3)),0.62,1.25,0.25,2.85,'door')  # twin centre entries
    # broad front wall dormer, windowed, capped
    s.box(-2.1,2.1,-4.75,-4.05,5.9,7.6,mat='trim'); s.roof_hip(-2.1,2.1,-4.75,-4.05,7.6,8.35,0.35)
    for t in (0.22,0.5,0.78): s.win(((-2.1,-4.75),(2.1,-4.75)),t,0.95,6.25,7.45)
    s.chimney(4.2,1.2,7.4,9.2,w=0.65,mat='wall'); s.band(-5.3,5.3,-4.3,4.3,5.65,6.0,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/ridge 8.6m; Overture height 6.0m matches eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
