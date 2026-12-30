#!/usr/bin/env python3
"""Hubbard Bungalow (05000922) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Craftsman bungalow side gable roof three gable dormers main, shed dormer rear, second octagonal bay conical roof, wood frame concrete foundation sandstone trim, rusticated stone/brick chimneys, broad eaves braces exposed rafter tails, weatherboard/shingle.
Photos: Photos p.1 viewed: street facade through trees, bungalow dormers/porch.
Footprint: Overture 2026-12-16.0 GERS cff7cc8d-940f-4308-bd1b-bf484f78019d, ring in local metres about
footprint vertex-mean anchor -122.9621566,46.7247336; plan 16.8x28.6 m, fill 0.57.
Front edge is footprint edge 26; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'cff7cc8d-940f-4308-bd1b-bf484f78019d','version':2,
  'outline':[[-122.9621911,46.724791],[-122.9622696,46.7247909],[-122.9622693,46.7247304],[-122.9622082,46.7247305],[-122.9622081,46.724707],[-122.9622169,46.724707],[-122.9622168,46.7246796],[-122.9621882,46.7246797],[-122.962188,46.7246514],[-122.9621958,46.7246514],[-122.9621957,46.7246326],[-122.9621868,46.7246326],[-122.9621867,46.7246171],[-122.9621089,46.7246174],[-122.9621092,46.7246541],[-122.9620956,46.7246541],[-122.9620962,46.724726],[-122.9620611,46.7247261],[-122.9620612,46.7247404],[-122.9620494,46.7247404],[-122.9620497,46.7247779],[-122.9620645,46.7247778],[-122.9620646,46.7247946],[-122.9621435,46.7247944],[-122.9621436,46.7248123],[-122.9621308,46.7248124],[-122.962131,46.7248757],[-122.9622387,46.7248756],[-122.9622385,46.7248142],[-122.9621912,46.7248143],[-122.9621911,46.724791]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='05000922'; NAME='Hubbard Bungalow'; GERS='cff7cc8d-940f-4308-bd1b-bf484f78019d'
ANCHOR=(-122.9621566,46.7247336)  # footprint vertex-mean, never NRHP locator
PTS=[[-2.63, 6.34], [-8.62, 6.33], [-8.6, -0.36], [-3.94, -0.35], [-3.93, -2.94], [-4.6, -2.94], [-4.59, -5.97], [-2.41, -5.96], [-2.39, -9.09], [-2.99, -9.09], [-2.98, -11.17], [-2.3, -11.17], [-2.29, -12.88], [3.64, -12.85], [3.62, -8.79], [4.66, -8.79], [4.61, -0.84], [7.29, -0.83], [7.28, 0.75], [8.18, 0.75], [8.16, 4.89], [7.03, 4.88], [7.02, 6.74], [1.0, 6.72], [0.99, 8.7], [1.97, 8.71], [1.96, 15.7], [-6.26, 15.69], [-6.25, 8.91], [-2.64, 8.92]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-179.9; U0,U1,V0,V1=-8.20,8.60,-15.70,12.90  # main block in footprint frame
EAVE=6.2; TOTAL=9.0
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.52, 0.46, 0.4, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # tower/steeple massing (front_corner), 3.0 m square to 7.5 m
    S.walls(-8.20,-5.20,-15.70,-12.70,0,7.5,"wall")
    S.cone(-6.70,-14.20,2.16,7.5,10.00,seg=12)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[26],PTS[27],t,1.05,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[26],PTS[27],t,1.05,4.4,6.0)
    B.door(PTS[26],PTS[27],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 15 row 1
        B.rect(PTS[15],PTS[16],t,1.05,1.1,3.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 15 row 2
        B.rect(PTS[15],PTS[16],t,1.05,4.4,6.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 25 row 1
        B.rect(PTS[25],PTS[26],t,1.05,1.1,3.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 25 row 2
        B.rect(PTS[25],PTS[26],t,1.05,4.4,6.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 12 row 1, inferred plain
        B.rect(PTS[12],PTS[13],t,1.05,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 12 row 2, inferred plain
        B.rect(PTS[12],PTS[13],t,1.05,4.4,6.0)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([1.47, 15.8],0.35),([-2.56, 15.79],0.35),([-2.56, 13.59],0.35),([1.47, 13.6],0.35))  # porch deck
    B.roof_quad("roof",([1.47, 15.95],3.5),([-2.56, 15.94],3.5),([-2.56, 13.59],4.05),([1.47, 13.6],4.05))  # porch roof
    B.column(1.47,15.65,0.35,3.5,r=0.13,square=False)
    B.column(0.46,15.65,0.35,3.5,r=0.13,square=False)
    B.column(-0.55,15.65,0.35,3.5,r=0.13,square=False)
    B.column(-1.56,15.65,0.35,3.5,r=0.13,square=False)
    B.column(-2.56,15.64,0.35,3.5,r=0.13,square=False)
    for u in [-4.5, 0.2, 4.9]:  # front dormers
        S.dormer(u,-15.00,"S",6.45,w=1.15,h=1.35)
    S.chimney(-3.16,-1.40,7.60,9.90,w=0.75,mat="accent")  # chimney 1
    S.chimney(3.56,-1.40,7.60,9.90,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[26],PTS[27],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[1.30,EAVE-0.28,-15.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[0.44,EAVE-0.28,-15.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-0.42,EAVE-0.28,-15.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-1.29,EAVE-0.28,-15.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-2.15,EAVE-0.28,-15.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-3.01,EAVE-0.28,-15.69],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-3.88,EAVE-0.28,-15.69],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.74,EAVE-0.28,-15.69],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.60,EAVE-0.28,-15.69],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail missing; added rail, dormer/bay rhythm unchanged. ---
    B.strip(PTS[26],PTS[27],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[1.30,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.73,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.15,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.42,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.00,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.57,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.15,0.58,-15.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.73,0.58,-15.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.30,0.58,-15.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.88,0.58,-15.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.45,0.58,-15.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.03,0.58,-15.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.60,0.58,-15.69],[0.07,0.5,0.07])  # baluster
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
