#!/usr/bin/env python3
"""Midland Terminal Railroad Depot (84000899), 230 N. 4th St., Victor.
Evidence (text+photos): 1895 one-story north-facing red brick depot 28x64ft stone foundation, short tower conical roof finial center north projecting bay three arched windows, arched freight door east of bay identical south, west two arched windows+rectangular door blond brick lintels, rock stone sills rusticated stone foundation band corbelled belt sill pilasters blond brick, east one south three arched windows, hipped roof two brick chimneys corbelled caps wooden brackets wide eaves. Photo 1 viewed conical tower bay, wide hip roof, arched windows/door.
MATCH: score23.9 dist16.1m nearest margin7.0, footprint 24.5x12m vs text 19.5x8.5m oversize; assumptive nearest<=25m flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=24.5m at 170deg, v=12.0m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000899"; NAME='Midland Terminal Railroad Depot'; GERS="8ce365a1-1f11-4768-9d9e-2922e975276e"
ANG=170; EAVE=4.2; TOTAL=6.8; W=24.5; D=12.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.78, 0.66, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-105.14053515,38.71262205)
FOOTPRINTS=[
 {'gersId': '8ce365a1-1f11-4768-9d9e-2922e975276e', 'version': 2, 'outline': [[-105.1406616, 38.7126946], [-105.1406859, 38.712588], [-105.1404087, 38.7125495], [-105.1403844, 38.7126561], [-105.1406616, 38.7126946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000065f3829900495ac095849f93395b434088e06eff00495ac0d2c26515365b4340baa4c574fc485ac0fda36fd2345b434097b7d90efc485ac0bf65a950385b434065f3829900495ac095849f93395b4340",-105.14053515,38.71262205)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2,W2-2,-D2+1.6,D2-1.6,0,EAVE)
    s.roof_hip(-W2+2,W2-2,-D2+1.6,D2-1.6,EAVE,TOTAL,4.2,over=0.85)
    #STAGE2
    s.win(((W2-2,-D2+1.6),(-W2+2,-D2+1.6)),0.28,1.7,0.2,3.2,'door')
    s.win(((W2-2,-D2+1.6),(-W2+2,-D2+1.6)),0.68,0.95,1.2,3.1,'arch'); s.win(((W2-2,-D2+1.6),(-W2+2,-D2+1.6)),0.84,0.95,1.2,3.1,'arch')
    s.win(((W2-2,-D2+1.6),(-W2+2,-D2+1.6)),0.76,1.05,0.2,2.9,'door')
    for t in (0.25,0.5,0.75): s.win(((-W2+2,D2-1.6),(W2-2,D2-1.6)),t,0.95,1.2,3.1,'arch')
    s.win(Lf,0.5,0.95,1.2,3.1,'arch'); s.win(Rt,0.5,0.95,1.2,3.1,'arch')
    #STAGE3
    s.cyl(0,-D2+1.2,1.65,0,5.6,mat='wall',seg=10)
    for t in (0.35,0.5,0.65): s.win(((-1.65,-D2-0.35),(1.65,-D2-0.35)),t,0.8,1.2,3.4,'arch')
    s.cone(0,-D2+1.2,2.25,5.6,8.3,mat='roof',seg=10); s.cyl(0,-D2+1.2,0.06,8.3,9.0,mat='trim',seg=6)
    s.band(-W2+2,W2-2,-D2+1.6,D2-1.6,0.95,1.25,mat='accent',off=0.1)
    s.brackets(((W2-2,-D2+1.6),(-W2+2,-D2+1.6)),4.2,n=16)
    s.chimney(-6,0,5.8,7.6,0.8,mat='wall'); s.chimney(6,0,5.8,7.6,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/total 6.8m hip, tower cone 8.3m photo; Overture 3.73m eave-ish.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
