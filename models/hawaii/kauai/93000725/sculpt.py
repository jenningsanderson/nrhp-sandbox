#!/usr/bin/env python3
"""Wilcox, Albert Spencer, Beach House, Weke Rd, Hanalei.
Evidence read/viewed: nomination Section 7 + continuation + Photos PDF
(1987 Franzen front view): rambling single-story main house, rooms connected
by roofed lanai, shiplap siding, gable roof with hip roof over lanai,
living/dining room (11 ft coffered ceiling) with lateral bedroom wing,
separate rear kitchen (4 rooms), rear bedroom/sitting wing with enclosed
lanai (moved/joined 1930s), 2-over-2 double-hung sash throughout, lanai on
chamfered posts with frieze, gingerbread brackets, 1x1 balustrade, concrete
steps front/side/rear courtyard/bedroom wing, three sets of double sliding
doors to living/dining. Garages/boathouse/servants'/gardener/caretaker
buildings NOT modelled (main house only).
MATCH FLAG (held-candidate, assumptive): all candidates are parcel-polygon
overlaps. Chosen GERS 13b50fad (OSM, 716.4 m2, 41.7x27.4 m extent, 7-vert
rambling outline, 46.5 m from parcel point) as the only footprint whose
size/rambling plan fits the described main house; a62abd0c 242 m2 and
81bc7950 93.8 m2 are cottage/garage scale, bf68abed 616.9 m2 ML mass west
is a rival large mass that cannot be excluded from candidates alone --
identity therefore flagged, not asserted. Anchor = footprint ring
vertex-mean, never the NRHP/parcel point. Frame u at -13 deg (ESE along
front), v NNE toward Weke Rd/bay; stage-5 plan enlarged toward footprint extent (built u -20.9..18.5,
v -11.25..11.75; blocks ~523 m2, ~684 m2 incl. lanai decks vs 716.4 m2).
Roof colour not stated (metal only) -- neutral grey, labelled inferred.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000725"; NAME="Wilcox, Albert Spencer, Beach House"; GERS="13b50fad-8a7e-42e2-ac08-d5f7d24654f5"
ANG=-13; EAVE=4.3; TOTAL=6.4
WALL=[0.92, 0.89, 0.8, 1]; ROOF=[0.52, 0.52, 0.52, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"  # roof: neutral metal grey, colour inferred
ANCHOR=(-159.49523785714285,22.211235785714287)
FOOTPRINTS=[
 {'gersId': '13b50fad-8a7e-42e2-ac08-d5f7d24654f5', 'version': 1, 'outline': [[-159.4951153, 22.2113062], [-159.4954541, 22.2113803], [-159.495496, 22.2112161], [-159.4952599, 22.2111644], [-159.4951138, 22.2111325], [-159.4950912, 22.2112207], [-159.4951347, 22.2112303], [-159.4951153, 22.2113062]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000faa70afcd7ef63c02971c2291836364069858ec2daef63c0c784f3041d36364090696d1adbef63c080e3214212363640a6304a2bd9ef63c05814c0de0e3636408c59e5f8d7ef63c06b9f8ec70c363640321180c9d7ef63c0fcbc4e8f12363640acf3b924d8ef63c09d6c5e3013363640faa70afcd7ef63c02971c22918363640",-159.49523785714285,22.211235785714287)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix round (judge 2.60 HELD): plan enlarged toward chosen
    # footprint extent (39.4 x 23.0 m; blocks ~523 m2, ~684 m2 incl. lanai
    # decks vs 716.4 m2 footprint; rival bf68abed still not excluded),
    # gablet tower/louver removed (small cross-gable roof peak only),
    # neutral metal-grey roof, walled kitchen link, glazed rear enclosed
    # lanai, subdivided sliding doors + 2/2 sash, square posts, steps moved
    # to documented locations. Heights unchanged (11 ft living ceiling).
    s.walls(-17.9,2.9,-2.5,8.75,0,0.6,mat="trim")
    s.walls(-17.9,2.9,-2.5,8.75,0.6,EAVE)                # living/dining
    s.roof_gable(-17.9,2.9,-2.5,8.75,EAVE,TOTAL,axis="u",over=0.7)
    s.roof_gable(-8.3,-5.7,2.0,8.75,4.9,5.9,axis="v",over=0.18)  # small central roof peak only
    s.walls(2.9,18.5,0,8.125,0,0.6,mat="trim")
    s.walls(2.9,18.5,0,8.125,0.6,4.0)                    # lateral bedroom wing
    s.roof_gable(2.9,18.5,0,8.125,4.0,5.9,axis="u",over=0.65)
    s.walls(-17.9,-7.5,-11.25,-4.375,0,0.6,mat="trim")
    s.walls(-17.9,-7.5,-11.25,-4.375,0.6,3.8)            # rear kitchen block
    s.roof_gable(-17.9,-7.5,-11.25,-4.375,3.8,5.5,axis="u",over=0.6)
    s.walls(8.1,18.5,-10,-1.25,0,0.6,mat="trim")
    s.walls(8.1,18.5,-10,-1.25,0.6,3.9)                  # rear bedroom/sitting wing
    s.roof_gable(8.1,18.5,-10,-1.25,3.9,5.7,axis="v",over=0.6)
    # walled, roofed lanai link connecting kitchen to living block
    s.walls(-13.2,-9.6,-4.55,-2.3,0.6,3.25)
    s.roof_gable(-13.2,-9.6,-4.55,-2.3,3.25,4.05,axis="v",over=0.35)
    s.win(((-13.2,-4.55),(-13.2,-2.3)),0.5,0.9,1.1,2.9)
    s.win(((-9.6,-2.3),(-9.6,-4.55)),0.5,0.9,1.1,2.9)
    s.box(-20.9,18.5,8.75,11.75,0,0.6,mat="trim")        # front lanai deck
    s.box(-20.9,-17.9,-2.5,11.75,0,0.6,mat="trim")       # west lanai deck
    s.roof_hip(-20.9,18.5,8.75,11.75,3.65,4.45,inset=1.4,over=0.35)
    s.roof_hip(-20.9,-17.9,-2.5,8.75,3.55,4.2,inset=1.2,over=0.3)
    for i in range(14):  # square chamfered-look posts, even rhythm
        u=-19.6+i*2.85
        s.box(u-0.12,u+0.12,11.38,11.62,0.6,3.6,mat="trim")
    for v in (-1.2,1.6,4.4,7.2):
        s.box(-20.72,-20.48,v-0.12,v+0.12,0.6,3.5,mat="trim")
    # three double sliding doors: two leaves each (panelled lower/glazed
    # upper via door panel) + two-light transom above each set
    for cu in (-13.5,-7.5,-1.5):
        for du in (-0.5,0.5):
            s.win(((-17.9,8.75),(2.9,8.75)),(cu+du+17.9)/20.8,0.92,0.65,3.12,"door")
        for du in (-0.5,0.5):
            s.win(((-17.9,8.75),(2.9,8.75)),(cu+du+17.9)/20.8,0.88,3.28,3.72)
    # 2/2 sash (centre mullion + meeting rail), even spacing
    for u in (5.2,8.3,11.4,14.5,17.2):
        s.win(((2.9,8.125),(18.5,8.125)),(u-2.9)/15.6,1.0,1.15,3.35)
    for v in (5.6,2.2,-1.2,-4.6,-7.8):
        s.win(((18.5,8.125),(18.5,-10)),(8.125-v)/18.125,1.0,1.15,3.35)
    for v in (-5.8,-8.2,-10.4):
        s.win(((-17.9,-2.5),(-17.9,-11.25)),(-2.5-v)/8.75,1.0,1.1,3.1)
    for u in (-15.2,-12.2,-9.2):
        s.win(((-17.9,-11.25),(-7.5,-11.25)),(u+17.9)/10.4,1.0,1.1,3.1)
    s.win(((-17.9,-2.5),(-17.9,8.75)),0.5,1.0,1.15,3.35)
    # rear enclosed lanai: continuous glazing along rear wing south wall
    for i in range(6):
        u=9.3+i*1.62
        s.win(((8.1,-10),(18.5,-10)),(u-8.1)/10.4,1.42,0.85,3.35)
    s.rail(((-20.7,11.55),(18.3,11.55)),0.6,1.5,n=34)
    s.rail(((-20.7,-2.3),(-20.7,11.55)),0.6,1.5,n=16)
    s.brackets(((-20.2,11.6),(18.0,11.6)),3.55,n=24)
    s.band(-20.9,18.5,8.75,11.75,3.28,3.55,mat="trim",off=0.06)
    s.steps(((-17.9,11.75),(2.9,11.75)),0.5,w=2.6,top=0.6,n=3)     # front steps
    s.steps(((-20.9,-2.5),(-20.9,8.75)),0.35,w=1.8,top=0.6,n=3)    # side steps
    s.steps(((8.1,-1.25),(8.1,-10)),0.35,w=1.8,top=0.6,n=3)        # rear courtyard steps
    s.steps(((18.5,8.125),(18.5,0)),0.5,w=1.8,top=0.6,n=3)         # far side of bedroom wing
    s.band(-17.9,2.9,-2.5,8.75,4.0,4.3,mat="trim",off=0.05)
    s.band(2.9,18.5,0,8.125,3.72,4.0,mat="trim",off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m (11ft living ceiling + structure)/ridge 6.4m from photo + text; plan enlarged toward chosen OSM footprint extent (stage 5). Assumptive match flagged.",photo_credit="NRHP nomination Photos PDF (1987 Franzen)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
