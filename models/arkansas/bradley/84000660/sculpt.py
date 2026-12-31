#!/usr/bin/env python3
"""Ederington House (84000660), 326 S. Main St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1926-27 two-and-a-half-storey Jacobethan/Arts-and-Crafts house by H. Ray Burks, large corner lot NW Main/Central, L-shaped plan kitchen wing rear, red brick, half-timbered stucco gable ends, cast-stone trim, red tile cross-gable roofs, three brick chimneys stone banding/terra-cotta pots, casement + double-hung windows each elevation. Front (east) cross gable at north corner stucco/half-timber above second floor, bargeboards, diamond attic window; projecting one-storey entrance porch arched three sides, plank door leaded glass, diamond leaded sidelights, cast-stone pilasters/panels, '326' plaque, urns on flat-roof coping; south arch to tile terrace full length, front chimney; south elevation arched French doors to one-storey solarium wing to rear, six casements second floor, three in stucco gable; north one-storey porte-cochere arched flat roof stone coping/urns, shed dormer, rear kitchen wing 2.5 storeys two-storey brick porch lattice/stucco sleeping porch, shed dormer + two chimneys rear slope. Photo viewed (east front, fence/gateposts 'E').
MATCH: REJECTED nearest 80a6433b (score 30.3, 214.1 m2 south across Central Ave - funeral-home side). Chosen 9f4bccd3 score 24.3, dist 15.7 m, 383.6 m2 L-outline north of Central = NW corner Main/Central as documented, east front set back from Main, solarium/terrace SE. Identity_held, confidence moderate-high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="84000660"; NAME="Ederington House"; GERS="9f4bccd3-ad27-4cd4-8ded-1233b6f5b55c"
ANG=0; EAVE=7.2; TOTAL=10.5
WALL=[0.52, 0.3, 0.25, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-92.06471104,33.61046250)
FOOTPRINTS=[
 {'gersId': '9f4bccd3-ad27-4cd4-8ded-1233b6f5b55c', 'version': 4, 'outline': [[-92.0645819, 33.610569], [-92.0649034, 33.6105698], [-92.0649037, 33.6104949], [-92.0647475, 33.6104945], [-92.0647477, 33.6104272], [-92.064695, 33.6104271], [-92.0646951, 33.6103945], [-92.0646269, 33.6103943], [-92.0646268, 33.6104269], [-92.0645824, 33.6104268], [-92.0645819, 33.610569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000771a1f1c220457c0c879ff1f27ce40408d199760270457c06f76b52627ce4040ec38d961270457c0f9ef66b224ce4040dbbfb2d2240457c0a6f10baf24ce4040707f89d3240457c05f4b7e7a22ce4040be4d7ff6230457c0cb8ba77922ce404088adeaf6230457c042942f6821ce4040477cddd8220457c01915826621ce40407d1c72d8220457c0a10cfa7722ce40406cf9371e220457c00c4d237722ce4040771a1f1c220457c0c879ff1f27ce4040",-92.06471104,33.61046250)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main block + SE solarium wing, red tile cross gables
    s.walls(-17.9,12,3.5,11.9,0,7.2); s.roof_gable(-17.9,12,3.5,11.9,7.2,10.2,axis='u',over=0.4)
    s.roof_gable(4,12,3.5,11.9,7.2,10.5,axis='v',over=0.3)
    s.walls(-3,12,-7.5,3.5,0,3.6); s.box(-3,12,-7.5,3.5,3.6,3.9,mat='roof')
    # Stage 2: openings
    E=seg(12,-7.5,12,11.9); S=seg(12,-7.5,-17.9,-7.5); N=seg(-17.9,11.9,12,11.9); W=seg(-17.9,11.9,-17.9,3.5)
    s.win(E,0.62,1.3,0.3,2.9,'arch')
    for t in (0.2,0.38,0.82,0.94): s.win(E,t,1.1,1.1,3.1)
    for t in (0.55,0.72,0.88): s.win(E,t,1.1,4.3,6.6)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(S,t,1.1,4.3,6.6)
    for t in (0.2,0.4,0.6,0.8): s.win(S,t,1.2,0.5,3.0,'arch')
    for t in (0.2,0.4,0.6,0.8): s.win(N,t,1.1,1.2,3.2); s.win(N,t,1.1,4.3,6.6)
    for t in (0.3,0.7): s.win(W,t,1.1,1.2,3.2); s.win(W,t,1.1,4.3,6.6)
    # Stage 3: entrance porch, porte-cochere, dormer, chimneys, urns, plaque band
    s.box(12,14.2,5.5,9.5,3.3,3.6,mat='trim')
    for v in (5.8,9.2): s.column(13.9,v,0.3,3.3,0.2,mat='trim')
    s.box(-12,-2,11.9,14.6,3.4,3.7,mat='trim')
    for u in (-11.5,-7,-2.5): s.column(u,14.3,0.2,3.4,0.2,mat='trim')
    s.dormer(-8,10.2,'N',7.6,w=1.6,h=1.3,depth=1.4)
    s.chimney(2,7.5,9.0,11.4,0.9); s.chimney(-10,7.5,9.0,11.2,0.9); s.chimney(-16,7.5,8.6,10.8,0.9)
    for u,v in ((12,-7.5),(12,3.5),(14.2,5.5),(14.2,9.5)): s.cyl(u,v,0.28,3.6,4.25,mat='trim',seg=8)
    s.box(12,12.18,6.9,8.1,3.75,4.25,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.5m inferred from nomination form, storeys and photo proportion; Overture height 5.7298078536987305 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
