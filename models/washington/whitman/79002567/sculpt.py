#!/usr/bin/env python3
"""Stevens Hall (79002567) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Shingle Style hall multiple gabled/gambrel roofs, expansive verandah, partial shingle siding, cedar shingles third/fourth gable/roof, segmental arch windows, cornice returns/dentils, lunette gable windows; photo north main facade steep gables, brick/shingle walls, verandah.
Photos: Photos p.1 viewed: north main facade, multiple gables, verandah.
Footprint: Overture 2026-12-16.0 GERS 57faedff-46f5-483e-8d57-c8f67cb28e89, ring in local metres about
footprint vertex-mean anchor -117.1660931,46.7317098; plan 36.2x27.2 m, fill 0.61.
Front edge is footprint edge 5; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'57faedff-46f5-483e-8d57-c8f67cb28e89','version':2,
  'outline':[[-117.1661454,46.7316552],[-117.1661764,46.7316565],[-117.1661848,46.7315613],[-117.1659197,46.7315503],[-117.1659113,46.7316451],[-117.1659903,46.7316484],[-117.1659698,46.7318804],[-117.1662467,46.7318919],[-117.1662542,46.7318071],[-117.1661323,46.7318021],[-117.1661454,46.7316552]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='79002567'; NAME='Stevens Hall'; GERS='57faedff-46f5-483e-8d57-c8f67cb28e89'
ANCHOR=(-117.1660931,46.7317098)  # footprint vertex-mean, never NRHP locator
PTS=[[-3.99, -6.04], [-6.36, -5.9], [-7.0, -16.42], [13.23, -17.63], [13.87, -7.16], [7.84, -6.79], [9.41, 18.85], [-11.72, 20.13], [-12.29, 10.75], [-2.99, 10.2]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=86.5; U0,U1,V0,V1=-16.80,19.40,-14.30,12.90  # main block in footprint frame
EAVE=11.5; TOTAL=15.5
WALL=[0.62, 0.48, 0.38, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    S.roof_gable(U0,U1,V0,V1,EAVE,13.7,axis="u",over=0.35)  # gambrel lower pitch
    S.roof_gable(U0,U1,V0+5.98,V1-5.98,13.7-0.05,TOTAL,axis="u",over=0.1)  # gambrel upper pitch
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[5],PTS[6],t,1.1,1.4,4.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[5],PTS[6],t,1.1,5.4,8.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 3, 11 bays
        B.arch(PTS[5],PTS[6],t,1.1,9.2,11.0)
    B.door(PTS[5],PTS[6],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 1
        B.arch(PTS[6],PTS[7],t,1.1,1.4,4.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 2
        B.arch(PTS[6],PTS[7],t,1.1,5.4,8.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 3
        B.arch(PTS[6],PTS[7],t,1.1,9.2,11.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.1,1.4,4.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.1,5.4,8.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 3
        B.arch(PTS[2],PTS[3],t,1.1,9.2,11.0)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # rear edge 9 row 1, inferred plain
        B.rect(PTS[9],PTS[0],t,1.1,1.4,4.0)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # rear edge 9 row 2, inferred plain
        B.rect(PTS[9],PTS[0],t,1.1,5.4,8.0)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # rear edge 9 row 3, inferred plain
        B.rect(PTS[9],PTS[0],t,1.1,9.2,11.0)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([8.03, -5.26],0.35),([9.42, 17.31],0.35),([7.22, 17.44],0.35),([5.84, -5.12],0.35))  # porch deck
    B.roof_quad("roof",([8.18, -5.27],4.2),([9.57, 17.3],4.2),([7.22, 17.44],4.75),([5.84, -5.12],4.75))  # porch roof
    B.column(7.88,-5.25,0.35,4.2,r=0.13,square=False)
    B.column(8.06,-2.43,0.35,4.2,r=0.13,square=False)
    B.column(8.23,0.39,0.35,4.2,r=0.13,square=False)
    B.column(8.4,3.21,0.35,4.2,r=0.13,square=False)
    B.column(8.58,6.03,0.35,4.2,r=0.13,square=False)
    B.column(8.75,8.85,0.35,4.2,r=0.13,square=False)
    B.column(8.92,11.67,0.35,4.2,r=0.13,square=False)
    B.column(9.09,14.49,0.35,4.2,r=0.13,square=False)
    B.column(9.27,17.31,0.35,4.2,r=0.13,square=False)
    for u in [-8.84, 1.3, 11.44]:  # front dormers
        S.dormer(u,-13.60,"S",11.75,w=1.15,h=1.35)
    S.chimney(-5.94,-0.70,14.10,16.40,w=0.75,mat="accent")  # chimney 1
    S.chimney(8.54,-0.70,14.10,16.40,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[5],PTS[6],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): verandah rail missing; added rail, gable/window rhythm unchanged. ---
    B.strip(PTS[5],PTS[6],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[7.97,0.58,4.74],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.08,0.58,2.94],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.19,0.58,1.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.30,0.58,-0.65],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.41,0.58,-2.44],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.52,0.58,-4.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.62,0.58,-6.03],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.73,0.58,-7.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.84,0.58,-9.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.95,0.58,-11.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.06,0.58,-13.21],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.17,0.58,-15.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.28,0.58,-16.80],[0.07,0.5,0.07])  # baluster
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
