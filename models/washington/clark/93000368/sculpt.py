#!/usr/bin/env python3
"""Roffler, John, House (93000368) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Queen Anne two-story wood frame, L wings, open porch wraps facade between wings sheltering square entry bay, engaged turret rises through eaves above roof, drop siding first story/shingles upper, brick chimney at wing juncture, cutaway/box bays tall double-hung windows.
Photos: Photos p.1 viewed: looking SW, conical turret centre, gable wings, wraparound porch.
Footprint: Overture 2026-12-16.0 GERS f644bc4f-a542-4312-939e-657ad5fae95b, ring in local metres about
footprint vertex-mean anchor -122.4058723,45.5904779; plan 11.3x11.8 m, fill 0.77.
Front edge is footprint edge 14; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'f644bc4f-a542-4312-939e-657ad5fae95b','version':1,
  'outline':[[-122.4059578,45.5904275],[-122.4059152,45.5904287],[-122.4059159,45.5904403],[-122.4058807,45.5904413],[-122.4058812,45.5904494],[-122.4058229,45.5904511],[-122.4058232,45.5904574],[-122.4058081,45.5904676],[-122.4058091,45.5904849],[-122.405826,45.5904952],[-122.4058274,45.5905195],[-122.405853,45.5905331],[-122.4059009,45.5905317],[-122.4059003,45.5905216],[-122.4059632,45.5905199],[-122.4059578,45.5904275]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='93000368'; NAME='Roffler, John, House'; GERS='f644bc4f-a542-4312-939e-657ad5fae95b'
ANCHOR=(-122.4058723,45.5904779)  # footprint vertex-mean, never NRHP locator
PTS=[[-6.66, -5.58], [-3.34, -5.44], [-3.39, -4.16], [-0.65, -4.05], [-0.69, -3.16], [3.85, -2.97], [3.83, -2.27], [5.0, -1.14], [4.93, 0.77], [3.61, 1.91], [3.5, 4.59], [1.51, 6.1], [-2.23, 5.94], [-2.18, 4.83], [-7.08, 4.64]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-87.6; U0,U1,V0,V1=-6.00,5.30,-6.90,5.00  # main block in footprint frame
EAVE=7.0; TOTAL=10.2
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.28, 0.24, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # tower/steeple massing (front_center), 3.0 m square to 9.2 m
    S.walls(-1.85,1.15,-6.90,-3.90,0,9.2,"wall")
    S.cone(-0.35,-5.40,2.16,9.2,12.00,seg=12)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[14],PTS[0],t,1.0,1.0,3.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[14],PTS[0],t,1.0,4.4,6.6)
    B.door(PTS[14],PTS[0],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 13 row 1
        B.rect(PTS[13],PTS[14],t,1.0,1.0,3.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 13 row 2
        B.rect(PTS[13],PTS[14],t,1.0,4.4,6.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,1.0,1.0,3.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 2
        B.rect(PTS[4],PTS[5],t,1.0,4.4,6.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 9 row 1, inferred plain
        B.rect(PTS[9],PTS[10],t,1.0,1.0,3.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 9 row 2, inferred plain
        B.rect(PTS[9],PTS[10],t,1.0,4.4,6.6)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-7.15, 4.02],0.35),([-6.79, -4.97],0.35),([-4.59, -4.88],0.35),([-4.96, 4.11],0.35))  # porch deck
    B.roof_quad("roof",([-7.3, 4.02],3.6),([-6.93, -4.98],3.6),([-4.59, -4.88],4.15),([-4.96, 4.11],4.15))  # porch roof
    B.column(-7.0,4.03,0.35,3.6,r=0.13,square=False)
    B.column(-6.93,2.23,0.35,3.6,r=0.13,square=False)
    B.column(-6.86,0.43,0.35,3.6,r=0.13,square=False)
    B.column(-6.78,-1.37,0.35,3.6,r=0.13,square=False)
    B.column(-6.71,-3.17,0.35,3.6,r=0.13,square=False)
    B.column(-6.64,-4.96,0.35,3.6,r=0.13,square=False)
    S.chimney(-0.35,-0.95,8.80,11.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[14],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): turret windows missing; added tower windows, porch rhythm unchanged. ---
    S.win(((-1.85,-6.90),(1.15,-6.90)),0.5,0.85,6.90,8.65,kind="rect")  # tower/belfry opening
    S.win(((-1.85,-6.90),(1.15,-6.90)),0.5,0.6,4.00,5.80,kind="rect")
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
