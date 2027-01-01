#!/usr/bin/env python3
"""Swift County Courthouse (77000771), 301 14th St. N, Benson.
Evidence: 1897-98 three-story brick+Kasota stone Richardsonian Romanesque courthouse on rusticated limestone foundation, four-story corner tower with gabled/pyramidal roof, triple-arched projecting entry with granite columns, projecting pavilions, central gables with finials each facade, pressed-metal cornices, stone frieze/tympani. Photos viewed.
MATCH: GERS a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b v2 score 90.0 dist 0.0m area 596.6m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['point-in-footprint', 'dist 0.0m']. awaiting judge
Anchor = footprint ring vertex-mean (-95.60115212,45.31710572), never NRHP point [-95.60118819699994, 45.31714425900003].
Frame: u at -21.4deg, modelled bounds u -15..15 v -11..11 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000771"; NAME="Swift County Courthouse"; GERS="a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b"
ANG=-21.4; EAVE=11.0; TOTAL=20.0
U0,U1,V0,V1=-15,15,-11,11
WALL=[0.5, 0.32, 0.26, 1]; ROOF=[0.26, 0.26, 0.3, 1]; ACCENT=[0.78, 0.7, 0.56, 1]; TEXTURE="brick"
ANCHOR=(-95.60115212,45.31710572)
FOOTPRINTS=[{'gersId': 'a5d7377a-5b64-42a1-9ab6-1a87d0e94c0b', 'version': 2, 'outline': [[-95.6009949, 45.3169528], [-95.6008913, 45.3171372], [-95.6012523, 45.3172376], [-95.6012703, 45.3172056], [-95.6013063, 45.3172156], [-95.6013689, 45.3171041], [-95.601055, 45.317017], [-95.601078, 45.3169759], [-95.6009949, 45.3169528]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000052450b376e657c01530cbe891a84640dc7cc80075e657c0292ca7f397a846404449edea7ae657c0e087de3d9ba8464097a36c367be657c0d50d6f319aa846403e586bcd7be657c0f8e351859aa846403795fbd37ce657c0b976fddd96a846403a0664af77e657c055a3570394a846401616dc0f78e657c0620f92aa92a84640052450b376e657c01530cbe891a84640",-95.60115212,45.31710572)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,15.2,7.0,over=0.45)
    s.walls(9.8,15.2,5.8,11.2,0,15.5); s.pyramid(12.5,8.5,3.0,3.0,15.5,20.2)
    s.walls(-15.2,-9.8,5.8,11.2,0,12.0); s.pyramid(-12.5,8.5,3.0,3.0,12.0,15.8)
    s.walls(-3.6,3.6,V1,V1+1.6,0,8.5); s.roof_gable(-3.6,3.6,V1-1,V1+1.6,8.5,11.8,axis='v',over=0.3)
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    for t in (0.33,0.5,0.67):
        s.win(((-3.6,V1+1.6),(3.6,V1+1.6)),t,1.5,0.4,4.0,'arch')
    for t in (0.1,0.22,0.78,0.9):
        for h0,h1 in ((1.4,4.0),(5.2,7.8),(8.8,10.5)):
            s.win(F,t,1.2,h0,h1,'arch' if h0<2 else 'rect')
    for seg in (Lf,Rt,Bk):
        for t in (0.2,0.4,0.6,0.8):
            for h0,h1 in ((1.4,4.0),(5.2,7.8),(8.8,10.5)):
                s.win(seg,t,1.15,h0,h1)
    s.win(((9.8,11.2),(15.2,11.2)),0.5,1.0,11.8,14.6,'arch')
    s.win(((15.2,11.2),(15.2,5.8)),0.5,1.0,11.8,14.6,'arch')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,10.5,11.0,mat='trim',off=0.11)
    s.band(U0,U1,V0,V1,0,1.1,mat='accent',off=0.08)
    s.band(9.8,15.2,5.8,11.2,14.9,15.5,mat='trim',off=0.09)
    for u in (-2.4,0,2.4):
        s.column(u,V1+1.85,0,4.3,0.22,mat='trim')
    s.chimney(6.5,-6,13.5,17.5,1.2)
    s.column(12.5,8.5,20.0,21.2,0.05,mat='trim')
    s.steps(((-3.6,V1+1.6),(3.6,V1+1.6)),0.5,w=5.5,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11m, tower total 20.2m from three-story+four-story tower form/photo; Overture height 10.9m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
