#!/usr/bin/env python3
"""Armstrong Lodge No. 26, A. F. & A. M. (112--114 E. Market St., Christiana Hundred, Newport).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). Newport Masonic Hall 1913, Colonial Revival: 'rectangular main block is five bays wide, three bays deep, and two stories high', principal facade north on sidewalk, 'long, one-story rectangular wing projects from the rear' (T-plan), dark red-to-black brick, stone foundation, central transomed double door under pedimented portico on square brick columns, display windows with pent roofs, outer commercial doors, five 1/1 second-story sash, low-pitched asphalt gable, lunette east gable/vent west, auditorium wing five bays with brick pilasters and segmental-arch openings (many bricked up), 1958 'large, arch-roofed brick addition' at south end. Photo p.1 north/west viewed, bank adjacent right.
MATCH: REASSIGNED from top candidate ed32dc58 'Newport National Bank' (score 90, point-in-footprint — NRHP point falls in the adjacent bank, which text says the lot was 'adjacent to') to candidate 2 'Newport Masonic Hall' (score 17, dist 23 m, 767 m2): exact other-name in nomination + T-plan main/wing/1958 addition footprint. Bank NOT modelled. Anchor = footprint ring vertex-mean, unverified.
Frame u at 8 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="93000628"; NAME="Armstrong Lodge No. 26, A. F. & A. M."; GERS="c53e067f-caa6-47be-bd0d-e043d84920f1"
ANG=8; EAVE=7.4; TOTAL=9.6
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.60775435000001, 39.713620739999996)
FOOTPRINTS=[
 {'gersId': 'c53e067f-caa6-47be-bd0d-e043d84920f1', 'version': 2, 'outline': [[-75.6077077, 39.7138163], [-75.6078995, 39.7138019], [-75.6078874, 39.7137039], [-75.6078591, 39.713707], [-75.6077935, 39.7133119], [-75.607634, 39.7133284], [-75.6076687, 39.7135471], [-75.6076849, 39.713546], [-75.6077144, 39.7137204], [-75.6076943, 39.7137245], [-75.6077077, 39.7138163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000c141d6aee4e652c005ed1f555edb43404ef04dd3e7e652c04d2954dc5ddb4340a1a98da0e7e652c08ac33ea65adb4340ddc4da29e7e652c090f63fc05adb43402b4eb516e6e652c07f2ce9cd4ddb4340037cb779e3e652c06da752584edb43406253420be4e652c0ec53e98255db434079f1344fe4e652c08718af7955db4340bb53f0cae4e652c0783ea8305bdb4340cd1da276e4e652c04eed0c535bdb4340c141d6aee4e652c005ed1f555edb4340",-75.60775435000001,39.713620739999996)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-9.5,7.0,10.6,21.6,0,7.4); s.roof_gable(-9.5,7.0,10.6,21.6,7.4,9.6,axis="u",over=0.45)  # main block
    s.walls(-7.6,4.9,-9.0,10.7,0,3.6); s.roof_gable(-7.6,4.9,-9.0,10.7,3.6,5.4,axis="v",over=0.35)  # auditorium wing
    s.walls(-8.1,5.7,-33.4,-9.0,0,4.2); s.roof_gable(-8.1,5.7,-33.4,-9.0,4.2,6.2,axis="v",over=0.3)  # 1958 arch-roof addition (gable approx.)
    s.box(-10.0,-7.6,7.6,10.7,0,2.6,mat='wall'); s.box(4.9,6.1,7.6,10.7,0,2.6,mat='wall')  # reentrant shed projections
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    ts=[(i+0.5)/5 for i in range(5)]  # five-bay north facade
    W((-9.5,21.6),(7.0,21.6),ts,1.05,4.35,6.55)
    W((-9.5,21.6),(7.0,21.6),[0.3,0.7],2.7,0.85,3.35)  # display windows
    W((-9.5,21.6),(7.0,21.6),[0.1,0.9],1.25,0.15,3.2,"door")  # commercial doors
    s.win(((-9.5,21.6),(7.0,21.6)),0.5,1.9,0.15,3.45,"door")  # central double door
    for u in (-9.5,7.0):  # gable ends: segmental-arch windows + lunette/vent
        p,q=((u,21.6),(u,10.6)) if u<0 else ((u,10.6),(u,21.6))
        W(p,q,[0.25,0.55,0.85],1.0,1.1,3.1,"arch"); W(p,q,[0.3,0.7],1.0,4.4,6.4,"arch")
        s.win((p,q),0.5,0.85,7.9,8.75,"disc")
    for u,p,q in ((-7.6,(-7.6,10.7),(-7.6,-9.0)),(4.9,(4.9,-9.0),(4.9,10.7))):  # wing sides, mirrored
        W(p,q,[0.15,0.35,0.55],1.5,1.15,3.05,"arch"); s.win((p,q),0.78,1.6,0.15,2.9,"door"); W(p,q,[0.93],0.9,1.3,2.8,"arch")
    W((5.7,-33.4),(-8.1,-33.4),[0.3,0.7],1.3,1.1,3.1,"arch")
def refine(s):
    s.band(-9.5,7.0,10.6,21.6,7.05,7.4,mat='trim',off=0.1); s.band(-9.5,7.0,10.6,21.6,0,0.65,mat='trim',off=0.08)  # cornice + stone foundation
    s.roof_gable(-2.9,0.4,21.5,23.0,3.55,4.45,axis="v",over=0.12)  # pedimented portico
    s.column(-2.55,22.75,0,3.55,0.17); s.column(0.05,22.75,0,3.55,0.17)
    for u in (-6.15,2.65): s.roof_shed_v(u-1.7,u+1.7,21.55,22.25,3.62,3.35,over=0.05)  # pent roofs over displays
    for v in (6.7,2.7,-1.3,-5.3):  # wing pilasters
        s.box(-7.95,-7.55,v-0.3,v+0.3,0,3.6,mat='wall'); s.box(4.85,5.25,v-0.3,v+0.3,0,3.6,mat='wall')
    s.steps(((-2.9,21.6),(0.4,21.6)),0.5,w=2.6,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.4/ridge 9.6, wing eave 3.6/ridge 5.4, 1958 arch addition approximated as gable ridge 6.2 m, from photo/text; Overture height 4.30 m is wing-scale, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
