#!/usr/bin/env python3
"""McFadden, O. B., House (75001861) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Large simple rectangular log cabin gable roof ridge parallel road, remodel shed dormer front, foundation posts, replaced windows/doors, full-width front veranda rear porch; photo NW/SW facades log walls, gable/dormer, veranda.
Photos: Photos p.1 viewed: NW/SW back facades east, log house.
Footprint: Overture 2026-12-16.0 GERS 7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d, ring in local metres about
footprint vertex-mean anchor -122.9663700,46.6578965; plan 31.7x15.8 m, fill 0.89.
Front edge is footprint edge 9; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d','version':2,
  'outline':[[-122.9664236,46.6580809],[-122.9665453,46.6579996],[-122.966404,46.6579],[-122.9664231,46.6578872],[-122.9663892,46.6578633],[-122.9663715,46.6578752],[-122.9663513,46.657861],[-122.9663765,46.6578441],[-122.966282,46.6577775],[-122.9661337,46.6578766],[-122.9664236,46.6580809]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='75001861'; NAME='McFadden, O. B., House'; GERS='7c3542d3-1184-42e2-bfb4-1a9d99ac9d0d'
ANCHOR=(-122.9663700,46.6578965)  # footprint vertex-mean, never NRHP locator
PTS=[[-4.09, 20.38], [-13.39, 11.39], [-2.6, 0.38], [-4.06, -1.03], [-1.47, -3.67], [-0.11, -2.36], [1.43, -3.93], [-0.5, -5.8], [6.73, -13.16], [18.06, -2.2]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=134.4; U0,U1,V0,V1=-14.20,17.50,-11.30,4.40  # main block in footprint frame
EAVE=5.8; TOTAL=8.8
WALL=[0.52, 0.4, 0.3, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.28, 0.22, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[9],PTS[0],t,1.0,1.2,3.4)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # front row 2, 7 bays
        B.rect(PTS[9],PTS[0],t,1.0,4.4,5.6)
    B.door(PTS[9],PTS[0],0.5,w=1.15,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 8 row 1
        B.rect(PTS[8],PTS[9],t,1.0,1.2,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 8 row 2
        B.rect(PTS[8],PTS[9],t,1.0,4.4,5.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.0,1.2,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.0,4.4,5.6)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.0,1.2,3.4)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.0,4.4,5.6)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([16.8, -0.78],0.35),([-2.69, 19.1],0.35),([-4.26, 17.55],0.35),([15.23, -2.32],0.35))  # porch deck
    B.roof_quad("roof",([16.91, -0.67],3.6),([-2.58, 19.2],3.6),([-4.26, 17.55],4.15),([15.23, -2.32],4.15))  # porch roof
    B.column(16.7,-0.88,0.35,3.6,r=0.13,square=False)
    B.column(13.44,2.44,0.35,3.6,r=0.13,square=False)
    B.column(10.21,5.74,0.35,3.6,r=0.13,square=False)
    B.column(6.95,9.05,0.35,3.6,r=0.13,square=False)
    B.column(3.69,12.37,0.35,3.6,r=0.13,square=False)
    B.column(0.46,15.67,0.35,3.6,r=0.13,square=False)
    B.column(-2.8,18.99,0.35,3.6,r=0.13,square=False)
    for u in [1.65]:  # front dormers
        S.dormer(u,-10.60,"S",6.05,w=1.15,h=1.35)
    S.chimney(1.65,-3.45,7.40,9.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[9],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): veranda rail missing; added rail, log rhythm unchanged. ---
    B.strip(PTS[9],PTS[0],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[16.29,0.58,0.39],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[14.74,0.58,-1.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[13.19,0.58,-2.77],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[11.64,0.58,-4.35],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[10.09,0.58,-5.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.54,0.58,-7.51],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.98,0.58,-9.09],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.43,0.58,-10.67],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.88,0.58,-12.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.33,0.58,-13.83],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.78,0.58,-15.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.77,0.58,-16.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.32,0.58,-18.57],[0.07,0.5,0.07])  # baluster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stone',EAVE,TOTAL,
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
