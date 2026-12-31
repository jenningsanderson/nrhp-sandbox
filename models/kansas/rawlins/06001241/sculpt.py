#!/usr/bin/env python3
"""Shirley Opera House (06001241), 503 Main St., Atwood.
Evidence: 1907 two-story red-brick commercial block/opera house, front (south) 43 ft wide x 78 ft deep, limestone foundation, red brick upper front, light gray/cream stucco east/west/north walls, metal roof with stair-step slope to north, two recessed south entrances flanked by four 6-pane plate-glass display windows, two 3-sash pressed-metal oriel windows above entrances with two central double-hung windows, cast-iron compound pilasters, brick corbels, overhanging decorative metal cornice, exterior concrete stair on east to second-floor opera house with landing, 3 exposed east double-hung windows, north rear door/window and upper steel door, no chimneys above roofline now. NPS Photos PDF not digitized; Section 7 text read in full. Mapillary: no panoramas within 300 m.
MATCH: REJECTED point-in-footprint neighbour 030500dc (Lewis Beims & Holster, 544.7 m2, score 90) east of site; chose named OSM footprint 9ab56b26 'Shirley Opera House' score 50.7, dist 14.3 m, 296.7 m2, 12.5x24.7 m vs documented 13.1x23.8 m, between post office west and lawyer east exactly as Section 7 states. Anchor=footprint ring vertex-mean, never NRHP point. Frame u=east width 12.0 m at 1.1deg, v=north depth 24.5 m, front south at -v. NE concrete-block additions outside Overture footprint not modelled (flagged).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06001241"; NAME="Shirley Opera House"; GERS="9ab56b26-22ca-474c-90d9-2015fb78a4a9"
ANG=1.1; EAVE=8.2; TOTAL=9.0
WALL=[0.55, 0.26, 0.2, 1]; ROOF=[0.45, 0.47, 0.5, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-101.04064575,39.80784100)
FOOTPRINTS=[
 {'gersId': '9ab56b26-22ca-474c-90d9-2015fb78a4a9', 'version': 1, 'outline': [[-101.0405782, 39.8079529], [-101.0407189, 39.8079508], [-101.0407133, 39.8077291], [-101.0405726, 39.8077312], [-101.0405782, 39.8079529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008e7b4ed5984259c0ab1a29006be7434010f571239b4259c076638bee6ae74340c800f50b9b4259c08643caaa63e743404787d1bd984259c0bbfa67bc63e743408e7b4ed5984259c0ab1a29006be74340",-101.04064575,39.80784100)
T,_th=uv_transform(ANG)
W=12.0; D=24.5; W2=W/2; D2=D/2
S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); Wf=((-W2,-D2),(-W2,D2)); Ef=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (stucco sides, brick front)
    s.walls(-W2,W2,-D2,D2,0,EAVE,mat='trim',sides='NEW')
    s.walls(-W2,W2,-D2,D2,0,EAVE,mat='wall',sides='S')
    s.roof_shed_v(-W2,W2,-D2,D2,TOTAL,8.35,over=0.25)  # metal, slopes/stair-steps north
    s.box(-W2-0.15,W2+0.15,-D2-0.45,-D2+0.05,7.95,8.45,mat='accent')  # front metal cornice parapet
    # Stage 2: openings - south front symmetry
    for t in (0.08,0.42,0.58,0.92): s.win(S,t,1.9,0.65,3.45)  # 4 display windows
    for t in (0.25,0.75): s.win(S,t,1.8,0.15,3.3,'door')  # recessed double entrances
    for u in (-3.0,3.0):  # oriel windows above entrances
        s.box(u-1.25,u+1.25,-D2-0.6,-D2,4.55,7.45,mat='wall')
        seg=((u+1.25,-D2-0.6),(u-1.25,-D2-0.6))
        for t in (0.22,0.5,0.78): s.win(seg,t,0.62,4.95,7.1)
    for u in (-0.85,0.85):
        seg=((W2,-D2),(-W2,-D2)); s.win(seg,(W2-u)/W,0.95,4.9,7.2)  # central pair
    for t in (0.3,0.55,0.8): s.win(Ef,t,0.95,4.9,7.1)  # east exposed upper windows
    s.win(Ef,0.12,1.0,4.6,6.9,'door')  # east upper entrance at stair landing (north end)
    s.win(N,0.25,1.05,0.15,2.6,'door'); s.win(N,0.62,1.0,0.9,2.6)
    s.win(N,0.5,1.0,4.7,6.9,'door')  # rear upper steel door, no landing
    # Stage 3: corbels, pilasters, oriel cornices, east stair, foundation
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.08)  # limestone foundation
    s.band(-W2,W2,-D2,D2,3.75,4.05,mat='wall',off=0.09)  # corbel course between floors
    s.box(-W2,W2,-D2-0.12,-D2+0.02,7.62,7.95,mat='wall')  # single corbels + centre double (band)
    for u in (-W2+0.25,-4.6,-1.4,1.4,4.6,W2-0.25):
        s.box(u-0.22,u+0.22,-D2-0.16,-D2+0.02,0.15,3.75,mat='accent')  # cast-iron pilasters
    for u in (-3.0,3.0):
        s.box(u-1.4,u+1.4,-D2-0.72,-D2,7.45,7.68,mat='accent')
        s.box(u-1.4,u+1.4,-D2-0.72,-D2,4.32,4.55,mat='accent')  # pressed-metal oriel cornices
    for i in range(9):  # exterior concrete stair up east wall toward north landing
        v=-2.0+i*1.35; s.box(W2,W2+0.95,v,v+1.35,0,0.55*(i+1),mat='trim')
    s.box(W2,W2+1.15,9.6,D2,4.95,5.2,mat='trim')  # landing
    s.rail(((W2+1.1,9.7),(W2+1.1,D2-0.1)),5.2,6.1,n=7)
    s.steps(S,0.25,w=2.2,top=0.3,n=2); s.steps(S,0.75,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.0m inferred from two tall storeys + opera hall in Section 7; no Overture height on chosen footprint.",photo_credit="NRHP nomination (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
