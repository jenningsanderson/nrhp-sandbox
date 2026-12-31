#!/usr/bin/env python3
"""Strong, Gen. Samuel, House (73000182), Vergennes, Addison County, VT.
Evidence: Gen. Samuel Strong House: large 2-story frame L-shaped hip-roof house, clapboard, pediment over three central bays with large oval window (Sec.7).
Evidence: Elaborate centre door flanked by pilasters, fanlight and pediment repeating entablature; square windows with louvered shutters, first-story cornices.
Evidence: East facade four bays with 1-story pedimented Doric side-entry porch, two columns; tall chimneys at east/west ends and north ell.
Match: confident (point-in-footprint, score 90). Chosen 2303f03a-fcdc-44c9-885d-d0415debe5d3 score 90.0 dist 0.0m.
Footprint problem: footprint rectangle is main block; rear L ell merged/not separate in footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 56.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="73000182"; NAME='Strong, Gen. Samuel, House'; GERS="2303f03a-fcdc-44c9-885d-d0415debe5d3"
ANG=56.6; EAVE=6.6; TOTAL=9.8
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.28, 0.50, 0.38]; TEXTURE="clapboard"
ANCHOR=(-73.257884225, 44.163992925)
FOOTPRINTS=[
 {'gersId': '2303f03a-fcdc-44c9-885d-d0415debe5d3', 'version': 1, 'outline': [[-73.2578875, 44.164061], [-73.2579715, 44.1639679], [-73.2578814, 44.1639249], [-73.2577965, 44.1640179], [-73.2578875, 44.164061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000005a3923a815052c047c66af3ff14464034f3e49a825052c0020c70e6fc144640cacffc20815052c00240ba7dfb1446407d21e4bc7f5052c0b33ade89fe14464005a3923a815052c047c66af3ff144640",-73.257884225,44.163992925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-6.2,6.2,-4.3,4.4,0,6.6)
    s.roof_hip(-6.2,6.2,-4.3,4.4,6.6,8.8,2.8)
    # identity/openings
    W(((-6.2,-4.3),(6.2,-4.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((6.2,4.4),(-6.2,4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((-6.2,4.4),(-6.2,-4.3)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.2,'rect')
    W(((6.2,-4.3),(6.2,4.4)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.2,'rect')
    W(((-6.2,-4.3),(6.2,-4.3)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.4,6.2,'rect')
    W(((6.2,4.4),(-6.2,4.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.4,6.2,'rect')
    W(((-6.2,4.4),(-6.2,-4.3)),[0.125, 0.375, 0.625, 0.875],1.22,4.4,6.2,'rect')
    W(((6.2,-4.3),(6.2,4.4)),[0.125, 0.375, 0.625, 0.875],1.22,4.4,6.2,'rect')
    s.win(((-6.2,-4.3),(6.2,-4.3)),0.5,1.35,0.2,2.9,'door')
    s.box(-3.6,3.6,-5.15,-4.3,6.55,7.05,mat='trim'); s.pyramid(0,-4.72,3.75,0.55,7.05,8.75,mat='wall')
    s.win(((-3.6,-5.28),(3.6,-5.28)),0.5,1.35,7.25,8.35,'disc')
    s.box(6.2,7.7,-1.5,1.5,0,0.22,mat='trim'); s.box(6.2,7.7,-1.6,1.6,3.15,3.5,mat='trim'); s.pyramid(6.95,0,0.95,1.75,3.5,4.45,mat='roof')
    for v in (-1.3,1.3): s.column(7.55,v,0,3.15,r=0.21)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for u in (-6.0,6.0): s.chimney(u,0,7.0,9.6,w=0.62,mat='wall')
    s.band(-6.2,6.2,-4.3,4.4,6.15,6.6,mat='trim',off=0.13)
    for u in (-4.96,-2.48,2.48,4.96):
        s.box(u-0.85,u+0.85,-4.52,-4.3,3.25,3.5,mat='trim')
        for du in (-0.78,0.78): s.box(u+du-0.24,u+du+0.24,-4.48,-4.32,1.1,3.2,mat='accent')
    for u in (-1.05,1.05): s.box(u-0.2,u+0.2,-4.55,-4.3,0,3.6,mat='trim')
    s.win(((-6.2,-4.3),(6.2,-4.3)),0.5,1.15,3.05,3.75,'arch'); s.band(-6.2,6.2,-4.3,4.4,0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/hip 8.8m/pediment 9.8m; Overture height 7.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
