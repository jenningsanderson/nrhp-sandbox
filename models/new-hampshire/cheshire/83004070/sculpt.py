#!/usr/bin/env python3
"""Richardson, Abijah, Sr., Homestead (83004070), Hancock Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Large white frame central-chimney Late Georgian house with attached sheds and large barn; small 9/6 windows, corner pilasters, wide cornice, Greek Revival updating; 5-bay 1st story with 3 bays above; small 1-story ell on north; 1-story sheds on east connect to 2-story clapboarded barn, 6/6 windows, gable end and central door facing road. Photo 1 viewed: white 2-story house left, low sheds centre, barn right with large central opening, road in front.
MATCH: Chosen 73080d98 v4 score19.4 dist20.6m area162.2m2; nearest defensible <=25m, stepped footprint fits house-sheds-barn complex. Assumptive identity_held (no road/name evidence in tranche). Anchor = footprint ring vertex-mean, never NRHP point [-72.00117915199996, 42.913070908000066].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004070"; NAME="Richardson, Abijah, Sr., Homestead"; GERS="73080d98-4c7b-4a5f-817f-185fac67fb06"
ANG=0.0; EAVE=5.6; TOTAL=8.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0015312, 42.9130068)
FOOTPRINTS=[{'gersId': '73080d98-4c7b-4a5f-817f-185fac67fb06', 'version': 4, 'outline': [[-72.0015559, 42.9130511], [-72.0015549, 42.9130275], [-72.0016085, 42.9130263], [-72.0016046, 42.9129388], [-72.0014292, 42.912943], [-72.0014341, 42.913054], [-72.0015559, 42.9130511]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006ae7ea7d190052c0d509c3dbde7445408229b979190052c0a06cca15de74454052b9895a1a0052c0a671b90bde7445407b212e4a1a0052c0ef9fb82ddb7445409bd07f6a170052c05a0ef450db74454059260d7f170052c0b2bd16f4de7445406ae7ea7d190052c0d509c3dbde744540",-72.0015312,42.9130068)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # rebalanced proportions: wide 5-bay house, plausible shed link,
    # subordinate barn, plus documented north ell
    s.walls(-6.2,2.2,-7.0,1.2,0,EAVE)  # main house west, 8.4m 5-bay front
    s.roof_gable(-6.2,2.2,-7.0,1.2,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(-5.2,-1.2,1.2,4.4,0,2.7)  # small 1-story north ell
    s.roof_gable(-5.2,-1.2,1.2,4.4,2.7,4.3,axis='v',over=0.25)
    s.win(((-5.2,4.4),(-1.2,4.4)),0.5,0.8,0.9,2.35)
    s.walls(2.2,4.6,-5.2,0.8,0,2.7)  # connecting sheds, 2.4m wide
    s.roof_shed_u(2.2,4.6,-5.2,0.8,3.15,2.75,over=0.2)
    s.win(((2.2,-5.2),(4.6,-5.2)),0.5,0.8,0.9,2.35)
    s.walls(4.6,8.2,-6.5,3.6,0,3.9)  # 2-story barn east, gable to road (south)
    s.roof_gable(4.6,8.2,-6.5,3.6,3.9,6.4,axis='v',over=0.35)
    F=((-6.2,-7.0),(2.2,-7.0))  # 5-bay first story, 3 above, regular rhythm
    for u in (-5.3,-3.6,0.0,1.5): s.win(F,(u+6.2)/8.4,0.85,0.95,2.75)
    s.win(F,(-2.0+6.2)/8.4,1.15,0.15,2.85,'door')
    for u in (-4.6,-2.0,0.8): s.win(F,(u+6.2)/8.4,0.85,3.7,5.3)
    W=((-6.2,1.2),(-6.2,-7.0))
    for t in (0.3,0.7): s.win(W,t,0.85,1.0,2.7); s.win(W,t,0.85,3.7,5.3)
    Bk=((2.2,1.2),(-6.2,1.2))
    for u in (1.2,-2.0,-5.4): s.win(Bk,(2.2-u)/8.4,0.85,3.7,5.3)
    BF=((4.6,-6.5),(8.2,-6.5))
    s.win(BF,0.5,2.2,0.1,3.2,'door')  # barn central door
    s.win(BF,0.5,0.85,4.4,5.7)
    BE=((8.2,-6.5),(8.2,3.6))
    for t in (0.25,0.55,0.85): s.win(BE,t,0.8,1.0,2.4); s.win(BE,t,0.8,2.8,3.7)
    s.chimney(-2.0,-2.9,7.4,8.9,w=0.9,mat='accent')  # central brick chimney
    s.band(-6.2,2.2,-7.0,1.2,5.3,5.6,mat='trim',off=0.09)  # wide cornice
    for u in (-6.15,2.15): s.box(u-0.14,u+0.14,-7.16,-7.0,0.2,5.3,mat='trim')  # corner pilasters
    s.steps(F,(-2.0+6.2)/8.4,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.2m house (barn 4.2/7.0m, sheds 2.7-3.1m) from 2-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
