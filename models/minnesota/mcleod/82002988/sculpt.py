#!/usr/bin/env python3
"""Winsted City Hall (82002988), 181 1st St., N., Winsted. Evidence: 1895 two-story orange-brick simplified Queen Anne city hall, rectangular, longitudinal axis parallel N 1st St (east principal facade), semicircular/segmental arched windows, recessed 2nd-story bays with pilasters, corbelled cornices, two square corner towers pyramidal roofs flanking central pediment name/date plaque, left (north) tower open belfry with fire bell, high granite foundation rear. Photo looking southwest viewed. MATCH: Named candidate 37f9061b 'Winsted City Hall' score48.8 dist16.2m area639.9m2, margin16.2 over unnamed south neighbour; footprint is merged/complex (west wing), model east main block only, identity_held for merged extent. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, footprint extent 30.0x30.0m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="82002988"; NAME='Winsted City Hall'; GERS="37f9061b-1e70-4af2-adf6-4fa3098afc06"
ANG=0.0; EAVE=8.2; TOTAL=12.6; W=30.04; D=30.03; CU=0.79; CV=-3.52
WALL=[0.62, 0.34, 0.22, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.22, 0.25, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-94.04637291,44.96547825)
FOOTPRINTS=[{'gersId':'37f9061b-1e70-4af2-adf6-4fa3098afc06','version':2,'outline':[[-94.0465536, 44.9654853], [-94.0464279, 44.9654871], [-94.0464279, 44.9654652], [-94.0464563, 44.965464], [-94.0464571, 44.9654208], [-94.0464288, 44.9654202], [-94.0464262, 44.9653106], [-94.0462005, 44.9653125], [-94.0462023, 44.9654202], [-94.0461722, 44.9654202], [-94.0461749, 44.9654665], [-94.0462023, 44.9654659], [-94.0462041, 44.9655704], [-94.0464244, 44.9655704], [-94.0464235, 44.9655823], [-94.0464429, 44.9655823], [-94.0465347, 44.9655823], [-94.0465527, 44.9655823], [-94.0465536, 44.9654853]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("01030000000100000013000000b560f3bbfa8257c06622b605957b4640ce07baacf88257c0dd9acf14957b4640ce07baacf88257c08ab6195d947b46405d4cd823f98257c090bb0853947b4640b04a3327f98257c06770a5e8927b4640ec6580b0f88257c0eaf29ce3927b46405dab98a5f88257c0b7bd384c8f7b4640c423f1f2f48257c0c3f5285c8f7b464000e07dfaf48257c0eaf29ce3927b4640003f3e7cf48257c0eaf29ce3927b464059599187f48257c019710168947b464000e07dfaf48257c09cf3f862947b46403b9c0a02f58257c029fe94cf977b464022ef0b9ef88257c029fe94cf977b46400491459af88257c0590c6833987b46406928a4ebf88257c0590c6833987b464044a8ad6cfa8257c0590c6833987b464098022db8fa8257c0590c6833987b4640b560f3bbfa8257c06622b605957b4640",-94.04637291,44.96547825)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # main block = east portion of merged footprint (u -4.4..13.6 rel anchor approx, centred here)
    s.walls(-8.9,8.9,-14.2,14.2,0,EAVE)
    s.roof_hip(-8.9,8.9,-14.2,14.2,EAVE,10.0,5.0,over=0.3)
    for v in (-12.6,12.6): s.walls(5.4,9.3,v-1.7,v+1.7,0,10.2)  # corner towers east facade
#S2
    EF=((8.9,-14.2),(8.9,14.2))  # east principal facade, t south->north
    for t in (0.16,0.30,0.42,0.58,0.70,0.84):
        s.win(EF,t,1.15,1.0,3.5,'arch'); s.win(EF,t,1.15,4.7,7.5,'arch')
    s.win(EF,0.5,1.8,0.2,3.4,'arch')
    for t in (0.2,0.45,0.7):
        s.win(((-8.9,14.2),(8.9,14.2)),t,1.05,4.7,7.4,'arch'); s.win(((8.9,-14.2),(-8.9,-14.2)),t,1.05,4.7,7.4,'arch'); s.win(((-8.9,14.2),(8.9,14.2)),t,1.05,1.0,3.4)
    s.win(((9.3,10.9),(9.3,14.3)),0.5,1.5,8.3,10.0,'arch')  # belfry opening north tower
#S3
    for v in (-12.6,12.6): s.pyramid(7.35,v,2.25,2.0,10.2,12.6 if v>0 else 11.6)
    s.band(-8.9,8.9,-14.2,14.2,7.75,8.2,mat='trim',off=0.13)  # corbelled cornice
    s.band(-8.9,8.9,-14.2,14.2,4.15,4.45,mat='trim',off=0.08)
    s.box(8.9,9.25,-3.2,3.2,8.2,8.75,mat='wall')  # central pediment base/plaque
    s.roof_gable(8.75,9.35,-3.4,3.4,8.75,9.9,axis='u',over=0.05)
    s.box(9.26,9.34,-1.9,1.9,8.3,8.68,mat='accent')  # CITY HALL plaque, lettering not modelled
    for v in (-9.5,-6.2,6.2,9.5): s.box(8.82,9.08,v-0.28,v+0.28,4.45,7.75,mat='trim')  # pilasters
    s.steps(EF,0.5,w=2.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 12.6m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
