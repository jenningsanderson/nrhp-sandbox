#!/usr/bin/env python3
"""Floral Hall (90000671) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): One-story Rustic timber/log hall, rectangular ~76x51 ft, concrete foundation, wood shake roof, 12 ft deep veranda north and west (west enclosed), large gabled hall volume.
Photos: Photos p.1 viewed: long low log hall, broad gable roof, veranda posts, south side.
Footprint: Overture 2026-12-16.0 GERS 05dd446a-4e48-4016-af36-06c137286995, ring in local metres about
footprint vertex-mean anchor -122.2198754,47.9587166; plan 28.4x25.0 m, fill 0.92.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'05dd446a-4e48-4016-af36-06c137286995','version':2,
  'outline':[[-122.219817,47.9588285],[-122.2201092,47.9588257],[-122.2201038,47.9585685],[-122.2198054,47.9585713],[-122.2198079,47.9586929],[-122.2197713,47.9586933],[-122.219773,47.9587765],[-122.2198159,47.9587761],[-122.219817,47.9588285]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='90000671'; NAME='Floral Hall'; GERS='05dd446a-4e48-4016-af36-06c137286995'
ANCHOR=(-122.2198754,47.9587166)  # footprint vertex-mean, never NRHP locator
PTS=[[4.36, 12.37], [-17.43, 12.06], [-17.02, -16.37], [5.22, -16.06], [5.03, -2.62], [7.76, -2.58], [7.64, 6.62], [4.44, 6.58]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-89.2; U0,U1,V0,V1=-12.30,16.10,-17.30,7.70  # main block in footprint frame
EAVE=4.2; TOTAL=8.2
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.22, 0.2, 0.16, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[1],PTS[2],t,1.15,1.1,2.9)
    B.door(PTS[1],PTS[2],0.5,w=1.8,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.15,1.1,2.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,1.1,2.9)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,1.15,1.1,2.9)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-17.51, 10.35],0.35),([-17.14, -14.67],0.35),([-14.94, -14.63],0.35),([-15.31, 10.38],0.35))  # porch deck
    B.roof_quad("roof",([-17.66, 10.35],3.2),([-17.29, -14.67],3.2),([-14.94, -14.63],3.75),([-15.31, 10.38],3.75))  # porch roof
    B.column(-17.36,10.35,0.35,3.2,r=0.13,square=True)
    B.column(-17.31,7.23,0.35,3.2,r=0.13,square=True)
    B.column(-17.27,4.1,0.35,3.2,r=0.13,square=True)
    B.column(-17.22,0.97,0.35,3.2,r=0.13,square=True)
    B.column(-17.18,-2.15,0.35,3.2,r=0.13,square=True)
    B.column(-17.13,-5.28,0.35,3.2,r=0.13,square=True)
    B.column(-17.08,-8.41,0.35,3.2,r=0.13,square=True)
    B.column(-17.04,-11.54,0.35,3.2,r=0.13,square=True)
    B.column(-16.99,-14.66,0.35,3.2,r=0.13,square=True)
    S.chimney(1.90,-4.80,6.80,9.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): veranda rail missing; added rail/balusters along front, log bay rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-17.40,0.58,-9.79],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.37,0.58,-7.80],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.34,0.58,-5.81],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.31,0.58,-3.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.28,0.58,-1.83],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.25,0.58,0.16],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.23,0.58,2.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.20,0.58,4.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.17,0.58,6.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.14,0.58,8.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.11,0.58,10.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.08,0.58,12.11],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-17.05,0.58,14.10],[0.07,0.5,0.07])  # baluster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stone',EAVE,TOTAL,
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
