#!/usr/bin/env python3
"""Crosby and Hill Building (605 N. Market St., Wilmington).
Evidence: NPS Text Section 7 + Photos viewed. c.1859, facade 1920, storefront 1959: four-story three-bay commercial building, rectangular plan, bearing-wall brick; Market facade corrugated metal over first-floor posts/foundation/sign, large plate-glass display windows either side of entrance; above, tan brick with brown brick panels and tan piers with corbelled finial bases + pyramidal concrete caps; floors 2-3 three sets of triple windows with transoms, floor 4 three sets multi-pane factory windows; flat roof with parapet; Shipley facade three stories red brick, 2/2 windows, segmental lintels floor 3 (Photo 8). Parcel 117.6 x 45.6 ft.
MATCH: Top candidate exact name, score 48.9, dist 16.1 m, 258.5 m2, floors 4; footprint 18.4x14.2 m is the Market St block only - rear three-story wing/Shipley depth not in footprint, flagged. Anchor = footprint ring vertex-mean, unverified.
Frame u at -26.8 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Facade width in footprint (18.4 m) exceeds parcel frontage 45.6 ft (13.9 m) - footprint may include neighbour bay; modelled to footprint with three documented bays. Stage-5: frontage 13.9 m; rear 3-storey wing added beyond footprint to Shipley St (parcel depth 35.8 m), anchor unchanged/flagged."""
import math, sys
from pathlib import Path
REF="85000148"; NAME='Crosby and Hill Building'; GERS="edf367fb-ae9b-430e-bbb6-c17d36aaefe9"
ANG=-26.8; EAVE=15.0; TOTAL=15.6
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.14, 0.17, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-75.5503389, 39.7422177)
FOOTPRINTS=[
 {'gersId': 'edf367fb-ae9b-430e-bbb6-c17d36aaefe9', 'version': 1, 'outline': [[-75.5504712, 39.7421989], [-75.5502829, 39.7421236], [-75.5502066, 39.7422365], [-75.5503949, 39.7423118], [-75.5504712, 39.7421989]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f4588eeb3ae352c04750a15f00df434013c3c4d537e352c07ecbf7e7fdde4340c642be9536e352c0e1b20a9b01df4340a7d887ab39e352c0ab37b41204df4340f4588eeb3ae352c04750a15f00df4340",-75.5503389,39.7422177)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: Market frontage trimmed to documented parcel width 45.6 ft =
    # 13.9 m (u -6.95..6.95, centred on footprint centre; excess neighbour bay
    # side unknown). Front block keeps footprint depth/front plane v=7.1.
    s.walls(-6.95,6.95,-7.1,7.1,0,15)
    s.box(-6.95,6.95,-7.1,7.1,15,15.35,mat="roof")  # flat roof behind parapet
    # Rear 3-storey wing to Shipley St: parcel depth 117.6 ft = 35.8 m total
    # (v 7.1..-28.7). This extends BEYOND the Overture footprint (which is
    # only the Market block) -- anchor unchanged (footprint vertex-mean,
    # unverified), extension flagged here and in README.
    s.walls(-6.95,6.95,-28.7,-7.1,0,11.2)
    s.box(-6.95,6.95,-28.7,-7.1,11.2,11.45,mat="roof")  # flat roof, Shipley cornice
def openings(s):
    # Market St facade v=7.1: storefront + entrance, 3 bays on 13.9 m
    for u in (-4.6,4.6): s.win(((u-1.8,7.1),(u+1.8,7.1)),0.5,3.3,0.4,3.4)
    s.win(((-1.2,7.1),(1.2,7.1)),0.5,1.8,0.15,3.4,"door")
    for u in (-4.6,0,4.6):
        for h0,h1 in ((4.6,7.4),(8.2,11.0)): s.win(((u-1.7,7.1),(u+1.7,7.1)),0.5,3.1,h0,h1)  # triple windows+transoms
        s.win(((u-1.7,7.1),(u+1.7,7.1)),0.5,3.1,11.8,14.3)  # factory windows
    # Shipley St facade (rear wing end, v=-28.7): 3 storeys, 2/2 windows,
    # segmental-arch lintels on top floor. Party walls left blank.
    for u in (-4.6,0,4.6):
        for h0,h1 in ((1.6,4.0),(5.2,7.6)): s.win(((u-1,-28.7),(u+1,-28.7)),0.5,1.2,h0,h1)
        s.win(((u-1,-28.7),(u+1,-28.7)),0.5,1.2,8.8,11.0,"arch")
def refine(s):
    s.band(-6.95,6.95,-7.1,7.1,14.65,15.35,mat="wall",off=0.14)  # parapet
    s.box(-6.95,6.95,7.05,7.25,3.55,4.35,mat="trim")  # corrugated sign band, front only
    for u in (-6.65,-2.3,2.3,6.65):
        s.box(u-0.4,u+0.4,7.05,7.45,4.35,14.65,mat="wall")  # tan piers
        s.pyramid(u,7.25,0.5,0.35,14.65,15.6,mat="trim")  # pyramidal concrete caps
    for h in (7.55,11.15): s.box(-6.95,6.95,7.08,7.28,h,h+0.35,mat="accent")  # brown panel bands (front)
    s.band(-6.95,6.95,-28.7,-7.1,10.9,11.2,mat="trim",off=0.12)  # rear-wing cornice/corbelling line

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Four stories: eave/parapet 15.0 m, total 15.6 m with parapet finials, from Photo 8 proportions; Overture floors=4 corroborates, no height given.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
