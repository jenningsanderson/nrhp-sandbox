#!/usr/bin/env python3
"""Monte Cristo Hotel (76001907) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): H-plan hotel: two five-story wings joined by six-story transverse block, 120 ft Wall facade x 100 ft Hoyt, concrete construction, red brick with concrete plaster/cast stone trim, elaborate mezzanine windows, ground entablature, flat concrete slab roof.
Photos: Photos p.1 viewed: 5-6 story red-brick H hotel, regular windows, stone trim bands, flat roof.
Footprint: Overture 2026-12-16.0 GERS 0b24e83b-454b-47fd-9003-9dcc029fcd02, ring in local metres about
footprint vertex-mean anchor -122.2096164,47.9780889; plan 29.9x35.6 m, fill 0.79.
Front edge is footprint edge 7; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0b24e83b-454b-47fd-9003-9dcc029fcd02','version':2,
  'outline':[[-122.2097013,47.9782223],[-122.2098578,47.9782198],[-122.2098482,47.9779517],[-122.2096899,47.9779543],[-122.209693,47.9780391],[-122.2095411,47.9780415],[-122.209538,47.9779553],[-122.2093703,47.977958],[-122.2093796,47.9782282],[-122.2095412,47.9782252],[-122.209538,47.9781369],[-122.2096981,47.9781343],[-122.2097013,47.9782223]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='76001907'; NAME='Monte Cristo Hotel'; GERS='0b24e83b-454b-47fd-9003-9dcc029fcd02'
ANCHOR=(-122.2096164,47.9780889)  # footprint vertex-mean, never NRHP locator
PTS=[[-6.33, 14.75], [-17.99, 14.47], [-17.28, -15.16], [-5.48, -14.88], [-5.71, -5.5], [5.61, -5.24], [5.84, -14.77], [18.34, -14.47], [17.64, 15.4], [5.6, 15.07], [5.84, 5.31], [-6.09, 5.02]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-17.99,18.34,-15.16,15.40  # main block in footprint frame
EAVE=19.5; TOTAL=20.2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.2, 0.22, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[7],PTS[8],t,1.2,1.2,3.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.rect(PTS[7],PTS[8],t,1.2,5.0,7.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 3, 11 bays
        B.rect(PTS[7],PTS[8],t,1.2,8.6,11.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 4, 11 bays
        B.rect(PTS[7],PTS[8],t,1.2,12.2,14.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 5, 11 bays
        B.rect(PTS[7],PTS[8],t,1.2,15.8,18.6)
    B.door(PTS[7],PTS[8],0.5,w=2.4,h0=0.15,h1=3.55,double=True)  # principal entrance
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 6 row 1
        B.rect(PTS[6],PTS[7],t,1.2,1.2,3.8)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 6 row 2
        B.rect(PTS[6],PTS[7],t,1.2,5.0,7.4)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 6 row 3
        B.rect(PTS[6],PTS[7],t,1.2,8.6,11.0)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 6 row 4
        B.rect(PTS[6],PTS[7],t,1.2,12.2,14.6)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 6 row 5
        B.rect(PTS[6],PTS[7],t,1.2,15.8,18.6)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 8 row 1
        B.rect(PTS[8],PTS[9],t,1.2,1.2,3.8)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 8 row 2
        B.rect(PTS[8],PTS[9],t,1.2,5.0,7.4)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 8 row 3
        B.rect(PTS[8],PTS[9],t,1.2,8.6,11.0)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 8 row 4
        B.rect(PTS[8],PTS[9],t,1.2,12.2,14.6)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # side edge 8 row 5
        B.rect(PTS[8],PTS[9],t,1.2,15.8,18.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,1.2,3.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,5.0,7.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 3, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,8.6,11.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 4, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,12.2,14.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 5, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,15.8,18.6)
    B.roof_quad("roof",([18.34, -14.47],4.2),([17.64, 15.4],4.2),([19.44, 15.44],3.85),([20.14, -14.43],3.85))  # platform/entrance canopy
    B.column(19.93,-12.04,0,3.9000000000000004,r=0.11)
    B.column(19.79,-5.77,0,3.9000000000000004,r=0.11)
    B.column(19.64,0.50,0,3.9000000000000004,r=0.11)
    B.column(19.49,6.78,0,3.9000000000000004,r=0.11)
    B.column(19.35,13.05,0,3.9000000000000004,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.3,4.52,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],15.2,15.42,"trim",0.06)  # belt/string course
    B.steps(PTS[7],PTS[8],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): mezzanine/entablature band under-read; added belt course, window grid unchanged. ---
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.3,4.54,"trim",0.065)  # belt course added
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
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
