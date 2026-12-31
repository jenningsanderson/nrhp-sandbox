#!/usr/bin/env python3
"""KCS Railway Depot (15000577), 1 S. US 59, Stilwell.
Evidence: Section 7 read; Photos PDF not digitized, nomination Text PDF photo viewed (west elevation): 1915 Mission combination depot 129x26ft one-story reddish-brown brick, full hipped roof (orig red tile, now composition shingles) 6ft overhang unboxed eaves wood brackets, pent/visor at gable ends with semicircular louvered vent + shaped parapet, east wall 6ft projecting bay (13ft wide) viewing tracks, passenger north / freight south, multi-light double-hung windows pairs/groups, panel doors with 3x3 transoms, wood-plank sliding freight doors, two brick chimneys, brick + wood platforms. Frame u north, +v west/street front.
MATCH: score 90 point-in-footprint; 41.8x11.8m vs nomination 39.3x7.9m (width incl overhang/platform in ML footprint). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 80.7deg, u -26.1..15.7m, v -5.0..6.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000577"; NAME='KCS Railway Depot'; GERS="9365eae6-8cc7-4a34-8289-4a236cac58fa"
ANG=80.7; EAVE=4.0; TOTAL=6.6
U0=-26.15; U1=15.66; V0=-5.00; V1=6.76
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.45, 0.32, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-94.62582932,35.81391341)
FOOTPRINTS=[{'gersId': '9365eae6-8cc7-4a34-8289-4a236cac58fa', 'version': 2, 'outline': [[-94.625868, 35.814062], [-94.6259498, 35.8136912], [-94.625852, 35.813677], [-94.6258261, 35.8136733], [-94.6257466, 35.8140459], [-94.6257491, 35.8140462], [-94.625775, 35.8140497], [-94.625868, 35.814062]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000003ae7a7380ea857c04b75012f33e8414004fcbf8f0fa857c08185820827e84140b7088cf50da857c0f240649126e84140ed1eea880da857c06f905a7226e8414053a5773b0ca857c0b1f8f2a732e841401700f4450ca857c06f3777aa32e84140e2e995b20ca857c0c868d3c732e841403ae7a7380ea857c04b75012f33e84140",-94.62582932,35.81391341)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=5.5,over=1.6)
    for t in (0.78,0.86,0.94): s.win(F,t,1.9,1.2,3.2)
    s.win(F,0.7,1.3,0.3,3.2,'door')
    for t in (0.18,0.34): s.win(F,t,2.3,0.5,3.3,'door')  # sliding freight doors west
    s.win(F,0.52,1.2,1.6,3.0)
    for t in (0.2,0.38,0.62,0.8,0.93): s.win(Bk,t,1.6,1.2,3.2)
    s.win(Bk,0.5,2.3,0.5,3.3,'door')
    for seg in (Lf,Rt):
        for t in (0.35,0.65): s.win(seg,t,1.5,1.2,3.1)
        s.win(seg,0.5,0.9,4.6,5.5,'disc')  # semicircular gable vent (disc approx)
    s.box(-2.0,2.0,V0-1.8,V0+0.1,0,3.7,mat='wall')  # projecting trackside bay, east
    s.roof_hip(-2.0,2.0,V0-1.8,V0+0.1,3.7,5.2,inset=1.2,over=0.7)
    s.chimney(-10,0,5.0,6.9,0.8); s.chimney(10,0,5.0,6.9,0.8)
    s.brackets(F,EAVE-0.1,n=15); s.brackets(Bk,EAVE-0.1,n=15)
    s.box(U0,U1,V1,V1+1.8,0,0.55,mat='trim'); s.box(U0,-2,V0-2.4,V0,0,0.55,mat='trim')  # platforms
    #STAGE5 fix: projecting bay lights, pent visors, shaped parapets
    for t in (0.22,0.5,0.78): s.win(((-2.0,V0-1.8),(2.0,V0-1.8)),t,1.05,1.2,3.1)  # bay front lights
    for uu in (-2.0,2.0): s.win(((uu,V0-1.8),(uu,V0+0.1)),0.5,1.0,1.2,3.1)  # bay side lights
    for seg,uu in ((Lf,U0),(Rt,U1)):  # pent visor + shaped parapet at gable ends
        s.box(uu-0.9,uu+0.9,V0+1.2,V1-1.2,5.35,5.62,mat='roof')
        s.box(uu-0.35,uu+0.35,-1.6,1.6,5.6,6.35,mat='wall'); s.box(uu-0.35,uu+0.35,-2.6,2.6,5.6,5.95,mat='wall')
        s.win(seg,0.5,1.15,4.45,5.45,'disc')  # louvered vent, larger
    s.box(-7,7,V1+0.1,V1+0.42,3.15,3.7,mat='trim')  # station sign board, lettering not modelled
    s.brackets(F,3.75,n=19); s.brackets(Bk,3.75,n=19)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
