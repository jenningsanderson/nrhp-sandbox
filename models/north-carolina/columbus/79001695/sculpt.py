#!/usr/bin/env python3
"""Columbus County Courthouse (79001695), Bounded by Madison and Jefferson Sts. circle, Whiteville.
Evidence: 1914-15 Columbus County Courthouse, Joseph F. Leitner: two-story Neo-Classical Revival brick with concrete details, basically rectangular, entrance pavilions project from all four elevations, pedimented tetrastyle Doric portico over main entrance recessed in two-story segmental arch below second-story balcony with turned balustrade, flanking bays in broad two-story segmental arches with three-part windows separated by flat panel spandrels, Doric cornice wraps building, building name on architrave above each entrance, brick corner pilasters with concrete capitals on concrete water table. Proposed dome was eliminated for cost - no dome modelled.
MATCH: REJECTED candidate 0 (score 90.0 point-in-footprint, 1475.4 m2, unnamed) as the neighbouring annex/office building west of the circle. Chosen candidate 1: exact name 'Columbus County Courthouse' (name-sim 1.00), score 25.0, dist 98.5 m from NRHP point, area 1216.6 m2, ML height 9.38 m; its centroid (-78.70360,34.33872) matches the published courthouse location 100 Courthouse Circle (34.338768,-78.703614) within ~6 m. Identity confidence high by name+address convergence; NRHP point is offset into the wrong building, flagged identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -8.5deg from east, computed from footprint outline axes.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001695"; NAME="Columbus County Courthouse"; GERS="af4de39f-6043-416b-a177-3d6797a8b3ab"
ANG=-8.5; EAVE=9.4; TOTAL=11.0
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.36, 0.37, 0.39, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-78.70359719,34.33871206)
FOOTPRINTS=[
 {"gersId": "af4de39f-6043-416b-a177-3d6797a8b3ab", "version": 2, "outline": [[-78.7036927, 34.3388695], [-78.7037754, 34.3388798], [-78.7037875, 34.3388132], [-78.7038174, 34.3388169], [-78.7038241, 34.3387801], [-78.7038359, 34.3387154], [-78.703807, 34.3387118], [-78.7038195, 34.3386432], [-78.7037372, 34.3386329], [-78.7037434, 34.3385994], [-78.7037019, 34.3385942], [-78.7037055, 34.3385744], [-78.7036245, 34.3385643], [-78.7035457, 34.3385545], [-78.7035418, 34.3385761], [-78.7034974, 34.3385706], [-78.7034908, 34.3386072], [-78.7034122, 34.3385975], [-78.7033993, 34.3386687], [-78.703367, 34.3386647], [-78.7033572, 34.3387183], [-78.7033503, 34.3387563], [-78.7033784, 34.3387598], [-78.7033659, 34.3388284], [-78.7034475, 34.3388385], [-78.703445, 34.3388524], [-78.7035604, 34.3388667], [-78.7036903, 34.3388828], [-78.7036927, 34.3388695]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000c63b1b4d09ad53c0520e6613602b4140adaef9a70aad53c03423cd69602b41405af5b9da0aad53c0ffb91e3b5e2b4140c5d622580bad53c0826a285a5e2b4140bfe83c740bad53c08f0475255d2b41400c10bba50bad53c066d3b6065b2b414089ec832c0bad53c078e283e85a2b41405fb2f1600bad53c0a3810ea9582b4140a2bec0070aad53c0c16ca752582b4140a7f1c1210aad53c0fdb8a239572b414084a8b17309ad53c0c2ce030e572b4140fb20cb8209ad53c0a4a1eb67562b4140850a0e2f08ad53c0ec0b3213562b4140742f8be406ad53c0f2b4fcc0552b41409d972fd406ad53c0865a2e76562b41408c74f51906ad53c08c310b48562b41405cc246fe05ad53c05618117b572b4140e0a69ab404ad53c0f180b229572b4140e0617f7e04ad53c0e456f77e592b41407b8505f703ad53c0a367695d592b4140fed9eacd03ad53c042870a1f5b2b41406f08fab003ad53c030e8ce5d5c2b41409f2dd62604ad53c089192b7b5c2b4140c86768f203ad53c05e7aa0ba5e2b4140fdbca94805ad53c017105a0f5f2b414039622d3e05ad53c0e715f4835f2b4140af30332207ad53c00a1ae9fb5f2b4140cc400a4309ad53c0a596f782602b4140c63b1b4d09ad53c0520e6613602b4140",-78.70359719,34.33871206)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main block + four entrance pavilions from footprint frame (u -8.5deg)
    s.walls(-19.0,19.0,-10.5,15.9,0,EAVE)
    s.walls(-7.6,7.3,-16.5,-10.5,0,EAVE)
    s.walls(-11.3,11.5,15.9,17.4,0,EAVE)
    s.walls(-21.7,-19.0,-2.9,8.5,0,EAVE)
    s.walls(19.0,21.7,-2.0,8.2,0,EAVE)
    s.roof_hip(-19.0,19.0,-10.5,15.9,EAVE,TOTAL,inset=7.0,over=0.3)
    s.roof_hip(-7.6,7.3,-16.5,-10.5,EAVE,10.4,inset=2.6,over=0.25)
    s.box(-11.3,11.5,15.9,17.4,EAVE,9.9,mat='roof')
    s.box(-21.7,-19.0,-2.9,8.5,EAVE,9.9,mat='roof')
    s.box(19.0,21.7,-2.0,8.2,EAVE,9.9,mat='roof')
    # STAGE2
    S=((19.0,-10.5),(-19.0,-10.5)); N=((-19.0,15.9),(19.0,15.9))
    W=((-19.0,15.9),(-19.0,-10.5)); E=((19.0,-10.5),(19.0,15.9))
    PF=((7.3,-16.5),(-7.6,-16.5))
    s.win(PF,0.5,2.2,0.15,3.6,'door')
    for t in (0.22,0.78):  # three-part windows in two-storey arches flanking entrance
        s.win(PF,t,1.9,0.9,4.2,'arch'); s.win(PF,t,1.9,5.2,8.6,'arch')
    s.win(PF,0.5,1.8,5.2,8.6,'arch')
    for t in (0.08,0.2,0.32,0.68,0.8,0.92):
        s.win(S,t,1.3,1.0,4.0); s.win(S,t,1.3,5.4,8.7)
        s.win(N,t,1.3,1.0,4.0); s.win(N,t,1.3,5.4,8.7)
    for t in (0.14,0.3,0.7,0.86):
        s.win(W,t,1.3,1.0,4.0); s.win(W,t,1.3,5.4,8.7)
        s.win(E,t,1.3,1.0,4.0); s.win(E,t,1.3,5.4,8.7)
    # STAGE3
    for u in (-5.4,-1.8,1.8,5.4):  # tetrastyle Doric portico columns, south pavilion
        s.column(u,-17.3,0.4,8.9,0.42,mat='trim')
    s.box(-7.6,7.3,-17.9,-16.5,8.9,9.5,mat='trim')  # architrave (lettering not modelled)
    s.roof_gable(-7.6,7.3,-17.9,-16.5,9.5,11.2,axis='v',over=0.2,mat='trim',gable='trim')
    s.box(-2.6,2.6,-17.0,-16.5,4.55,4.8,mat='trim')  # balcony slab
    s.rail(((-2.6,-16.95),(2.6,-16.95)),4.8,5.7,n=11)
    s.band(-19.0,19.0,-10.5,15.9,8.95,9.4,mat='trim',off=0.14)  # Doric cornice
    s.band(-19.0,19.0,-10.5,15.9,0,0.9,mat='trim',off=0.09)  # concrete water table
    for u,v in ((-19.0,-10.5),(19.0,-10.5),(-19.0,15.9),(19.0,15.9)):  # corner pilasters
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,9.4,mat='accent')
    s.steps(PF,0.5,w=4.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 11.0m from storey count + photo/nomination proportion; Overture ML height 9.38099193572998 noted in README.",photo_credit="NRHP nomination (not digitized at NPS; NC HPO extract)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
