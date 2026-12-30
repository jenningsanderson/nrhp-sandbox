#!/usr/bin/env python3
"""Hartley, Roland, House (86000958) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Neoclassical mansion: white bevelled clapboard, raised basement/full attic, hip roof with boxed cornice/modillions, gable dormers each roof plane (three front), central two-story east portico flat roof on paired Corinthian columns, one-story full-width porch/porte-cochere on Ionic columns, brick south chimney, west chamfered bay.
Photos: Photos p.1 viewed: white mansion, colossal portico, balcony porch, hip roof dormers, chimneys.
Footprint: Overture 2026-12-16.0 GERS 5e928e16-1457-4ea1-ae3b-0eb80431693b, ring in local metres about
footprint vertex-mean anchor -122.2116931,47.9864920; plan 19.3x21.1 m, fill 0.83.
Front edge is footprint edge 10; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'5e928e16-1457-4ea1-ae3b-0eb80431693b','version':2,
  'outline':[[-122.2115728,47.9865064],[-122.2115843,47.9865065],[-122.211583,47.9865858],[-122.2116452,47.9865863],[-122.2116456,47.9865572],[-122.2118142,47.9865584],[-122.211815,47.9865082],[-122.2118319,47.9865083],[-122.2118329,47.9864458],[-122.211816,47.9864457],[-122.2118168,47.9863963],[-122.2115862,47.9863946],[-122.2115854,47.986444],[-122.2115738,47.9864439],[-122.2115728,47.9865064]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='86000958'; NAME='Hartley, Roland, House'; GERS='5e928e16-1457-4ea1-ae3b-0eb80431693b'
ANCHOR=(-122.2116931,47.9864920)  # footprint vertex-mean, never NRHP locator
PTS=[[8.96, 1.6], [8.1, 1.61], [8.2, 10.37], [3.57, 10.43], [3.54, 7.21], [-9.02, 7.34], [-9.08, 1.8], [-10.34, 1.81], [-10.42, -5.1], [-9.16, -5.11], [-9.22, -10.57], [7.96, -10.76], [8.02, -5.3], [8.89, -5.31]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-10.42,8.96,-10.76,10.43  # main block in footprint frame
EAVE=8.2; TOTAL=11.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.22, 0.26, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.2,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[10],PTS[11],t,1.1,1.2,3.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[10],PTS[11],t,1.1,4.8,7.4)
    B.door(PTS[10],PTS[11],0.5,w=1.7,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.1,1.2,3.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.1,4.8,7.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 7 row 1
        B.rect(PTS[7],PTS[8],t,1.1,1.2,3.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 7 row 2
        B.rect(PTS[7],PTS[8],t,1.1,4.8,7.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,1.2,3.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,4.8,7.4)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-8.19, -10.68],0.35),([6.93, -10.85],0.35),([6.95, -8.65],0.35),([-8.17, -8.48],0.35))  # porch deck
    B.roof_quad("roof",([-8.19, -10.83],4.0),([6.93, -11.0],4.0),([6.95, -8.65],4.55),([-8.17, -8.48],4.55))  # porch roof
    B.column(-8.19,-10.53,0.35,4.0,r=0.13,square=False)
    B.column(-5.16,-10.56,0.35,4.0,r=0.13,square=False)
    B.column(-2.14,-10.6,0.35,4.0,r=0.13,square=False)
    B.column(0.88,-10.63,0.35,4.0,r=0.13,square=False)
    B.column(3.91,-10.67,0.35,4.0,r=0.13,square=False)
    B.column(6.93,-10.7,0.35,4.0,r=0.13,square=False)
    for u in [-6.16, -0.73, 4.7]:  # front dormers
        S.dormer(u,-10.06,"S",8.45,w=1.15,h=1.35)
    for u in [-0.73]:  # rear dormers
        S.dormer(u,9.73,"N",8.45,w=1.15,h=1.35)
    S.chimney(-4.61,-0.17,9.80,12.10,w=0.75,mat="accent")  # chimney 1
    S.chimney(3.15,-0.17,9.80,12.10,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[10],PTS[11],0.5,w=3.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[-7.85,EAVE-0.28,10.59],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-6.04,EAVE-0.28,10.61],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.24,EAVE-0.28,10.63],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-2.43,EAVE-0.28,10.65],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-0.63,EAVE-0.28,10.66],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[1.17,EAVE-0.28,10.68],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[2.98,EAVE-0.28,10.70],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[4.78,EAVE-0.28,10.72],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[6.59,EAVE-0.28,10.74],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): portico/porch balcony rail missing; added rail, dormer/window rhythm unchanged. ---
    B.strip(PTS[10],PTS[11],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-7.85,0.58,10.59],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.64,0.58,10.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.44,0.58,10.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.24,0.58,10.63],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.04,0.58,10.64],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.83,0.58,10.65],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.63,0.58,10.66],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.57,0.58,10.68],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.78,0.58,10.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.98,0.58,10.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.18,0.58,10.72],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.38,0.58,10.73],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.59,0.58,10.74],[0.07,0.5,0.07])  # baluster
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
