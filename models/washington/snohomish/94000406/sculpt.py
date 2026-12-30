#!/usr/bin/env python3
"""North Creek School (94000406) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): One-room schoolhouse: front-facing gable, full-width hipped-roof porch, strict symmetry, frame construction, wood walls/asphalt roof, single interior space.
Photos: Photos p.1 viewed: southern elevation, front gable, porch posts, symmetric windows, trees.
Footprint: Overture 2026-12-16.0 GERS 0d991d30-0fae-4c24-83f3-930f2870068f, ring in local metres about
footprint vertex-mean anchor -122.1836671,47.7917597; plan 17.8x10.2 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0d991d30-0fae-4c24-83f3-930f2870068f','version':2,
  'outline':[[-122.1837681,47.791697],[-122.1835359,47.7917323],[-122.1835662,47.7918223],[-122.1837984,47.791787],[-122.1837681,47.791697]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='94000406'; NAME='North Creek School'; GERS='0d991d30-0fae-4c24-83f3-930f2870068f'
ANCHOR=(-122.1836671,47.7917597)  # footprint vertex-mean, never NRHP locator
PTS=[[-7.55, -6.93], [9.82, -3.02], [7.55, 6.93], [-9.82, 3.02]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-167.3; U0,U1,V0,V1=-8.90,8.90,-5.10,5.10  # main block in footprint frame
EAVE=3.6; TOTAL=6.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.24, 0.28, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.1,2.8)
    B.door(PTS[0],PTS[1],0.5,w=1.1,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.1,2.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,1.0,1.1,2.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,1.1,2.8)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-6.49, -6.79],0.35),([8.8, -3.35],0.35),([8.32, -1.21],0.35),([-6.97, -4.65],0.35))  # porch deck
    B.roof_quad("roof",([-6.45, -6.94],3.0),([8.83, -3.5],3.0),([8.32, -1.21],3.55),([-6.97, -4.65],3.55))  # porch roof
    B.column(-6.52,-6.65,0.35,3.0,r=0.13,square=False)
    B.column(-2.7,-5.79,0.35,3.0,r=0.13,square=False)
    B.column(1.12,-4.93,0.35,3.0,r=0.13,square=False)
    B.column(4.95,-4.07,0.35,3.0,r=0.13,square=False)
    B.column(8.77,-3.21,0.35,3.0,r=0.13,square=False)
    S.chimney(0.00,0.00,5.00,7.30,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, symmetry unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-6.16,0.58,6.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.94,0.58,6.34],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.73,0.58,6.07],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.51,0.58,5.80],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.30,0.58,5.52],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.08,0.58,5.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.14,0.58,4.97],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.35,0.58,4.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.57,0.58,4.43],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.78,0.58,4.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.00,0.58,3.88],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.21,0.58,3.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.43,0.58,3.33],[0.07,0.5,0.07])  # baluster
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
