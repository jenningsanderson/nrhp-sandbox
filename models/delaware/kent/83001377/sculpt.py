#!/usr/bin/env python3
"""Laws, Alexander, House (Front and Walnut Sts., Leipsic).
Evidence: Text K-1563: 2.5-story gable-roofed braced-frame dwelling, frame wings to rear along Walnut St, aluminum siding, fine Eastlake porch, round-arched roof dormers, Greek Revival entry with 3-light transom/sidelights, side-hall plan, interior gable-end chimney, earliest 1-story kitchen wing with large gable/hearth/loft. Photos: 3-bay facade, full Eastlake porch, two round-arched dormers, shutters, side elevation with rear wings stepping down.
MATCH: TOP candidate chosen: named 'Alexander Laws House', score 51.6, dist 7.1 m, area 211.3 m2, L-shaped outline = main block + rear wings. Identity high.
Footprint problem: L outline full-width to mid-depth; main/wing/kitchen splits and porch depth inferred from outline notches and photos. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 0 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001377"; NAME='Laws, Alexander, House'; GERS="d5583490-c0ed-4f71-ac6e-131480519238"
ANG=0; EAVE=6.4; TOTAL=9.8
WALL=[0.85, 0.83, 0.76, 1]; ROOF=[0.28, 0.27, 0.3, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.51631311428571, 39.24109178571428)
FOOTPRINTS=[
 {'gersId': 'd5583490-c0ed-4f71-ac6e-131480519238', 'version': 1, 'outline': [[-75.5162588, 39.2411866], [-75.516392, 39.241183], [-75.516386, 39.2410509], [-75.5163245, 39.2410526], [-75.5163217, 39.2409904], [-75.51625, 39.2409924], [-75.5162588, 39.2411866]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000006c9159620ae152c0e19dd733df9e4340a0fa07910ce152c0f3aca415df9e43402f87dd770ce152c0ef1582c1da9e4340e867ea750be152c0d2cec4cfda9e4340c5ed2b6a0be152c03253ffc5d89e4340d7a3703d0ae152c0d34ac6d6d89e43406c9159620ae152c0e19dd733df9e4340',-75.51631311428571,39.24109178571428)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.9,4.8,1.9,10.6,0,0.3,mat='trim'); s.box(-6.4,4.8,-4.6,2.1,0,0.3,mat='trim'); s.box(-0.8,5.5,-11.3,-4.4,0,0.3,mat='trim')
    s.walls(-6.8,4.7,2.0,8.3,0,6.4)  # main block, facade north (+v) behind porch
    s.roof_gable(-6.8,4.7,2.0,8.3,6.4,9.8,axis="u",over=0.4)
    s.walls(-6.3,4.7,-4.5,2.0,0,5.2)  # rear frame wing along Walnut
    s.roof_gable(-6.3,4.7,-4.5,2.0,5.2,7.9,axis="v",over=0.35)
    s.walls(-0.7,5.4,-11.2,-4.5,0,3.3)  # earliest 1-story kitchen wing, loft above
    s.roof_gable(-0.7,5.4,-11.2,-4.5,3.3,5.9,axis="v",over=0.35)
def shutters_n(s,u,v,h0,h1,w=1.05):  # dark louvred shutters flanking a north-face window
    for a,b in ((u-w/2-0.42,u-w/2-0.06),(u+w/2+0.06,u+w/2+0.42)):
        s.box(a,b,v,v+0.1,h0,h1,mat='accent')
def shutters_e(s,u,v,h0,h1,w=0.95):  # shutters flanking an east-face window (centre v)
    for a,b in ((v-w/2-0.42,v-w/2-0.06),(v+w/2+0.06,v+w/2+0.42)):
        s.box(u,u+0.1,a,b,h0,h1,mat='accent')
def openings(s):
    for t in (0.18,0.5):
        s.win(((-6.8,8.3),(4.7,8.3)),t,1.05,0.9,2.9); s.win(((-6.8,8.3),(4.7,8.3)),t,1.05,3.9,5.9)
        u=-6.8+11.5*t; shutters_n(s,u,8.3,0.9,2.9); shutters_n(s,u,8.3,3.9,5.9)
    s.win(((-6.8,8.3),(4.7,8.3)),0.84,1.15,0.15,2.75,"door")  # Greek Revival entry, side hall
    s.win(((-6.8,8.3),(4.7,8.3)),0.84,1.05,3.9,5.9); shutters_n(s,-6.8+11.5*0.84,8.3,3.9,5.9)
    for v in (3.6,6.6):  # east gable side, 2 shuttered windows/floor (Walnut St photo)
        s.win(((4.7,v),(4.7,v+0.9)),0.5,0.95,0.9,2.9); s.win(((4.7,v),(4.7,v+0.9)),0.5,0.95,3.9,5.9)
        shutters_e(s,4.7,v+0.45,0.9,2.9); shutters_e(s,4.7,v+0.45,3.9,5.9)
    # Walnut St long elevation: rear wing east face, shuttered bays + side door with hood (photo)
    for v in (-3.4,-1.2,1.0):
        s.win(((4.7,v-0.45),(4.7,v+0.45)),0.5,0.9,3.6,5.0); shutters_e(s,4.7,v,3.6,5.0,w=0.9)
    for v in (-3.4,1.0):
        s.win(((4.7,v-0.45),(4.7,v+0.45)),0.5,0.9,1.0,2.7); shutters_e(s,4.7,v,1.0,2.7,w=0.9)
    s.win(((4.7,-1.65),(4.7,-0.75)),0.5,0.9,0.15,2.45,"door")
    s.box(4.7,5.35,-1.9,-0.5,2.6,2.75,mat='roof')  # door hood
    for v in (-9.5,-6.5): shutters_e(s,5.4,v+0.45,0.9,2.5,w=0.9)  # kitchen wing shutters
    for v in (-3.2,-0.2): s.win(((-6.3,v),(-6.3,v+0.9)),0.5,0.9,1.0,2.7); s.win(((-6.3,v),(-6.3,v+0.9)),0.5,0.9,3.6,5.0)
    for v in (-9.5,-6.5): s.win(((5.4,v),(5.4,v+0.9)),0.5,0.9,0.9,2.5)
    s.win(((-0.7,-11.2),(5.4,-11.2)),0.5,0.95,0.15,2.4,"door")
def refine(s):
    # Eastlake porch across facade: deck, columns, shed roof, rail, steps at entry
    s.box(-6.8,4.7,8.3,10.5,0,0.45,mat='trim')
    for u in (-6.4,-3.6,-0.8,2.0,4.35): s.column(u,10.25,0.45,3.25,0.09)
    s.roof_shed_v(-6.95,4.85,8.2,10.65,3.75,3.25,over=0.05)
    s.rail(((-6.6,10.35),(1.8,10.35)),0.45,1.25,n=16)
    s.steps(((-6.8,10.5),(4.7,10.5)),0.84,w=1.8,top=0.45,n=3)
    for u in (-3.4,1.6):  # round-arched dormers: arched window + stepped barrel cap
        s.walls(u-0.58,u+0.58,6.1,7.6,7.0,8.45,sides="EWN")
        s.win(((u-0.58,7.6),(u+0.58,7.6)),0.5,0.72,7.3,8.35,"arch")
        for w,h0,h1 in ((1.38,8.45,8.62),(1.22,8.62,8.79),(0.96,8.79,8.95),(0.6,8.95,9.08)):
            s.box(u-w/2,u+w/2,6.05,7.72,h0,h1,mat='roof')
    s.chimney(-6.1,5.1,7.5,10.6,w=0.85)  # interior gable-end chimney pile
    s.chimney(2.3,-10.4,4.2,6.8,w=0.8)  # kitchen hearth chimney
    s.band(-6.8,4.7,2.0,8.3,6.05,6.4,mat='trim',off=0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.8 m from 2.5-story photo proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
