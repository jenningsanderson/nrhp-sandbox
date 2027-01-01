#!/usr/bin/env python3
"""Henderson, Fletcher, House (82002460), 1016 Andrew St., Cuthbert, Georgia.
Evidence: 1888 Fletcher Henderson House, Cuthbert: one-story Victorian balloon-frame weatherboard dwelling, tin-covered gabled roof with plain cornice/eave returns, stuccoed stone-pier foundation infilled with cinder block, stuccoed-brick chimneys (one exterior, one interior, plus rear cinder-block/brick exterior chimney), five-bay front facade protected by full-length shed porch (altered: poured-concrete foundation, metal columns), central doorway with two-light transom flanked by two floor-length 6/6 double-hung sash windows with shutters each side, beaded tongue-and-groove siding around openings, originally L-shaped, c.1895 ell + 1920 kitchen/screened porch + 1925 bathroom making it square in plan. Photo 1 viewed: front+side facing SE, front faces west, exterior chimney on north gable end, screened porch.
MATCH: Chosen score 36.3 (>=34), dist 3.7 m, area 127.4 m2, margin only 5.7 over 177.6 m2 northern neighbour (rejected: text says c.1970 ranch houses are north/west, similar house south; chosen 12.8x11.9 m square fits 'now square in shape'). Identity confidence moderate - small margin flagged.
Anchor = footprint ring vertex-mean (-84.79532078, 31.76367595), never the NRHP point.
Frame: u at 0 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="82002460"; NAME='Henderson, Fletcher, House'; GERS="938f3410-4b80-4713-89a4-22dfb8e1c9d7"
ANG=0; EAVE=3.9; TOTAL=7.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.68, 0.7, 0.7, 1]; ACCENT=[0.25, 0.28, 0.26, 1]; TEXTURE="weatherboard"
ANCHOR=(-84.79532078,31.76367595)
FOOTPRINTS=[
 {'gersId': '938f3410-4b80-4713-89a4-22dfb8e1c9d7', 'version': 4, 'outline': [[-84.7952601, 31.7636852], [-84.7953083, 31.7636863], [-84.7953072, 31.7637228], [-84.7953918, 31.7637247], [-84.7953951, 31.7636198], [-84.7952622, 31.7636169], [-84.7952601, 31.7636852]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000013549e8ae53255c071708edf80c33f4031afc854e63255c03be702f280c33f407e912b50e63255c0a535615683c33f406c2002b3e73255c0bda5417683c33f408379d9c0e73255c0fc9353967cc33f40ae2f6d93e53255c0432cac657cc33f4013549e8ae53255c071708edf80c33f40",-84.79532078,31.76367595)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7,5.7,-6.5,5.4,0,3.9)
    # Stage 5 fix: steeper, tighter-overhang tin gable so it reads as a gable
    # (not hip/pyramid), eave returns + porch screening below (judge discrepancy)
    s.roof_gable(-7,5.7,-6.5,5.4,3.9,7.4,axis='v',over=0.25)  # ridge N-S, gable ends N/S
    s.box(-9.6,-7,-6.5,5.4,3.05,3.3,mat='roof')  # full-length shed porch roof
    s.box(-9.6,-7,-6.5,5.4,0,0.55,mat='trim')  # porch deck/foundation
    # Stage 2: openings/features
    W=((-7,-6.5),(-7,5.4)); E=((5.7,5.4),(5.7,-6.5))
    N=((-7,5.4),(5.7,5.4)); S=((5.7,-6.5),(-7,-6.5))
    s.win(W,0.5,1.25,0.55,3.15,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(W,t,1.05,0.75,3.25)
    for seg in (N,S):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.0,1.1,3.1)
    for t in (0.3,0.7): s.win(E,t,1.0,1.1,3.1)
    s.win(E,0.5,1.1,0.4,2.9,'door')
    # Stage 3: materials/refinement
    for v in (-6.1,-3.6,-1.2,1.2,3.6,5.0): s.column(-9.35,v,0.55,3.05,0.06,mat='accent')
    for v in (-4.85,-2.4,0,2.4,4.3):  # screened-porch panels between columns
        s.box(-9.42,-9.36,v-1.05,v+1.05,0.95,2.95,mat='accent')
    s.band(-7,5.7,-6.5,5.4,3.68,3.9,mat='trim',off=0.09)  # plain cornice
    for v in (-6.5,5.4):  # eave returns at gable-end front corners
        s.box(-7.45,-6.55,v-0.16,v+0.16,3.62,3.92,mat='trim')
    for t in (0.14,0.32,0.68,0.86):  # shutters flanking front windows
        v=-6.5+11.9*t
        s.box(-7.12,-7.0,v-0.85,v-0.58,0.75,3.25,mat='accent')
        s.box(-7.12,-7.0,v+0.58,v+0.85,0.75,3.25,mat='accent')
    s.box(-1.6,-0.4,5.4,6.15,0,7.5,mat='trim')  # exterior north-gable chimney
    s.chimney(1.5,-1,5.2,7.6,0.8)
    s.box(5.7,6.35,-3.4,-2.5,0,5.6,mat='trim')  # rear exterior chimney
    s.band(-7,5.7,-6.5,5.4,0,0.55,mat='trim',off=0.07)
    s.steps(((-9.6,5.4),(-9.6,-6.5)),0.5,w=2.2,top=0.55,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9 m / total 7.4 m from one-story form + photo proportion; Overture height 4.53 m between eave and ridge.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
