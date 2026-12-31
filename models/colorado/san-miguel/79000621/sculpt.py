#!/usr/bin/env python3
"""Smuggler-Union Hydroelectric Power Plant (79000621), SE of Telluride at Bridal Veil Falls, Telluride.
Evidence: Tripartite: 2.5-story generator/transformer plant, one-story cookhouse, 1.5-story residence; irregular, main facade ten bays, concrete and wood; generator side two bays + gable single window, brick chimney through roof apex, semi-polygonal projection main facade semi-conical roof; residence rectangular hipped roof two dormers chimney; small rectangular cookhouse between; concrete foundation five tall semicircular fan windows generating room; pitched roof/conical spire tar shingles, tower projection imitated residence.
MATCH: score28.2 dist11.8m area276m2 named Bridal Veil Falls Power Station (common name in nomination) 27.6x12.1m; assumptive <=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.0m at 26deg, v depth 11.5m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000621"; NAME="Smuggler-Union Hydroelectric Power Plant"; GERS="47a16e0e-45b8-410c-a5dd-1e99862aaf75"
ANG=26; EAVE=8.2; TOTAL=11.0; W=26.0; D=11.5; CX=0; CY=0
WALL=[0.72, 0.68, 0.62, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="concrete"
ANCHOR=(-107.769478375,37.9192907)
FOOTPRINTS=[
 {'gersId': '47a16e0e-45b8-410c-a5dd-1e99862aaf75', 'version': 1, 'outline': [[-107.7693194, 37.9192998], [-107.7693579, 37.919371], [-107.7696375, 37.9192993], [-107.7695987, 37.9191927], [-107.7693194, 37.9192998]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006acb6f873cf15ac0131ca89dabf54240d5daea283df15ac006f2ecf2adf542409d11a5bd41f15ac02b5e7699abf54240d3e2e71a41f15ac0699c3c1ba8f542406acb6f873cf15ac0131ca89dabf54240",-107.769478375,37.9192907)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X0+15,Y0,Y1,0,8.2); s.roof_gable(X0,X0+15,Y0,Y1,8.2,11.0,axis='u',over=0.35)
    s.walls(X0+15,X0+18.5,Y0+1.5,Y1-1.5,0,3.6); s.roof_gable(X0+15,X0+18.5,Y0+1.5,Y1-1.5,3.6,5.0,axis='u',over=0.25)
    s.walls(X0+18.5,X1,Y0,Y1,0,5.2); s.roof_hip(X0+18.5,X1,Y0,Y1,5.2,7.6,2.4,over=0.3)
    # Stage 2: openings/features
    for i in range(5): s.win(((X0,Y1),(X0+15,Y1)),(i+0.5)/5,1.5,1.2,5.2,'arch')
    for i in range(5): s.win(((X0,Y1),(X0+15,Y1)),(i+0.5)/5,1.1,6.0,7.8)
    for t in (0.3,0.7): s.win(((X0+18.5,Y1),(X1,Y1)),t,1.05,1.2,3.4); s.win(((X0+18.5,Y0),(X1,Y0)),t,1.05,1.2,3.4)
    s.win(((X0+18.5,Y1),(X1,Y1)),0.5,1.3,0.2,3.0,'door')
    s.win(Lf,0.35,1.2,1.5,4.5,'arch'); s.win(Lf,0.7,1.2,1.5,4.5,'arch'); s.win(Lf,0.5,1.0,8.6,10.2)
    # Stage 3: materials/refinement
    s.cyl(X0+7.5,Y1+0.4,2.0,0,8.6,mat='wall',seg=10); s.cone(X0+7.5,Y1+0.4,2.35,8.6,11.4,mat='roof',seg=10)
    s.chimney(X0+7.5,CY,10.2,12.6,0.8); s.chimney(X1-2,CY,6.8,8.6,0.65)
    s.dormer(X0+20.5,Y1-0.4,'N',5.5,w=1.1,h=1.4,depth=1.2); s.dormer(X0+23.5,Y1-0.4,'N',5.5,w=1.1,h=1.4,depth=1.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
