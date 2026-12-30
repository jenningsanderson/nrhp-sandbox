#!/usr/bin/env python3
"""Winningham Farm (94000418) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Rustic log house, concrete foundation, asphalt shingle gable roof, log walls with stone/wood, full-width shed porches front and rear in Southern tradition, cottage entrance door; accessory buildings excluded.
Photos: Photos p.1 viewed: northwest view, low log house, full porch, stone chimneys, gable roof.
Footprint: Overture 2026-12-16.0 GERS 662589ee-7b12-4a60-8d98-ac5671c3e8ba, ring in local metres about
footprint vertex-mean anchor -122.1841546,47.7908494; plan 15.2x13.1 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'662589ee-7b12-4a60-8d98-ac5671c3e8ba','version':2,
  'outline':[[-122.1842532,47.7907876],[-122.1840496,47.7907925],[-122.184056,47.7909113],[-122.1842596,47.7909064],[-122.1842532,47.7907876]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='94000418'; NAME='Winningham Farm'; GERS='662589ee-7b12-4a60-8d98-ac5671c3e8ba'
ANCHOR=(-122.1841546,47.7908494)  # footprint vertex-mean, never NRHP locator
PTS=[[-7.37, -6.84], [7.85, -6.3], [7.37, 6.84], [-7.85, 6.3]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-7.85,7.85,-6.84,6.84  # main block in footprint frame
EAVE=3.4; TOTAL=5.8
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.28, 0.24, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,0.95,1.0,2.5)
    B.door(PTS[0],PTS[1],0.5,w=1.1,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,0.95,1.0,2.5)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,0.95,1.0,2.5)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,0.95,1.0,2.5)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-6.45, -6.91],0.35),([6.94, -6.43],0.35),([6.86, -4.23],0.35),([-6.53, -4.71],0.35))  # porch deck
    B.roof_quad("roof",([-6.45, -7.06],2.9),([6.95, -6.58],2.9),([6.86, -4.23],3.45),([-6.53, -4.71],3.45))  # porch roof
    B.column(-6.46,-6.76,0.35,2.9,r=0.13,square=True)
    B.column(-3.78,-6.66,0.35,2.9,r=0.13,square=True)
    B.column(-1.1,-6.57,0.35,2.9,r=0.13,square=True)
    B.column(1.58,-6.47,0.35,2.9,r=0.13,square=True)
    B.column(4.26,-6.38,0.35,2.9,r=0.13,square=True)
    B.column(6.94,-6.28,0.35,2.9,r=0.13,square=True)
    S.chimney(-3.14,0.00,4.40,6.70,w=0.75,mat="accent")  # chimney 1
    S.chimney(3.14,0.00,4.40,6.70,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, log rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-6.15,0.58,6.80],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.09,0.58,6.76],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.02,0.58,6.72],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.96,0.58,6.68],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.89,0.58,6.65],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.83,0.58,6.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.24,0.58,6.57],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.31,0.58,6.53],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.37,0.58,6.49],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.44,0.58,6.46],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.50,0.58,6.42],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.57,0.58,6.38],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.63,0.58,6.34],[0.07,0.5,0.07])  # baluster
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
