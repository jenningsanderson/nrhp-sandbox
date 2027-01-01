#!/usr/bin/env python3
"""Lewis Mill (09000267), 3.5 mi. SE of Telluride at the head of Bridal Veil Basin, Telluride.
Evidence: Five-story timber-frame mill on slope, central front-gabled section intersected by two stepped shed-roof portions; wood sheathing corrugated galvanized iron siding/roof, exposed rafter tails, metal flue east shed, timber crib walls/sills stone leveling, braced floor beam tails; west facade central gable two stories, door missing, window + double gable window, upper shed three stories paired windows each story, lower shed 3.5 stories; originally white 6/6 double-hung, much siding/glazing lost (modelled intact form).
MATCH: score59 dist6.0m area407m2 name-sim1.00 Lewis Mill only candidate, irregular 21.6x27.5m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.0m at 119deg, v depth 16.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000267"; NAME="Lewis Mill"; GERS="5dcb4679-8126-4cb9-936e-b733bbeea306"
ANG=119; EAVE=11.0; TOTAL=15.5; W=24.0; D=16.0; CX=0; CY=0
WALL=[0.52, 0.48, 0.44, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="metal"
ANCHOR=(-107.77511529166667,37.87896405833333)
FOOTPRINTS=[
 {'gersId': '5dcb4679-8126-4cb9-936e-b733bbeea306', 'version': 1, 'outline': [[-107.7751398, 37.8790259], [-107.7751891, 37.8790084], [-107.7751706, 37.8789665], [-107.7752441, 37.8789402], [-107.7752231, 37.8789007], [-107.7751132, 37.8789348], [-107.7750941, 37.8789056], [-107.7750799, 37.8789032], [-107.7750663, 37.8788769], [-107.7748979, 37.8789475], [-107.7750059, 37.8791029], [-107.7751595, 37.8790561], [-107.7751398, 37.8790259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000feb4f6e39bf15ac0226bb2eb83f04240ce2dbeb29cf15ac06374e55883f0424086f425659cf15ac0c9e369f981f04240affa6d999df15ac0e211cb1c81f04240a46659419df15ac03c7771d17ff04240ab2c65749bf15ac07da87eef80f04240a5b448249bf15ac0b9228cfa7ff042405d92b9e89af15ac0c52c6ae67ff04240d5aeaeaf9af15ac0dd5acb097ff042404d8f5ced97f15ac053b3075a81f0424040ad58b299f15ac0cda89e7186f04240c26b97369cf15ac0b66c08e984f04240feb4f6e39bf15ac0226bb2eb83f04240",-107.77511529166667,37.87896405833333)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CX-4,CX+4,Y0,Y1,0,11.0); s.roof_gable(CX-4,CX+4,Y0,Y1,11.0,15.5,axis='v',over=0.35)
    s.walls(X0,CX-3.5,Y0+1,Y1-1,0,13.5); s.roof_shed_u(X0,CX-3.5,Y0+1,Y1-1,15.0,12.8,over=0.3)
    s.walls(CX+3.5,X1,Y0+1,Y1-1,0,8.0); s.roof_shed_u(CX+3.5,X1,Y0+1,Y1-1,8.8,10.6,over=0.3)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.15,0.3,0.5,0.7,0.85):
            s.win(seg,t,1.25,2.0,4.4); s.win(seg,t,1.25,5.6,8.0); s.win(seg,t,1.25,9.0,11.2)
    s.win(F,0.5,1.4,0.3,3.0,'door'); s.win(F,0.5,1.5,12.0,14.2)
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.25,2.0,4.4); s.win(seg,t,1.25,5.6,8.0)
    # Stage 3: materials/refinement
    s.cyl(X1-2,CY,0.32,9.5,13.5,mat='trim',seg=10)
    s.box(CX-0.7,CX+0.7,Y1,Y1+4.5,0.25,0.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 15.5m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
