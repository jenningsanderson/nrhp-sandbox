#!/usr/bin/env python3
"""Tuzigoot Museum (10000518), Alternate US 89A HWY and Tuzigoot Rd, Tuzigoot National Monument, Clarkdale.
Evidence: 1935-36 WPA Pueblo Revival museum, one-story irregular plan, random-ashlar sandstone veneer over cement tile, jagged/stepped parapet masking low-pitched nearly flat roof, wooden lintels over openings, enclosed entrance porch projecting from west facade, residential wing with east porch, vigas/log columns. Text read; Photos PDF placeholder.
MATCH: Named 'Tuzigoot National Monument Visitor Center' 526.8m2 at 27.2m, name convergence strong despite score 12.8; identity_held distance. GERS 1cd520d5-756b-4555-a9c8-7b2538d740de v2 score 12.8 dist 27.2m area 526.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=34m at 105deg, v depth 17m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000518"; NAME='Tuzigoot Museum'; GERS="1cd520d5-756b-4555-a9c8-7b2538d740de"
ANG=105; EAVE=4.0; TOTAL=4.7; W=34; D=17; CU=0; CV=0
WALL=[0.62, 0.45, 0.32, 1]; ROOF=[0.5, 0.42, 0.34, 1]; ACCENT=[0.24, 0.18, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-112.02626229,34.77022049)
FOOTPRINTS=[{'gersId': '1cd520d5-756b-4555-a9c8-7b2538d740de', 'version': 2, 'outline': [[-112.0263725, 34.7701024], [-112.0264012, 34.7700562], [-112.0262762, 34.7700038], [-112.0262421, 34.7700587], [-112.0262917, 34.7700796], [-112.0261828, 34.7702547], [-112.0261429, 34.7702379], [-112.0261103, 34.7702903], [-112.0261847, 34.7703215], [-112.0261576, 34.7703651], [-112.026248, 34.770403], [-112.0262884, 34.7704199], [-112.0263536, 34.7703152], [-112.0262867, 34.7702871], [-112.0263956, 34.770112], [-112.0263725, 34.7701024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000e1404816b0015cc01a4927b792624140cfa4a88eb0015cc0808a99339162414071ea5e82ae015cc0da65097c8f624140d15158f3ad015cc0094092489162414000ea61c3ae015cc08ca8e4f791624140ef6d9ffaac015cc08f0bbdb49762414072214553ac015cc0e251cf2797624140ae2589caab015cc088765fdf98624140f5899702ad015cc0edf318e599624140ae22ed90ac015cc0693dd7529b6241407765170cae015cc0c2dec4909c624140e8908ab5ae015cc00358891e9d624140708802c7af015cc04cce3fb099624140773469aeae015cc0ed8387c49862414088b02b77b0015cc0ea20af0793624140e1404816b0015cc01a4927b792624140",-112.02626229,34.77022049)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.box(u0,u1,v0,v1,EAVE,TOTAL-0.25,mat='wall')
    s.walls(-3,3,v1,v1+2.6,0,4.5)  # enclosed entrance porch projecting front
    s.walls(u1-8,u1,v0-2.5,v0,0,3.6)  # residential wing offset
    s.walls(u0,u0+9,v1,v1+2.2,0,3.7)  # stepped irregular front wing, breaks rectangle
    s.box(u0,u0+9,v1,v1+2.2,3.7,4.15,mat='wall')
    # Stage 2 openings/features on modelled walls
    s.win(((-3,v1+2.6),(3,v1+2.6)),0.5,1.8,0.12,3.05,'door')  # door on enclosed entrance-porch wall
    for t in (0.25,0.75): s.win(((u0,v1+2.2),(u0+9,v1+2.2)),t,1.35,1.25,2.85)  # front-wing windows on its wall
    for t in (0.62,0.78,0.92): s.win(F,t,1.35,1.25,2.9)  # clear of entrance porch and front wing
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.3,1.3,2.9); s.win(Lf,t,1.2,1.3,2.9); s.win(Rt,t,1.2,1.3,2.9)
    # Stage 3 materials/refinement
    for i,u in enumerate(range(-16,17,4)): s.box(u-0.55,u+0.55,v1-0.3,v1+0.3,EAVE,TOTAL+(0.15 if i%2 else 0.55),mat='wall')  # stepped/jagged parapet, alternating heights
    for i,v in enumerate(range(-7,8,3)): s.box(u0-0.3,u0+0.3,v-0.5,v+0.5,EAVE,TOTAL+(0.5 if i%2 else 0.15),mat='wall'); s.box(u1-0.3,u1+0.3,v-0.5,v+0.5,EAVE,TOTAL+(0.15 if i%2 else 0.5),mat='wall')
    for u in range(-15,16,3): s.box(u-0.16,u+0.16,v1-0.2,v1+0.75,3.42,3.68,mat='accent')  # protruding viga ends
    for t in (0.62,0.78,0.92): s.box(u0+W*t-0.85,u0+W*t+0.85,v1,v1+0.22,2.95,3.18,mat='accent')  # wooden lintels over front windows
    s.box(u1-8,u1,v0-4.6,v0-2.5,3.05,3.28,mat='roof')  # residential east porch roof, attached to wing wall
    for u in (u1-7.6,u1-4,u1-0.4): s.column(u,v0-4.3,0,3.05,0.16,mat='accent')  # log porch columns
    s.band(u0,u1,v0,v1,3.15,3.4,mat='accent',off=0.08)  # lintel band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 4.7m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
