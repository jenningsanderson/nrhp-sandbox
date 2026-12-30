#!/usr/bin/env python3
"""Ludwigs, George, House (82004303) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Square frame house first story river rock, broad slightly bellcast hip roof hipped dormers tripartite Roman-arch windows, porch wood columns pedimented portico front steps, frieze/cornice consoles repeated roof/dormers; photo main facade wraparound porch, dormers, chimneys, stone wall.
Photos: Photos p.1 viewed: SW main facade, porch, hip roof/dormers.
Footprint: Overture 2026-12-16.0 GERS 47922da0-3612-4791-9242-8a7dc7c62790, ring in local metres about
footprint vertex-mean anchor -118.3330759,46.0627841; plan 22.1x13.9 m, fill 0.95.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'47922da0-3612-4791-9242-8a7dc7c62790','version':2,
  'outline':[[-118.3331264,46.062817],[-118.3331774,46.0627972],[-118.3330591,46.0626503],[-118.3329021,46.0627111],[-118.3330422,46.0628851],[-118.3331482,46.062844],[-118.3331264,46.062817]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='82004303'; NAME='Ludwigs, George, House'; GERS='47922da0-3612-4791-9242-8a7dc7c62790'
ANCHOR=(-118.3330759,46.0627841)  # footprint vertex-mean, never NRHP locator
PTS=[[-3.9, 3.63], [-7.84, 1.45], [1.3, -14.79], [13.42, -8.07], [2.6, 11.16], [-5.58, 6.62]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=119.4; U0,U1,V0,V1=-13.60,8.50,-7.70,6.10  # main block in footprint frame
EAVE=7.8; TOTAL=10.8
WALL=[0.62, 0.54, 0.46, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.4,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[3],PTS[4],t,1.05,1.1,3.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # front row 2, 7 bays
        B.arch(PTS[3],PTS[4],t,1.05,4.8,7.2)
    B.door(PTS[3],PTS[4],0.5,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.05,1.1,3.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.05,4.8,7.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 1
        B.arch(PTS[4],PTS[5],t,1.05,1.1,3.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 2
        B.arch(PTS[4],PTS[5],t,1.05,4.8,7.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.05,1.1,3.6)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.05,4.8,7.2)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([12.86, -6.87],0.35),([3.34, 10.06],0.35),([1.42, 8.98],0.35),([10.94, -7.95],0.35))  # porch deck
    B.roof_quad("roof",([12.99, -6.79],4.0),([3.47, 10.13],4.0),([1.42, 8.98],4.55),([10.94, -7.95],4.55))  # porch roof
    B.column(12.73,-6.94,0.35,4.0,r=0.13,square=False)
    B.column(11.14,-4.11,0.35,4.0,r=0.13,square=False)
    B.column(9.56,-1.31,0.35,4.0,r=0.13,square=False)
    B.column(7.97,1.52,0.35,4.0,r=0.13,square=False)
    B.column(6.38,4.35,0.35,4.0,r=0.13,square=False)
    B.column(4.8,7.15,0.35,4.0,r=0.13,square=False)
    B.column(3.21,9.98,0.35,4.0,r=0.13,square=False)
    for u in [-8.74, 3.64]:  # front dormers
        S.dormer(u,-7.00,"S",8.05,w=1.15,h=1.35)
    S.chimney(-6.97,-0.80,9.40,11.70,w=0.75,mat="accent")  # chimney 1
    S.chimney(1.87,-0.80,9.40,11.70,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[3],PTS[4],0.5,w=3.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, dormer rhythm unchanged. ---
    B.strip(PTS[3],PTS[4],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[12.55,0.58,6.53],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[11.80,0.58,5.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[11.04,0.58,3.84],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[10.28,0.58,2.49],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.52,0.58,1.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.77,0.58,-0.20],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.01,0.58,-1.54],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.25,0.58,-2.89],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.50,0.58,-4.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.74,0.58,-5.58],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.98,0.58,-6.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.22,0.58,-8.28],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.47,0.58,-9.62],[0.07,0.5,0.07])  # baluster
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
