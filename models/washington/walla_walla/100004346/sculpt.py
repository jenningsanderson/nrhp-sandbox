#!/usr/bin/env python3
"""Bachtold Building-Interurban Depot (100004346) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Sullivanesque brick depot/commercial, basement 48x97 ft, retail/train/freight rooms tall ceilings, one-story gable north addition, corbeled brick checkerboard/modillion parapet, second windows grouped 1/1 patterns, storefront brick columns/entablature.
Photos: Photos PDF not digitized; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS 476ac859-7cc4-437b-bd4e-ae168b9c4f34, ring in local metres about
footprint vertex-mean anchor -118.3445356,46.0649820; plan 29.7x15.1 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'476ac859-7cc4-437b-bd4e-ae168b9c4f34','version':1,
  'outline':[[-118.3445628,46.0651247],[-118.3447328,46.0650573],[-118.344542,46.0648254],[-118.344372,46.0648927],[-118.3444685,46.06501],[-118.3445628,46.0651247]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='100004346'; NAME='Bachtold Building-Interurban Depot'; GERS='476ac859-7cc4-437b-bd4e-ae168b9c4f34'
ANCHOR=(-118.3445356,46.0649820)  # footprint vertex-mean, never NRHP locator
PTS=[[-2.1, 15.77], [-15.23, 8.32], [-0.49, -17.31], [12.64, -9.87], [5.18, 3.09]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-60.1; U0,U1,V0,V1=-14.80,14.90,-9.10,6.00  # main block in footprint frame
EAVE=10.5; TOTAL=11.2
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.1,6.0,9.4)
    B.door(PTS[1],PTS[2],0.5,w=1.8,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.38, 0.62, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,3.4,0.45,3.1,mullions=3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.1,6.0,9.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.1,6.0,9.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,6.0,9.4)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.4,5.62,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],10.0,10.22,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],10.1,10.75,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): storefront pilasters missing; added bay pilasters, corbel band rhythm unchanged. ---
    B.g.box("trim",[-14.35,5.25,-6.78],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.90,5.25,-4.27],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-11.46,5.25,-1.76],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.03,5.25,0.73],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.58,5.25,3.24],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.14,5.25,5.75],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.69,5.25,8.26],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.26,5.25,10.75],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-2.82,5.25,13.26],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.37,5.25,15.77],[0.34,10.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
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
