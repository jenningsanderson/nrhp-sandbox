#!/usr/bin/env python3
"""Patterson Hotel (76001352), 422 E. Main Ave., Bismarck.
Evidence read/viewed 2026-12-30: Patterson Hotel: originally 7 stories, 75ft Main (south) x 150ft Fifth (east), steel-reinforced concrete, custom brick upper, cream Bedford stone ground, curved SE corner diagonal entrance with granite Doric columns/entablature, stone name panels between 5th/6th, massive modillion cornice, 8th/9th/partial 10th floors + elevator towers added. Photo viewed (Main+Fifth as built). Shared merged block footprint with E.G. Patterson + Soo; SE portion modelled.
Match: shared merged GERS block; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='76001352'; NAME='Patterson Hotel'; GERS='46cac45a-e736-4cbc-a878-9001ce22527d'
ANG=0; EAVE=24.0; TOTAL=34.0
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-100.7852729, 46.8058935)
FOOTPRINTS=[
 {"gersId": '46cac45a-e736-4cbc-a878-9001ce22527d', "version": 3, "outline": [[-100.7848279, 46.805532], [-100.7847991, 46.8063589], [-100.7853608, 46.8063681], [-100.7853752, 46.8059547], [-100.7850451, 46.8059493], [-100.7850479, 46.805869], [-100.7851072, 46.80587], [-100.7851058, 46.8059111], [-100.7852171, 46.8059129], [-100.7852179, 46.805892], [-100.7860179, 46.805905], [-100.7860301, 46.8055515], [-100.785396, 46.8055412], [-100.7848279, 46.805532]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000e00000041dfcc9e3a3259c0d4f02dac1b674740891b01263a3259c0552bb8c436674740dee3f159433259c0d204e51137674740bac55796433259c05c470b8629674740a598cd2d3e3259c0f7ddbe5829674740c8128c393e3259c01cee23b726674740aaf644323f3259c0ec6987bf2667474098b9652c3f3259c0e0fd4c1828674740a33039ff403259c05776662728674740f72e9402413259c0d40d14782767474085a4051e4e3259c0695721e527674740fc4a31514e3259c033dfc14f1c674740319a95ed433259c051ca5af91b67474041dfcc9e3a3259c0d4f02dac1b674740',-100.7852729,46.8058935)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.56),X(0.98),Y(0.02),Y(0.54),0,24.0)
    s.box(X(0.56),X(0.98),Y(0.02),Y(0.54),24.0,25.0,mat='roof')
    s.walls(X(0.62),X(0.94),Y(0.08),Y(0.48),0,30.0)
    s.box(X(0.62),X(0.94),Y(0.08),Y(0.48),30.0,30.8,mat='roof')
    s.walls(X(0.68),X(0.90),Y(0.14),Y(0.42),0,33.2)
    s.box(X(0.68),X(0.90),Y(0.14),Y(0.42),33.2,34.0,mat='roof')
    s.cyl(X(0.97),Y(0.04),2.6,0,24.6,mat='wall',seg=10)
    s.box(X(0.70),X(0.80),Y(0.36),Y(0.46),30.8,35.6,mat='wall')

def identity(s):
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,0.6,4.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,0.6,4.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,0.6,4.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,0.6,4.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,0.6,4.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.920,1.4,0.15,3.10,"door")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.917,1.4,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.917,1.4,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.917,1.4,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.917,1.4,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.083,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.250,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.417,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.583,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.750,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.56),Y(0.02))),0.917,1.4,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.062,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.188,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.312,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.438,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.562,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.688,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.812,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.938,1.3,5.4,8.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.062,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.188,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.312,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.438,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.562,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.688,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.812,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.938,1.3,9.4,12.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.062,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.188,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.312,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.438,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.562,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.688,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.812,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.938,1.3,13.4,16.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.062,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.188,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.312,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.438,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.562,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.688,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.812,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.938,1.3,17.4,20.2,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.062,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.188,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.312,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.438,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.562,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.688,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.812,1.3,21.0,23.6,"rect")
    s.win(((X(0.98),Y(0.02)),(X(0.98),Y(0.54))),0.938,1.3,21.0,23.6,"rect")
    s.column(X(0.99),Y(0.02),0.4,4.6,r=0.30)
    s.column(X(0.94),Y(0.01),0.4,4.6,r=0.30)

def finish(s):
    s.band(X(0.56),X(0.98),Y(0.02),Y(0.54),0,4.8,mat='accent',off=0.06)
    s.band(X(0.56),X(0.98),Y(0.02),Y(0.54),23.2,24.4,mat='trim',off=0.16)
    s.band(X(0.56),X(0.98),Y(0.02),Y(0.54),16.6,17.3,mat='accent',off=0.08)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.60,0.68,0.76,0.84,0.92): s.box(X(f)-0.35,X(f)+0.35,Y(0.013),Y(0.025),4.8,23.2,mat='accent')  # south bay pilasters
    for f in (0.10,0.20,0.30,0.40,0.50): s.box(X(0.970),X(0.983),Y(f)-0.35,Y(f)+0.35,4.8,23.2,mat='accent')  # east bay pilasters
    s.band(X(0.56),X(0.98),Y(0.02),Y(0.54),23.2,24.9,mat='trim',off=0.28)  # massive modillion cornice, silhouette
    s.brackets(((X(0.56),Y(0.0)),(X(0.98),Y(0.0))),23.3,n=22)
    for f in (0.64,0.76,0.88): s.box(X(f)-1.7,X(f)+1.7,Y(0.012),Y(0.026),16.7,17.6,mat='trim')  # stone name panels 5th/6th
    s.box(X(0.90),X(0.995),Y(0.005),Y(0.09),4.6,5.4,mat='accent')  # curved-corner entrance entablature
    s.cyl(X(0.985),Y(0.03),2.2,0,5.2,mat='accent',seg=12)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 24.0m, total 34.0m from Section 7/photo proportions; Overture height 10.572680473327637.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
