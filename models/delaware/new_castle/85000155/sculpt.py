#!/usr/bin/env python3
"""Reynold's Candy Company Building (703 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed. 1929 three-story three-bay bearing-wall brick, white terra-cotta Italian Renaissance Market facade, curved cast-metal canopy on tie-rods over recessed central twin doors flanked by wood-frame display windows, sign band + transom, paired central 1/1 windows floors 2-3 (3rd central segmental arch), ornate vine-relief terra-cotta panels between floors, denticulated cornice, flat roof. Shipley (rear) red brick: basement door, tall multi-pane 1st, three 8/8 windows floors 2-3, metal fire escape.
MATCH DECISION (shared-footprint trap): top candidate 405e012d Braunstein's Building (652.5 m2, score 38.8, 14.4 m) REJECTED - it is the even-numbered east-side 704-706 building across Market St. Reynold's lot is 21.5 ft wide x 117.6 ft deep, west side, beginning 20 ft north of NW corner Market/W.7th. Chosen 2b5c0a12 (named Cavanaugh's Restaurant, a later use; score 33.3, dist 6.7 m, 243.4 m2) is 7.0 m frontage x 35.8 m depth west-side between the 701 corner footprint (abf91d3e Dunkin') and the merged 705-707 footprint (33f0b1d7, 525.9 m2) - lot dimensions and street sequence converge. Frame u S->N along Market frontage (62 deg), v into building to Shipley St.; facade v=-17.9, rear v=+17.9. Anchor = chosen footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="85000155"; NAME="Reynold's Candy Company Building"; GERS="2b5c0a12-8bb8-430a-9900-d9f2f63506f9"
ANG=62; EAVE=12.2; TOTAL=12.6
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="stone"
ANCHOR=(-75.549985075, 39.742906850000004)
FOOTPRINTS=[
 {'gersId': '2b5c0a12-8bb8-430a-9900-d9f2f63506f9', 'version': 1, 'outline': [[-75.5501538, 39.7430097], [-75.5501877, 39.7429539], [-75.5498173, 39.7428054], [-75.5497815, 39.7428584], [-75.5501538, 39.7430097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004ab148b835e352c02e0e1df11adf4340558a784636e352c0c477071d19df43409a91e63430e352c06725523f14df4340889cbe9e2fe352c08ac7eafb15df43404ab148b835e352c02e0e1df11adf4340",-75.549985075,39.742906850000004)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.4,3.4,-17.9,17.9,0,0.3,mat='trim')
    s.walls(-3.4,3.4,-17.9,17.9,0,12.2)
    s.box(-3.3,3.3,-17.8,17.8,12.2,12.45,mat='roof')  # flat roof behind parapet
def openings(s):
    F=((-3.4,-17.9),(3.4,-17.9)); R=((3.4,17.9),(-3.4,17.9))
    s.win(F,0.22,2.2,0.4,3.6); s.win(F,0.78,2.2,0.4,3.6)  # display windows
    s.win(F,0.5,1.7,0.1,3.4,"door")  # recessed twin doors
    for h0,h1 in ((5.6,8.2),(9.0,11.6)):  # floors 2-3, paired centre
        s.win(F,0.18,1.05,h0,h1); s.win(F,0.82,1.05,h0,h1)
        s.win(F,0.5,1.9,h0,h1,"arch" if h0>8 else "rect")
    s.win(R,0.85,1.0,0.1,2.4,"door")  # Shipley basement/entrance door
    for t in (0.22,0.5,0.72): s.win(R,t,1.1,0.6,3.6)  # tall multi-pane 1st
    for h0,h1 in ((5.6,8.0),(9.0,11.4)):
        for t in (0.22,0.5,0.78): s.win(R,t,1.05,h0,h1)  # three 8/8
def refine(s):
    s.box(-3.25,3.25,-19.15,-17.85,3.85,4.08,mat='accent')  # curved canopy (flat approx)
    for u in (-3.0,-1.0,1.0,3.0): s.column(u,-18.95,4.08,5.0,0.025,mat='accent')  # tie-rod stubs
    s.box(-3.4,3.4,-18.02,-17.86,4.35,5.25,mat='trim')  # sign band + transom zone
    for u,w in ((-2.18,1.3),(0,2.2),(2.18,1.3)):  # vine-relief panels between floors
        s.box(u-w/2,u+w/2,-18.04,-17.86,8.35,8.9,mat='trim')
    s.band(-3.4,3.4,-17.9,17.9,11.85,12.35,mat='trim',off=0.16)  # denticulated cornice
    s.brackets(((-3.4,-17.9),(3.4,-17.9)),11.85,n=14)
    for h in (5.35,8.75):  # Shipley fire-escape platforms
        s.box(-2.6,2.6,17.9,18.85,h,h+0.12,mat='accent')
        s.rail(((-2.6,18.8),(2.6,18.8)),h+0.12,h+1.0,n=12)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"3-story 1929 terra-cotta facade, tall restaurant first floor; eave 12.2/cornice 12.6 m from Photo p.1 proportions; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
