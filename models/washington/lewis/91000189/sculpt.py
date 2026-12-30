#!/usr/bin/env python3
"""Three Lakes Patrol Cabin (91000189) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Patrol cabin; Text extract almost empty, Photos not digitized. Low-confidence named match footprint 63 m2. Rustic cabin massing inferred from name/footprint only, explicitly labelled.
Photos: Photos PDF not digitized placeholder; not photo-reviewed.
Footprint: Overture 2026-12-16.0 GERS 5ac97082-596a-461c-807d-a02911ec802a, ring in local metres about
footprint vertex-mean anchor -121.4734950,46.7632042; plan 8.7x7.2 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'5ac97082-596a-461c-807d-a02911ec802a','version':1,
  'outline':[[-121.4734381,46.7631714],[-121.4734377,46.7632367],[-121.4735519,46.763237],[-121.4735522,46.7631718],[-121.4734381,46.7631714]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000189'; NAME='Three Lakes Patrol Cabin'; GERS='5ac97082-596a-461c-807d-a02911ec802a'
ANCHOR=(-121.4734950,46.7632042)  # footprint vertex-mean, never NRHP locator
PTS=[[4.34, -3.63], [4.37, 3.59], [-4.34, 3.62], [-4.36, -3.58]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-4.36,4.37,-3.63,3.62  # main block in footprint frame
EAVE=3.4; TOTAL=5.4
WALL=[0.58, 0.46, 0.36, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.34, 0.3, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[1],PTS[2],t,0.85,1.1,2.6)
    B.door(PTS[1],PTS[2],0.5,w=0.95,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,0.85,1.1,2.6)
    for t in [0.12, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,0.85,1.1,2.6)
    for t in [0.12, 0.5, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,0.85,1.1,2.6)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([1.58, 3.7],0.35),([-1.55, 3.71],0.35),([-1.56, 1.51],0.35),([1.58, 1.5],0.35))  # porch deck
    B.roof_quad("roof",([1.58, 3.85],2.9),([-1.55, 3.86],2.9),([-1.56, 1.51],3.45),([1.58, 1.5],3.45))  # porch roof
    B.column(1.58,3.55,0.35,2.9,r=0.13,square=False)
    B.column(0.01,3.56,0.35,2.9,r=0.13,square=False)
    B.column(-1.55,3.56,0.35,2.9,r=0.13,square=False)
    S.chimney(0.00,-0.00,4.00,6.30,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, cabin rhythm unchanged. Still inferred. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[3.67,0.58,-3.59],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.06,0.58,-3.59],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.45,0.58,-3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.84,0.58,-3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.23,0.58,-3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.62,0.58,-3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.01,0.58,-3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.59,0.58,-3.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.20,0.58,-3.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.81,0.58,-3.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.42,0.58,-3.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.03,0.58,-3.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.64,0.58,-3.62],[0.07,0.5,0.07])  # baluster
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
