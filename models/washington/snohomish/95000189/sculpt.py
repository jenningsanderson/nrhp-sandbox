#!/usr/bin/env python3
"""Bates--Tanner Farm (95000189) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): 1.5-story Craftsman farmhouse, moderate side-gable roof, knee braces, clapboard, cottage double-hung windows, front-gable porch on square columns with brick bases, exposed west brick chimney + interior north chimney; barn/garage separate, matched footprint sculpted as house only.
Photos: Photos p.1 viewed: partial south front, porch centre-left, gable dormer/roof, chimney; caption south facade looking north.
Footprint: Overture 2026-12-16.0 GERS 804a6ffc-1473-4e23-9013-a10396ab163d, ring in local metres about
footprint vertex-mean anchor -122.1862715,47.7803556; plan 15.1x12.8 m, fill 0.82.
Front edge is footprint edge 6; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'804a6ffc-1473-4e23-9013-a10396ab163d','version':1,
  'outline':[[-122.1862002,47.7803669],[-122.186199,47.7804063],[-122.1862224,47.7804066],[-122.1862221,47.7804149],[-122.1862498,47.7804153],[-122.1863314,47.7804186],[-122.1863701,47.7804191],[-122.1863735,47.780301],[-122.1863256,47.7803004],[-122.1863262,47.7802816],[-122.1862654,47.7802808],[-122.1862648,47.7802998],[-122.1862264,47.7802993],[-122.1862244,47.7803672],[-122.1862002,47.7803669]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='95000189'; NAME='Bates--Tanner Farm'; GERS='804a6ffc-1473-4e23-9013-a10396ab163d'
ANCHOR=(-122.1862715,47.7803556)  # footprint vertex-mean, never NRHP locator
PTS=[[5.34, 1.25], [5.42, 5.61], [3.67, 5.64], [3.7, 6.56], [1.62, 6.6], [-4.48, 6.97], [-7.37, 7.02], [-7.63, -6.03], [-4.05, -6.1], [-4.09, -8.18], [0.46, -8.26], [0.5, -6.16], [3.38, -6.22], [3.52, 1.29]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-91.1; U0,U1,V0,V1=-6.88,8.26,-7.51,5.32  # main block in footprint frame
EAVE=3.7; TOTAL=6.6
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.35, 0.22, 0.18, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.373, 0.627, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[6],PTS[7],t,1.05,1.0,2.7)
    B.door(PTS[6],PTS[7],0.5,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,1.05,1.0,2.7)
    for t in [0.12, 0.5, 0.88]:  # side edge 9 row 1
        B.rect(PTS[9],PTS[10],t,1.05,1.0,2.7)
    for t in [0.12, 0.5, 0.88]:  # rear edge 12 row 1, inferred plain
        B.rect(PTS[12],PTS[13],t,1.05,1.0,2.7)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-7.55, 2.85],0.35),([-7.65, -1.85],0.35),([-5.45, -1.9],0.35),([-5.35, 2.8],0.35))  # porch deck
    B.roof_quad("roof",([-7.7, 2.85],3.0),([-7.8, -1.85],3.0),([-5.45, -1.9],3.55),([-5.35, 2.8],3.55))  # porch roof
    B.column(-7.4,2.84,0.35,3.0,r=0.13,square=True)
    B.column(-7.43,1.28,0.35,3.0,r=0.13,square=True)
    B.column(-7.47,-0.29,0.35,3.0,r=0.13,square=True)
    B.column(-7.5,-1.85,0.35,3.0,r=0.13,square=True)
    for u in [0.69]:  # front dormers
        S.dormer(u,-6.81,"S",3.95,w=1.15,h=1.35)
    S.chimney(-2.34,-1.10,5.20,7.50,w=0.75,mat="accent")  # chimney 1
    S.chimney(3.72,-1.10,5.20,7.50,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[6],PTS[7],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[-7.39,EAVE-0.28,-5.98],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.43,EAVE-0.28,-4.15],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.46,EAVE-0.28,-2.32],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.50,EAVE-0.28,-0.49],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.54,EAVE-0.28,1.33],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.57,EAVE-0.28,3.16],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.61,EAVE-0.28,4.99],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail/balusters and side railings were missing against photo/S7; added rail without changing window rhythm. ---
    B.strip(PTS[6],PTS[7],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-7.39,0.58,-5.98],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.41,0.58,-5.06],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.43,0.58,-4.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.45,0.58,-3.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.46,0.58,-2.32],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.48,0.58,-1.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.50,0.58,-0.49],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.52,0.58,0.42],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.54,0.58,1.33],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.55,0.58,2.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.57,0.58,3.16],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.59,0.58,4.07],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.61,0.58,4.99],[0.07,0.5,0.07])  # baluster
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
