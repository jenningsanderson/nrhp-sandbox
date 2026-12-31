#!/usr/bin/env python3
"""Gov. William H. Ross House (north of Seaford on Market St., c.1859).
Evidence: NPS Text Section 7 (p.3) + Photos pp.1-4 viewed (facade from south
p.1, west end wall p.3). Brick Italianate villa in park east of Conrail tracks;
'Three main two-story blocks form an H-shaped plan, with a three-story tower
in the central space. A frame wing on the back and a brick garage to the east
have been added.' Principal facade south displays gables of two side sections
with round-headed windows; main entry through tower, which with three-bay
verandah fills south arm of H; west verandah replaced by concrete-slab porch
with iron railing; canopy over first-floor windows west wing, balcony over
front door and cover over balcony removed (photo shows balcony); scrollwork
spire replaced by weathervane on plain lightning rod.
MATCH: chosen top 1708a8a6 score 36.2 dist 33.8m area 168.0m2 polygon-overlap
1.00 - identity ASSUMPTIVE/provisional: NRHP point is park centroid, footprint
is a clean 9x19m rectangle, narrower/shallower than a full H-plan villa and
long axis NNE rather than E-W for a south facade; other candidates are
outbuildings/houses 250m+ south in nominated polygon, rejected. H-plan
compressed into footprint extents, principal facade on ESE long side.
Frame u=-13deg (ESE facade normal), v=NNE along facade. Anchor=ring vertex-mean."""
import math, sys
from pathlib import Path
REF="77000399"; NAME="Ross, Gov. William H., House"; GERS="1708a8a6-bdb6-44a6-88a9-c70ef7129bc0"
ANG=-13; EAVE=6.8; TOTAL=11.4
WALL=[0.86, 0.79, 0.71, 1];  # near-whitewashed light brick, Photo p.1
ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.61790768333333, 38.6548635)
FOOTPRINTS=[
 {'gersId': '1708a8a6-bdb6-44a6-88a9-c70ef7129bc0', 'version': 2, 'outline': [[-75.6178333, 38.6549385], [-75.6179331, 38.6549563], [-75.6179555, 38.6548796], [-75.6179819, 38.6547894], [-75.6178822, 38.6547716], [-75.6178601, 38.6548456], [-75.6178333, 38.6549385]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004e78ae948ae752c016325706d55343406be745378ce752c09367a89bd553434088b839958ce752c0a6684018d35343404781f4038de752c03c629923d0534340f471c8618be752c0bf2c488ecf53434036c016058be752c0faf609fbd15343404e78ae948ae752c016325706d5534340",-75.61790768333333,38.6548635)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Photo p.1 layout (photo left = v-): paired-window west block, tower
    # immediately right of it (left-of-centre), 3-bay verandah centre,
    # triple-narrow-window east block. Footprint size/orientation unchanged.
    s.walls(-4.4,4.4,4.6,9.4,0,6.8); s.roof_gable(-4.4,4.4,4.6,9.4,6.8,9.3,axis="u",over=0.4)  # east side block, gable to facade
    s.walls(-4.4,4.4,-9.4,-5.2,0,6.8); s.roof_gable(-4.4,4.4,-9.4,-5.2,6.8,9.3,axis="u",over=0.4)  # west side block
    s.walls(-4.4,2.0,-2.4,4.6,0,6.8); s.roof_gable(-4.4,2.0,-2.4,4.6,6.8,8.2,axis="v",over=0.3)  # central block: ridge along facade, slope to verandah (Photo p.1)
    s.walls(0.5,4.4,-5.2,-2.4,0,10.4)  # three-storey tower against west block
    s.box(0.3,4.6,-5.4,-2.2,10.4,10.75,mat='roof'); s.pyramid(2.45,-3.8,1.95,1.45,10.75,11.05,mat='roof')  # plain near-flat cap (spire gone)
    s.box(2.37,2.53,-3.88,-3.72,11.05,11.9,mat='accent'); s.box(2.15,2.75,-3.84,-3.76,11.65,11.82,mat='accent')  # lightning rod + weathervane
    s.box(2.0,4.55,-2.4,4.6,3.45,3.7,mat='roof'); s.box(2.0,4.4,-2.4,4.6,0,0.4,mat='trim')  # three-bay verandah roof/deck
    s.box(-4.4,-5.6,-8.5,-4.8,0,0.35,mat='trim')  # concrete-slab porch (west/back side in footprint frame)
    for v in (-8.25,-6.35):  # west block: paired round-headed windows, both floors
        W(((4.4,v-0.5),(4.4,v+0.5)),[0.5],0.95,0.9,2.9,'arch'); W(((4.4,v-0.5),(4.4,v+0.5)),[0.5],0.95,3.9,6.1,'arch')
    for v in (5.65,7.0,8.35):  # east block: triple narrow windows, both floors
        W(((4.4,v-0.4),(4.4,v+0.4)),[0.5],0.62,0.9,2.9,'arch'); W(((4.4,v-0.4),(4.4,v+0.4)),[0.5],0.62,3.9,6.1,'arch')
    W(((4.4,-7.8),(4.4,-6.8)),[0.5],0.8,7.3,8.5,'arch'); W(((4.4,6.5),(4.4,7.5)),[0.5],0.8,7.3,8.5,'arch')  # gable windows
    s.seg((4.4,-2.4),(4.4,4.6),2.85,3.45,mat='wall')  # verandah architrave; bays open below (no filled arch panels)
    W(((4.4,-5.2),(4.4,-2.4)),[0.5],1.2,0.4,2.9,'door')  # tower entry
    for v in (-4.45,-3.15): W(((4.4,v-0.4),(4.4,v+0.4)),[0.5],0.7,4.0,6.1,'arch')  # tower paired windows
    W(((4.4,-5.2),(4.4,-2.4)),[0.5],0.95,7.6,9.7,'arch')  # tower top window
    for v in (-0.9,1.1,3.1): W(((2.0,v-0.5),(2.0,v+0.5)),[0.5],0.95,4.0,6.1,'arch')  # three central upper windows over verandah
    W(((-4.4,9.4),(4.4,9.4)),[0.3,0.7],0.95,1.0,3.0,'arch'); W(((-4.4,9.4),(4.4,9.4)),[0.3,0.7],0.95,4.0,6.1,'arch')  # end wall (Photo p.3 type)
    W(((4.4,-9.4),(-4.4,-9.4)),[0.3,0.7],0.95,1.0,3.0,'arch'); W(((4.4,-9.4),(-4.4,-9.4)),[0.3,0.7],0.95,4.0,6.1,'arch')
    W(((-4.4,-9.4),(-4.4,9.4)),[0.15,0.5,0.85],0.95,1.0,3.0,'arch'); W(((-4.4,-9.4),(-4.4,9.4)),[0.15,0.85],0.95,4.0,6.1,'arch')  # back wall
    for v in (-2.2,0.03,2.27,4.4): s.column(4.4,v,0.4,3.45,0.11)  # verandah columns, 3 bays
    for a,b in ((-2.2,0.03),(0.03,2.27),(2.27,4.4)): s.rail(((4.4,a),(4.4,b)),0.4,1.05,n=7)  # verandah railing panels, Photo p.1
    s.chimney(-1.5,7.0,8.0,10.3,0.9,mat='wall'); s.chimney(-1.5,-7.3,8.0,10.3,0.9,mat='wall'); s.chimney(-1.0,1.1,7.6,9.9,0.85,mat='wall')  # chimneys: side blocks + central, Photo p.1
    s.box(4.4,5.25,-4.7,-2.9,3.35,3.55,mat='trim'); s.rail(((5.2,-4.7),(5.2,-2.9)),3.55,4.3,n=6)  # balcony over tower front door
    s.band(-4.4,4.4,4.6,9.4,6.45,6.8,mat='trim',off=0.13); s.band(-4.4,4.4,-9.4,-5.2,6.45,6.8,mat='trim',off=0.13)  # bracketed Italianate eaves
    s.brackets(((4.5,4.6),(4.5,9.4)),6.45,n=8); s.brackets(((4.5,-9.4),(4.5,-5.2)),6.45,n=8); s.brackets(((4.5,-5.2),(4.5,-2.4)),10.05,n=5)
    s.band(-4.4,4.4,-9.4,9.4,0,0.45,mat='trim',off=0.06)
    for v in (-0.9,1.1,3.1,-4.45,-3.15):  # dark shutters, central + tower paired windows (Photo p.1)
        s.box(2.0 if v>-2 else 4.4,(2.0 if v>-2 else 4.4)+0.12,v-0.78,v-0.52,4.0,6.1,mat='accent')
        s.box(2.0 if v>-2 else 4.4,(2.0 if v>-2 else 4.4)+0.12,v+0.52,v+0.78,4.0,6.1,mat='accent')
    s.box(4.4,5.15,-8.8,-5.8,3.15,3.32,mat='roof')  # canopy over first-floor windows, west wing
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Side-block eave 6.8/ridge 9.3m, tower cap 11.4m from Photo p.1 proportion (two-storey blocks + three-storey tower); Overture height 2.22m bogus for this building, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
