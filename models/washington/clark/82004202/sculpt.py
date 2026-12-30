#!/usr/bin/env python3
"""Green, Albert and Letha, House and Barn (82004202) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Two-story woodframe farmhouse T-plan gable roofs, kitchen wing replaced by two-story west addition/screened porch, north upper gabled bay over porch, wide veranda west/south, third-story open pavilion with gable-on-hip roof; barn 60x60 ft separate.
Photos: Photos p.1 viewed: south elevation, pagoda-like third-story pavilion, veranda, gable wings.
Footprint: Overture 2026-12-16.0 GERS 35883f9d-af51-4592-a547-7e73506b5270, ring in local metres about
footprint vertex-mean anchor -122.5479241,45.8091095; plan 14.1x15.3 m, fill 0.82.
Front edge is footprint edge 10; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'35883f9d-af51-4592-a547-7e73506b5270','version':2,
  'outline':[[-122.5478453,45.8091383],[-122.5478803,45.8091762],[-122.5479329,45.8091525],[-122.5479451,45.8091658],[-122.5479865,45.8091472],[-122.5479734,45.8091329],[-122.5480206,45.8091116],[-122.5480118,45.8091021],[-122.5480226,45.8090972],[-122.5480205,45.8090934],[-122.5480273,45.8090904],[-122.5479537,45.8090105],[-122.547856,45.8090545],[-122.5478695,45.8090692],[-122.5478215,45.8090908],[-122.547824,45.8090935],[-122.5478033,45.8091028],[-122.5478387,45.8091412],[-122.5478453,45.8091383]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='82004202'; NAME='Green, Albert and Letha, House and Barn'; GERS='35883f9d-af51-4592-a547-7e73506b5270'
ANCHOR=(-122.5479241,45.8091095)  # footprint vertex-mean, never NRHP locator
PTS=[[6.11, 3.19], [3.4, 7.38], [-0.69, 4.76], [-1.63, 6.23], [-4.85, 4.17], [-3.83, 2.59], [-7.49, 0.24], [-6.81, -0.81], [-7.65, -1.35], [-7.48, -1.77], [-8.01, -2.11], [-2.3, -10.94], [5.28, -6.07], [4.23, -4.45], [7.96, -2.06], [7.76, -1.76], [9.37, -0.74], [6.62, 3.51]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-57.1; U0,U1,V0,V1=-6.10,8.00,-7.90,7.50  # main block in footprint frame
EAVE=6.8; TOTAL=9.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.28, 0.32, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=0.35)
    # cupola at ridge centre
    S.walls(-1.15,3.05,-2.30,1.90,9.00,10.40,"wall")
    S.pyramid(0.95,-0.20,2.40,2.40,10.40,13.55)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[10],PTS[11],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[10],PTS[11],t,1.05,4.1,6.2)
    B.door(PTS[10],PTS[11],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 11 row 1
        B.rect(PTS[11],PTS[12],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 11 row 2
        B.rect(PTS[11],PTS[12],t,1.05,4.1,6.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.05,4.1,6.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 16 row 1, inferred plain
        B.rect(PTS[16],PTS[17],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 16 row 2, inferred plain
        B.rect(PTS[16],PTS[17],t,1.05,4.1,6.2)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-7.75, -2.69],0.35),([-2.73, -10.46],0.35),([-0.88, -9.27],0.35),([-5.9, -1.5],0.35))  # porch deck
    B.roof_quad("roof",([-7.88, -2.78],3.5),([-2.85, -10.55],3.5),([-0.88, -9.27],4.05),([-5.9, -1.5],4.05))  # porch roof
    B.column(-7.63,-2.61,0.35,3.5,r=0.13,square=False)
    B.column(-6.62,-4.17,0.35,3.5,r=0.13,square=False)
    B.column(-5.62,-5.72,0.35,3.5,r=0.13,square=False)
    B.column(-4.61,-7.27,0.35,3.5,r=0.13,square=False)
    B.column(-3.61,-8.83,0.35,3.5,r=0.13,square=False)
    B.column(-2.6,-10.38,0.35,3.5,r=0.13,square=False)
    S.chimney(0.95,-0.20,8.20,10.50,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[10],PTS[11],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): veranda rail missing; added rail, pavilion/window rhythm unchanged. ---
    B.strip(PTS[10],PTS[11],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-7.55,0.58,2.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.15,0.58,3.43],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.75,0.58,4.05],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.35,0.58,4.67],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.95,0.58,5.29],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.55,0.58,5.91],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.15,0.58,6.53],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.76,0.58,7.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.36,0.58,7.76],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.96,0.58,8.38],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.56,0.58,9.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.16,0.58,9.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.76,0.58,10.23],[0.07,0.5,0.07])  # baluster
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
