#!/usr/bin/env python3
"""Adams-Leslie House (79000433), S of Warren, Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1903-04 two-storey gabled frame house, basically rectangular with projecting bay on front (west) elevation and shed addition rear, two-storey porch from projecting bay to SW corner (lower roof round turn at SW corner, bracketed turned posts, frieze, ogee cornice, panelled area above; upper turned/bracketed posts, straight balustrade), corner pilasters, gable vergeboards with fish-scale/diamond shingles, Eastlake-cut attic vents (different each gable), wide butt-jointed window/door trim, asymmetrical windows, narrow weatherboard, aluminium windows, enclosed ell rear porch + shed addition, panelled fireplaces (chimneys inferred). Historic photo viewed: 2-storey porch across front, gable left, chimney.
MATCH: score 38.3, dist 1.7 m, margin 25.2; but 434.2 m2 ML outline is a diagonal merged band (23x39 m bbox) far larger than the house - likely house+porch+vegetation/outbuilding merged. Identity of location high, footprint fit complex/merged, flagged identity_held. Model massing placed within band along its NE axis. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 48 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="79000433"; NAME="Adams-Leslie House"; GERS="cf46cdf4-223a-4b77-b70d-4dee07a6748b"
ANG=48; EAVE=6.8; TOTAL=9.5
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-92.09486456,33.52067610)
FOOTPRINTS=[
 {'gersId': 'cf46cdf4-223a-4b77-b70d-4dee07a6748b', 'version': 4, 'outline': [[-92.0948157, 33.5205243], [-92.0947233, 33.5206165], [-92.0948506, 33.5207051], [-92.0947266, 33.5208289], [-92.0948015, 33.5208811], [-92.0949137, 33.5207692], [-92.0948994, 33.5207593], [-92.0949588, 33.5207], [-92.0948877, 33.5206505], [-92.0949735, 33.5205649], [-92.0949324, 33.5205363], [-92.0948915, 33.5205771], [-92.0948157, 33.5205243]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006ea9de75110657c0fba24e8aa0c24040d4ea50f20f0657c006a1bc8fa3c2404062404008120657c022aef776a6c24040ec432800100657c0e4277a85aac2404027874f3a110657c060cd5c3bacc24040505ce910130657c0cd61ad90a8c240403edaeed4120657c03f4ba13da8c24040ea1d13ce130657c07b832f4ca6c24040bb12dca3120657c0b212f3aca4c24040251fbb0b140657c00679e2dea1c240402c55585f130657c0c070f8eea0c24040c74accb3120657c0f4c53945a2c240406ea9de75110657c0fba24e8aa0c24040",-92.09486456,33.52067610)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main two-storey block within merged footprint band + rear shed
    s.walls(-10,12,-5,5,0,6.8); s.roof_gable(-10,12,-5,5,6.8,9.5,axis='u',over=0.45)
    s.walls(2,12,5,8,0,3.2); s.roof_shed_v(2,12,5,8,3.8,3.1,over=0.3)
    # Stage 2: openings (asymmetrical per nomination)
    F=seg(-10,-5,12,-5); Bk=seg(12,5,-10,5); L=seg(-10,5,-10,-5); R=seg(12,-5,12,5)
    s.win(F,0.32,1.1,0.4,2.9,'door')
    for t in (0.12,0.52,0.72,0.9): s.win(F,t,1.0,1.2,3.2)
    for t in (0.18,0.38,0.6,0.82): s.win(F,t,1.0,4.3,6.3)
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,1.0,1.2,3.2); s.win(Bk,t,1.0,4.3,6.3)
    for t in (0.35,0.65): s.win(L,t,1.0,1.2,3.2); s.win(R,t,1.0,4.3,6.3)
    # Stage 3: projecting bay, two-storey porch, vents, chimneys
    s.prism([(-4,-5),(0,-5),(-0.7,-7.2),(-3.3,-7.2)],0,6.4,mat='wall',cap='roof')
    s.box(-10,2,-7.4,-5,0,0.45,mat='trim'); s.box(-10,2,-7.4,-5,3.5,3.75,mat='trim')
    s.box(-10,2,-7.6,-5,6.5,6.8,mat='roof')
    for u in (-9.6,-6,-2,1.6):
        s.column(u,-7.2,0.45,3.5,0.11,mat='trim'); s.column(u,-7.2,3.75,6.5,0.11,mat='trim')
    s.rail(seg(-9.8,-7.3,1.8,-7.3),3.75,4.6,n=12)
    s.win(L,0.5,0.8,7.4,8.4); s.win(R,0.5,0.8,7.4,8.4)
    s.chimney(-6,0,8.0,10.0,0.75); s.chimney(7,0,8.0,10.0,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.5m inferred from nomination form, storeys and photo proportion; Overture height 3.647766590118408 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
