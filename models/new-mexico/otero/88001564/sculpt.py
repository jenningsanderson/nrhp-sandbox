#!/usr/bin/env python3
"""Administration Building (88001564), 1900 N. White Sands Blvd., NMSVH, Alamogordo.
Evidence: 1918 Trost & Trost one-story brick Mediterranean, hipped French-tile roof, soffitted overhang dentil course, metal casements with continuous concrete sill/lintel band, brick arches, flat-roof entry with fanlites and 24-lite door. Photos PDF not digitized.
MATCH: score 54.1, 1.6m, now 'Paul and Lois Tapia Building'; 322m2 fits nomination boundary ~80x40ft; 'Linda Lyle Administration Building' 44m away rejected as later/larger admin block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15m at 90deg, v depth 23m, front facade at +v, centre offset (-1.3,-1.2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001564"; NAME='Administration Building'; GERS="1457211b-c145-41f7-ae97-40e7f1dae460"
ANG=90; EAVE=4.6; TOTAL=7.4; W=15; D=24.4; CU=2.5; CV=0.0
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.6, 0.32, 0.2, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE='brick'
ANCHOR=(-105.959921,32.91439361)
FOOTPRINTS=[
 {'gersId': '1457211b-c145-41f7-ae97-40e7f1dae460', 'version': 2, 'outline': [[-105.9597891, 32.9144845], [-105.9600519, 32.9144828], [-105.9600509, 32.9143705], [-105.9599656, 32.914371], [-105.9599654, 32.9143479], [-105.9598784, 32.9143485], [-105.9598786, 32.9143716], [-105.9597881, 32.9143721], [-105.9597891, 32.9144845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000aae3422f6d7d5ac07619fed30d7540409c3d867d717d5ac09460bbc50d754040b47f5479717d5ac0adf6b0170a7540403e528e13707d5ac096b4e21b0a754040a992b712707d5ac049d51b5a09754040c108d0a56e7d5ac0c652245f0975404056c8a6a66e7d5ac01332eb200a754040c225112b6d7d5ac0fbef1c250a754040aae3422f6d7d5ac07619fed30d754040',-105.959921,32.91439361)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): dark metal-casement glass (cream blank openings fixed), sill+lintel bands, dentil course, soldier wainscot, columned flat-roof entry with fanlite/24-lite door, footprint notch traced, richer brick
    s=UVSculptor(PTS,T,_th)
    # footprint-traced plan: main block + west wings with recessed entry notch
    s.walls(-2,10,V0,V1,0,EAVE); s.walls(-5,-2,4,V1,0,EAVE); s.walls(-5,-2,V0,-4,0,EAVE)
    s.roof_hip(-5,10,V0,V1,EAVE,TOTAL,5.2,over=0.55)  # thick French-tile hip, deep overhang
    # entry: flat-roof canopy on columns, fanlite arch, 24-lite door (grid bars)
    s.box(CU-2.6,CU+2.6,V1,V1+2.0,3.45,3.72,mat='trim')
    s.box(CU-2.6,CU+2.6,V1+1.85,V1+2.0,3.72,3.95,mat='trim')  # concrete coping
    for u in (CU-2.25,CU+2.25): s.column(u,V1+1.7,0,3.45,0.13,mat='trim')
    s.win(F,0.5,1.9,0.12,2.85,'door')
    s.win(F,0.5,1.9,2.95,3.4,'arch')  # fanlite
    for i in range(4): s.box(CU-0.72+i*0.48-0.03,CU-0.72+i*0.48+0.03,V1+0.02,V1+0.1,0.35,2.7,mat='trim')
    # metal casements, dark glass, brick arches; continuous sill AND lintel bands
    for t in (0.14,0.3,0.7,0.86): s.win(F,t,1.15,0.95,2.8,'arch')
    for t in (0.18,0.42,0.66,0.88): s.win(Rt,t,1.0,0.95,2.8,'arch')
    for t in (0.2,0.8): s.win(Lf,t,1.0,0.95,2.8,'arch')
    s.band(U0,U1,V0,V1,2.92,3.14,mat='trim',off=0.08)  # lintel band
    s.band(U0,U1,V0,V1,0.72,0.9,mat='trim',off=0.08)  # sill band
    s.band(U0,U1,V0,V1,0,0.55,mat='roof',off=0.05)  # soldier-course wainscot, tile-red brick (was black)
    for i in range(18):  # dentil course under eave, front
        u=U0+0.5+i*(W-1)/17; s.box(u-0.14,u+0.14,V1-0.05,V1+0.28,EAVE-0.42,EAVE-0.12,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
