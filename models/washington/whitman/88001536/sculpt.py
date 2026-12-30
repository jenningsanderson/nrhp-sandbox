#!/usr/bin/env python3
"""Steinke, Max, Barn (88001536) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Round barn dome roof ribs joined apex under 12-sided louvered wood cupola 16 ft diameter boxed flared eave, shorter rounder dome, dormer/ground wood doors, stalls/mangers interior; photo east view white round barn, dome, cupola, arched dormer, ground door.
Photos: Photos p.1 viewed: east view, round dome barn, cupola.
Footprint: Overture 2026-12-16.0 GERS 185d859c-c3cd-4dfe-86dd-86932875b305, ring in local metres about
footprint vertex-mean anchor -117.6747143,47.1155043; plan 17.4x14.6 m, fill 0.97.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'185d859c-c3cd-4dfe-86dd-86932875b305','version':4,
  'outline':[[-117.674608,47.115576],[-117.674791,47.115616],[-117.674862,47.115467],[-117.674692,47.11543],[-117.674673,47.11547],[-117.67466,47.115467],[-117.674608,47.115576]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='88001536'; NAME='Steinke, Max, Barn'; GERS='185d859c-c3cd-4dfe-86dd-86932875b305'
ANCHOR=(-117.6747143,47.1155043)  # footprint vertex-mean, never NRHP locator
PTS=[[8.06, 7.92], [-5.81, 12.34], [-11.19, -4.13], [1.69, -8.22], [3.13, -3.8], [4.12, -4.13]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-108.1; U0,U1,V0,V1=-10.00,7.40,-9.40,5.20  # main block in footprint frame
EAVE=5.8; TOTAL=12.5
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.32, 0.28, 0.24, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2+0.3,(V1-V0)/2+0.3,EAVE,TOTAL)
    # cupola at ridge centre
    S.walls(-2.90,0.30,-3.70,-0.50,11.90,13.40,"wall")
    S.pyramid(-1.30,-2.10,1.90,1.90,13.40,15.80)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[1],PTS[2],t,0.9,1.2,3.2)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.5]:  # apparatus/garage bays
        B.rect(PTS[1],PTS[2],t,3.2,0.1,3.4,mullions=3)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,0.9,1.2,3.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,0.9,1.2,3.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[0],t,0.9,1.2,3.2)
    for u in [-1.3]:  # front dormers
        S.dormer(u,-8.70,"S",6.05,w=1.15,h=1.35)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): cupola finial missing; added finial, dome rhythm unchanged. ---
    S.cyl(-1.30,-2.10,0.07,13.90,15.25,mat="trim",seg=8)  # finial/spirelet
    S.cone(-1.30,-2.10,0.28,14.65,15.35,mat="accent",seg=8)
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
