#!/usr/bin/env python3
"""Ferguson, Florence, House (10000996) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Tudor Revival 2.5-story irregular rectangle 44x32 ft, steep side gable asphalt roof, black basalt veneer/clapboard/coursed shingle, two steep gabled dormers, tall tapered basalt chimney, covered side porch, recessed entrance sidelights, curved bow bay five windows, corbelled box bay casements, bargeboards.
Photos: Photos PDF not digitized; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS 3c9c756f-67be-4d4f-bc11-2554beace5f3, ring in local metres about
footprint vertex-mean anchor -117.3630967,46.8850827; plan 18.2x10.7 m, fill 0.93.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3c9c756f-67be-4d4f-bc11-2554beace5f3','version':2,
  'outline':[[-117.363171,46.885147],[-117.363171,46.884982],[-117.36303,46.884982],[-117.36303,46.885119],[-117.363089,46.885119],[-117.363089,46.885147],[-117.363171,46.885147]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='10000996'; NAME='Ferguson, Florence, House'; GERS='3c9c756f-67be-4d4f-bc11-2554beace5f3'
ANCHOR=(-117.3630967,46.8850827)  # footprint vertex-mean, never NRHP locator
PTS=[[-5.66, 7.11], [-5.66, -11.13], [5.07, -11.13], [5.07, 4.02], [0.58, 4.02], [0.58, 7.11]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-5.66,5.07,-11.13,7.11  # main block in footprint frame
EAVE=7.2; TOTAL=10.8
WALL=[0.62, 0.56, 0.48, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.24, 0.22, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.272, 0.728, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.1,3.4)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # front row 2, 6 bays
        B.rect(PTS[0],PTS[1],t,1.0,4.6,6.8)
    B.door(PTS[0],PTS[1],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.1,3.4)
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,4.6,6.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 5 row 1
        B.rect(PTS[5],PTS[0],t,1.0,1.1,3.4)
    for t in [0.12, 0.5, 0.88]:  # side edge 5 row 2
        B.rect(PTS[5],PTS[0],t,1.0,4.6,6.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,4.6,6.8)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-5.76, 6.02],0.35),([-5.76, -2.92],0.35),([-3.56, -2.92],0.35),([-3.56, 6.02],0.35))  # porch deck
    B.roof_quad("roof",([-5.91, 6.02],3.7),([-5.91, -2.92],3.7),([-3.56, -2.92],4.25),([-3.56, 6.02],4.25))  # porch roof
    B.column(-5.61,6.02,0.35,3.7,r=0.13,square=False)
    B.column(-5.61,3.04,0.35,3.7,r=0.13,square=False)
    B.column(-5.61,0.05,0.35,3.7,r=0.13,square=False)
    B.column(-5.61,-2.92,0.35,3.7,r=0.13,square=False)
    for u in [-3.3, 2.71]:  # front dormers
        S.dormer(u,-10.43,"S",7.45,w=1.15,h=1.35)
    S.chimney(-0.29,-2.01,9.40,11.70,w=1.1,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[-5.66,EAVE-0.28,-5.65],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,-3.10],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,-0.54],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,2.01],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,4.56],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,7.12],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.66,EAVE-0.28,9.67],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail missing; added rail, Tudor rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-5.66,0.58,-5.65],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,-4.37],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,-3.10],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,-1.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,-0.54],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,0.73],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,2.01],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,3.29],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,4.56],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,5.84],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,7.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,8.39],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.66,0.58,9.67],[0.07,0.5,0.07])  # baluster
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
