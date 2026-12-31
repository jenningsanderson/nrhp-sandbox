#!/usr/bin/env python3
"""Blaisdell, Augustus and Laura, House (13001132), Chester, Windsor County, VT.
Evidence: 2.75-story wood-frame gable-front Greek Revival/Italianate house, 5x4-bay main block, slate roof, weatherboard (Section 7).
Evidence: Two-story 6x1-bay rear wing with open two-story shed-roof porch on turned posts along south elevation.
Evidence: Single-story flat-roof Italianate front porch on square columns, recessed central entry, blind round-arched gable window, paired central windows, peaked window caps. Photos in Text PDF.
Match: confident (named, point-in-footprint, score 107.6). Chosen 83ea3d13-1ad8-4010-a27a-78ed76fc8d5d score 107.6 dist 0.0m.
Footprint problem: footprint L-plan merges main+wing; porches modelled projecting, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 36.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="13001132"; NAME='Blaisdell, Augustus and Laura, House'; GERS="83ea3d13-1ad8-4010-a27a-78ed76fc8d5d"
ANG=36.5; EAVE=7.6; TOTAL=10.8
WALL=[0.92, 0.9, 0.85]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.59006695, 43.26728321666667)
FOOTPRINTS=[
 {'gersId': '83ea3d13-1ad8-4010-a27a-78ed76fc8d5d', 'version': 1, 'outline': [[-72.5900794, 43.2673061], [-72.590195, 43.2672435], [-72.5901185, 43.2671685], [-72.5899083, 43.2672824], [-72.590003, 43.267375], [-72.5900975, 43.2673238], [-72.5900794, 43.2673061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000c54263dcc32552c0bac2161637a24540d0d03fc1c52552c0c748f60835a24540ef906280c42552c0bc02d19332a24540e508be0ec12552c0f065474f36a24540ae62f19bc22552c04e62105839a24540e3fc4d28c42552c0a23891aa37a24540c54263dcc32552c0bac2161637a24540",-72.59006695,43.26728321666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.0,0.7,-7.7,2.6,0,7.6)
    s.roof_gable(-11.0,0.7,-7.7,2.6,7.6,10.8,axis='v')
    s.walls(0.7,10.3,-7.7,5.1,0,6.2)
    s.roof_gable(0.7,10.3,-7.7,5.1,6.2,7.9,axis='u')
    # stage-2 identity/openings
    W(((-11.0,-7.7),(0.7,-7.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((0.7,2.6),(-11.0,2.6)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,2.9)
    W(((-11.0,2.6),(-11.0,-7.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((0.7,-7.7),(0.7,2.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-11.0,-7.7),(0.7,-7.7)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,5.9)
    W(((0.7,2.6),(-11.0,2.6)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,5.9)
    W(((-11.0,2.6),(-11.0,-7.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.9)
    W(((0.7,-7.7),(0.7,2.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.9)
    W(((-11.0,-7.7),(0.7,-7.7)),[0.125, 0.375, 0.625, 0.875],1.05,6.6,7.5)
    W(((0.7,2.6),(-11.0,2.6)),[0.125, 0.375, 0.625, 0.875],1.05,6.6,7.5)
    W(((-11.0,2.6),(-11.0,-7.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,6.6,7.5)
    W(((0.7,-7.7),(0.7,2.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,6.6,7.5)
    W(((0.7,-7.7),(10.3,-7.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,2.9)
    W(((10.3,5.1),(0.7,5.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,2.9)
    W(((0.7,5.1),(0.7,-7.7)),[0.25, 0.75],1.05,1.0,2.9)
    W(((10.3,-7.7),(10.3,5.1)),[0.25, 0.75],1.05,1.0,2.9)
    W(((0.7,-7.7),(10.3,-7.7)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.8,5.7)
    W(((10.3,5.1),(0.7,5.1)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.8,5.7)
    W(((0.7,5.1),(0.7,-7.7)),[0.25, 0.75],1.05,3.8,5.7)
    W(((10.3,-7.7),(10.3,5.1)),[0.25, 0.75],1.05,3.8,5.7)
    s.win(((-11.0,2.6),(-11.0,-7.7)),0.5,1.25,0.25,2.85,'door')
    s.box(-12.4,-11.0,-7.7,2.6,3.2,3.5,mat='roof')
    for v in (-7,-4.5,-2,0.5,2.2): s.column(-12.2,v,0,3.2,r=0.11)
    s.win(((-11.0,2.6),(-11.0,-7.7)),0.5,1.0,8.6,9.8,'arch')
    s.box(0.7,10.3,-9.1,-7.7,3.0,3.3,mat='roof'); s.box(0.7,10.3,-9.1,-7.7,5.9,6.2,mat='roof')
    for u in (1.5,4,6.5,9.5): s.column(u,-8.9,0,5.9,r=0.09)
    # stage-3 materials/refinement
    s.band(-11.0,0.7,-7.7,2.6,7.1,7.6,mat='trim',off=0.1); s.chimney(-5,-2.5,10.0,11.6,w=0.7,mat='roof')
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: turned posts, peaked caps, pilasters, rear porch detail
    for v in (-7,-4.5,-2,0.5,2.2):  # front porch turned-post capitals/bases
        s.box(-12.42,-11.98,v-0.22,v+0.22,2.75,3.2,mat='trim')
        s.box(-12.4,-12.0,v-0.2,v+0.2,0,0.45,mat='trim')
    for u in (1.5,4,6.5,9.5):  # rear double-porch posts + rails both levels
        s.box(u-0.2,u+0.2,-9.1,-8.7,2.55,3.0,mat='trim')
        s.box(u-0.2,u+0.2,-9.1,-8.7,5.45,5.9,mat='trim')
    s.rail(((0.9,-8.9),(10.1,-8.9)),0,0.95,n=18)
    s.rail(((0.9,-8.9),(10.1,-8.9)),3.3,4.25,n=18)
    for v in (-6.53,-4.18,-1.83,0.52):  # peaked window caps, front bays
        tri('trim',(-11.18,v-0.72,3.0),(-11.18,v+0.72,3.0),(-11.18,v,3.5))
        tri('trim',(-11.18,v-0.72,6.0),(-11.18,v+0.72,6.0),(-11.18,v,6.5))
    for v in (-7.7,2.6):  # corner pilasters
        s.box(-11.25,-11.0,v-0.25,v+0.25,0,7.6,mat='trim')
    W(((10.3,5.1),(10.3,-7.7)),[0.3,0.7],1.05,1.0,2.9)  # rear wing end windows
    W(((10.3,5.1),(10.3,-7.7)),[0.3,0.7],1.05,3.8,5.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/ridge 10.8m from 2.75 stories; Overture height 8.2m under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
