#!/usr/bin/env python3
"""Old Bridgeville Fire House (102 William St., Bridgeville).
Evidence: NPS Text Sec.7 + Photos p.1 (view from northeast) viewed. 1911, 25x35 ft, two-story gable-roofed rock-faced warm-gray concrete brick, corner pilasters, segmentally arched openings, circular-arched attic windows in gable ends, molded box cornices, cupola-bell tower astride roof near front; front pair of wide hinged paneled garage doors (widened 1923) + small side doorway; second floor two windows front/rear, three each side.
MATCH: REASSIGNED outside candidate list. Top candidate cedbd5d0 (Parsell Hardesty Chapel, 529 m2, score 39.8) and candidate ef6c243b (194 m2 house) rejected on name/size: neither can be a 25x35 ft (81 m2) fire house. NRHP point is ~190 m SW of the building. Chosen footprint 462618aa at the museum address coordinates (38.74299,-75.601122) measures 10.6x7.3 m = 35x24 ft, matching the nomination dimensions almost exactly; identity confident.
Frame u at -72 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000856"; NAME="Old Bridgeville Fire House"; GERS="462618aa-114f-423a-9fb6-5110415bd4dc"
ANG=-72; EAVE=6.4; TOTAL=11.0
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.6011852, 38.74293715)
FOOTPRINTS=[
 {'gersId': '462618aa-114f-423a-9fb6-5110415bd4dc', 'version': 2, 'outline': [[-75.6011397, 38.7429839], [-75.6012575, 38.7429536], [-75.6012307, 38.7428904], [-75.6011129, 38.7429207], [-75.6011397, 38.7429839]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f2f4a51279e652c02efaaf181a5f434062bebc007be652c00539831a195f43407a7654907ae652c095415a08175f43400aad3da278e652c0be028706185f4340f2f4a51279e652c02efaaf181a5f4340",-75.6011852,38.74293715)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.85,3.85,-5.5,5.5,0,0.35,mat='trim')
    s.walls(-3.65,3.65,-5.3,5.3,0,6.4)
    s.roof_gable(-3.65,3.65,-5.3,5.3,6.4,8.8,axis="v",over=0.4)
    s.box(-0.85,0.85,2.4,4.1,8.3,8.75,mat='wall')  # cupola base astride ridge near front
def openings(s):
    F=((-3.65,5.3),(3.65,5.3)); R=((3.65,-5.3),(-3.65,-5.3))
    s.win(F,0.30,2.7,0.1,3.1,"door",mat='trim'); s.win(F,0.79,1.05,0.1,2.7,"door",mat='trim')
    for t in (0.27,0.73): s.win(F,t,0.95,3.95,5.75,"arch")
    s.win(F,0.5,0.85,6.75,8.05,"arch")  # circular/segmental attic window, front gable
    for t in (0.27,0.73): s.win(R,t,0.95,3.95,5.75,"arch")
    s.win(R,0.5,0.85,6.75,8.05,"arch"); s.win(R,0.5,1.05,0.1,2.7,"door",mat='trim')
    for seg in (((3.65,5.3),(3.65,-5.3)),((-3.65,-5.3),(-3.65,5.3))):
        for t in (0.2,0.5,0.8): s.win(seg,t,0.95,3.95,5.75,"arch")
        for t in (0.28,0.72): s.win(seg,t,0.95,0.95,2.75,"arch")
def refine(s):
    for u in (-3.65,3.65):
        for v in (-5.3,5.3): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,6.4,mat='wall')  # corner pilasters
    s.band(-3.65,3.65,-5.3,5.3,6.05,6.42,mat='trim',off=0.12)  # molded box cornice
    for u,v in ((-0.72,2.55),(0.72,2.55),(-0.72,3.95),(0.72,3.95)): s.column(u,v,8.75,10.05,0.09)
    s.box(-0.62,0.62,2.65,3.85,8.85,9.55,mat='accent')  # bell chamber
    s.pyramid(0,3.25,1.05,1.05,10.05,11.0)
    s.chimney(1.4,-3.4,7.6,9.3,0.7)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 8.8 m, cupola top 11.0 m from Photo 1 proportions (two stories + attic gable + bell cupola); Overture height 3.89 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
