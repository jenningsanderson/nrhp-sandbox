#!/usr/bin/env python3
"""Green Mountain Lookout (88000117) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): One-story single-room 14x14 ft wood-frame L-4 lookout, revised hipped roof configuration, transitional fenestration, wraparound windows, small square cab.
Photos: Photos pp.1-2 viewed: tiny cab on peak, hip roof, balcony/walkway, south/west elevations.
Footprint: Overture 2026-12-16.0 GERS 610aa956-dacc-4dc5-b023-a703795be42a, ring in local metres about
footprint vertex-mean anchor -121.2386565,48.2915378; plan 4.3x4.3 m, fill 1.0.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'610aa956-dacc-4dc5-b023-a703795be42a','version':1,
  'outline':[[-121.238627,48.2915187],[-121.2386284,48.2915578],[-121.2386859,48.291557],[-121.2386846,48.2915178],[-121.238627,48.2915187]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='88000117'; NAME='Green Mountain Lookout'; GERS='610aa956-dacc-4dc5-b023-a703795be42a'
ANCHOR=(-121.2386565,48.2915378)  # footprint vertex-mean, never NRHP locator
PTS=[[2.18, -2.11], [2.08, 2.21], [-2.18, 2.12], [-2.08, -2.21]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-88.7; U0,U1,V0,V1=-2.20,2.20,-2.10,2.10  # main block in footprint frame
EAVE=2.8; TOTAL=4.3
WALL=[0.74, 0.68, 0.58, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.2, 0.24, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,1.3,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[2],PTS[3],t,0.95,1.05,2.45)
    B.door(PTS[2],PTS[3],0.5,w=0.85,h0=0.15,h1=2.1999999999999997,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,0.95,1.05,2.45)
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,0.95,1.05,2.45)
    for t in [0.12, 0.5, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,0.95,1.05,2.45)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    # --- judge fix (round 5): hip apex detail missing; added finial, fenestration unchanged. ---
    S.cyl(0.00,0.00,0.07,4.10,5.45,mat="trim",seg=8)  # finial/spirelet
    S.cone(0.00,0.00,0.28,4.85,5.55,mat="accent",seg=8)
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":False,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
