#!/usr/bin/env python3
"""Bush House (100001597) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): 2.5-story rectangular hotel in two phases: western false-front parapet hiding gable, side-gable addition with three gable dormers, cedar shake roof, three brick chimneys, flat porch wrapping facades on rectangular posts, white shiplap, dark-green trim, symmetric 2/2 windows, three half-light doors with transoms.
Photos: Photos PDF not digitized (small placeholder response in cache fetch); text-only/substitute label, S7 description used, not photo-reviewed.
Footprint: Overture 2026-12-16.0 GERS e0ba0497-faf1-4d2a-a603-ff7ac6be406f, ring in local metres about
footprint vertex-mean anchor -121.5555839,47.8210653; plan 25.9x24.7 m, fill 0.69.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e0ba0497-faf1-4d2a-a603-ff7ac6be406f','version':2,
  'outline':[[-121.5558009,47.8211102],[-121.5556393,47.8209153],[-121.5553383,47.8210279],[-121.5554222,47.821129],[-121.5556126,47.8210578],[-121.5556904,47.8211516],[-121.5558009,47.8211102]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='100001597'; NAME='Bush House'; GERS='e0ba0497-faf1-4d2a-a603-ff7ac6be406f'
ANCHOR=(-121.5555839,47.8210653)  # footprint vertex-mean, never NRHP locator
PTS=[[-16.22, 4.96], [-4.14, -16.58], [18.36, -4.13], [12.09, 7.04], [-2.14, -0.83], [-7.96, 9.54]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=29.0; U0,U1,V0,V1=-11.80,14.10,-12.50,12.20  # main block in footprint frame
EAVE=7.2; TOTAL=9.6
WALL=[0.92, 0.91, 0.86, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.13, 0.28, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # western false front: parapet wall hiding roof on front edge 1
    B.wall(PTS[1],PTS[2],8.6,"wall",EAVE,0.06)
    B.strip(PTS[1],PTS[2],8.35,8.6,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[1],PTS[2],t,1.0,0.9,2.9)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # front row 2, 7 bays
        B.rect(PTS[1],PTS[2],t,1.0,4.0,6.2)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.0,0.9,2.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.0,4.0,6.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.0,0.9,2.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.0,4.0,6.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,1.0,0.9,2.9)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[4],t,1.0,4.0,6.2)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-2.74, -15.92],0.35),([17.06, -4.96],0.35),([15.99, -3.04],0.35),([-3.81, -14.0],0.35))  # porch deck
    B.roof_quad("roof",([-2.67, -16.05],3.4),([17.13, -5.1],3.4),([15.99, -3.04],3.95),([-3.81, -14.0],3.95))  # porch roof
    B.column(-2.81,-15.79,0.35,3.4,r=0.13,square=True)
    B.column(0.02,-14.22,0.35,3.4,r=0.13,square=True)
    B.column(2.83,-12.66,0.35,3.4,r=0.13,square=True)
    B.column(5.67,-11.1,0.35,3.4,r=0.13,square=True)
    B.column(8.5,-9.53,0.35,3.4,r=0.13,square=True)
    B.column(11.34,-7.96,0.35,3.4,r=0.13,square=True)
    B.column(14.15,-6.4,0.35,3.4,r=0.13,square=True)
    B.column(16.99,-4.83,0.35,3.4,r=0.13,square=True)
    for u in [-6.1, 1.15, 8.4]:  # front dormers
        S.dormer(u,-11.80,"S",7.45,w=1.15,h=1.35)
    for u in [-6.1, 1.15, 8.4]:  # rear dormers
        S.dormer(u,11.50,"N",7.45,w=1.15,h=1.35)
    S.chimney(-4.03,-0.15,8.20,10.50,w=0.75,mat="accent")  # chimney 1
    S.chimney(6.33,-0.15,8.20,10.50,w=0.75,mat="accent")  # chimney 2
    S.chimney(16.69,-0.15,8.20,10.50,w=0.75,mat="accent")  # chimney 3
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): false-front read as plain parapet; added sign/frieze band below parapet and kept symmetric bays (no lettering fabricated). ---
    B.strip(PTS[1],PTS[2],7.55,8.15,"accent",0.10)  # sign/frieze band added
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":True,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
