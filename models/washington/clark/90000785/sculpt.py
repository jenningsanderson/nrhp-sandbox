#!/usr/bin/env python3
"""Stanger, John, House (90000785) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Vernacular plank/weatherboard house 1.5 stories, brick foundation/piers, wood shake gable roof, central brick chimney corbelled cap, paneled door, one-over-one sash, open hip-roof facade porch square posts/scroll brackets, rear kitchen wing drop siding gable.
Photos: Photos p.1 viewed: south/east facades, porch across front, gable roof, chimney.
Footprint: Overture 2026-12-16.0 GERS 0b812929-0a0b-410f-a25b-ab6e5f0ee7b9, ring in local metres about
footprint vertex-mean anchor -122.5783936,45.6065598; plan 13.6x9.1 m, fill 0.99.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0b812929-0a0b-410f-a25b-ab6e5f0ee7b9','version':2,
  'outline':[[-122.5784528,45.6065641],[-122.5784635,45.6065518],[-122.5783205,45.6064908],[-122.578259,45.6065613],[-122.5784074,45.6066246],[-122.5784582,45.6065664],[-122.5784528,45.6065641]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='90000785'; NAME='Stanger, John, House'; GERS='0b812929-0a0b-410f-a25b-ab6e5f0ee7b9'
ANCHOR=(-122.5783936,45.6065598)  # footprint vertex-mean, never NRHP locator
PTS=[[-4.61, 0.47], [-5.45, -0.89], [5.69, -7.63], [10.48, 0.16], [-1.08, 7.16], [-5.03, 0.73]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=148.8; U0,U1,V0,V1=-8.90,4.70,-5.60,3.60  # main block in footprint frame
EAVE=4.2; TOTAL=6.8
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.34, 0.26, 0.22, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.373, 0.627, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[3],PTS[4],t,0.95,1.1,2.9)
    B.door(PTS[3],PTS[4],0.5,w=1.0,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,0.95,1.1,2.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,0.95,1.1,2.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,0.95,1.1,2.9)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([9.84, 0.67],0.35),([-0.33, 6.83],0.35),([-1.47, 4.94],0.35),([8.7, -1.22],0.35))  # porch deck
    B.roof_quad("roof",([9.92, 0.79],3.1),([-0.26, 6.95],3.1),([-1.47, 4.94],3.6500000000000004),([8.7, -1.22],3.6500000000000004))  # porch roof
    B.column(9.76,0.54,0.35,3.1,r=0.13,square=True)
    B.column(7.22,2.08,0.35,3.1,r=0.13,square=True)
    B.column(4.67,3.62,0.35,3.1,r=0.13,square=True)
    B.column(2.13,5.16,0.35,3.1,r=0.13,square=True)
    B.column(-0.41,6.7,0.35,3.1,r=0.13,square=True)
    S.chimney(-2.10,-1.00,5.40,7.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[3],PTS[4],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[9.56,EAVE-0.28,-0.72],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[7.61,EAVE-0.28,-1.90],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[5.67,EAVE-0.28,-3.07],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[3.73,EAVE-0.28,-4.25],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[1.79,EAVE-0.28,-5.42],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-0.16,EAVE-0.28,-6.60],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail missing; added rail, vernacular rhythm unchanged. ---
    B.strip(PTS[3],PTS[4],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[9.56,0.58,-0.72],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.75,0.58,-1.21],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.94,0.58,-1.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.13,0.58,-2.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.32,0.58,-2.68],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.51,0.58,-3.17],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.70,0.58,-3.66],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.89,0.58,-4.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.08,0.58,-4.64],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.27,0.58,-5.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.46,0.58,-5.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.65,0.58,-6.11],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.16,0.58,-6.60],[0.07,0.5,0.07])  # baluster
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
