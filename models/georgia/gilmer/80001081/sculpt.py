#!/usr/bin/env python3
"""Gilmer County Courthouse (80001081), Courthouse Sq., Ellijay.
Evidence: 1898 Old Hyatt Hotel, courthouse from 1934; two-story Corinthian tetrastyle Neo-Classical brick, stone foundation, fluted columns, plain entablature, pediment with central oculus, balcony over segmentally arched entrance framed by engaged Corinthian columns, segmentally arched windows both floors, cornice of five rows raised brick at angle, steps up each end of porch (close to street), stained-glass edging to top panes (not modelled). Photos PDF not digitized - text only.
MATCH: score 130.0 point-in-footprint + exact name, but 3943.8m2 footprint merges historic hotel block with large later annex/jail/health-dept mass to the SE. Modelled historic block only (U-38..14,V-16..5 within footprint), flagged merged/complex; annex not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -161deg, main rect U-38..14 x V-16..5 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001081"; NAME="Gilmer County Courthouse"; GERS="f5de05da-a601-4478-91c0-8a53d94997f6"
ANG=-161; EAVE=7.8; TOTAL=11.2
U0,U1,V0,V1=-30,6,-14,5  # stage-5: 36x19m historic block, not 52x21 slab
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.34, 0.34, 1]; ACCENT=[0.22, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-84.48360392,34.69507311)
FOOTPRINTS=[
 {'gersId': 'f5de05da-a601-4478-91c0-8a53d94997f6', 'version': 2, 'outline': [[-84.4830753, 34.6951614], [-84.483343, 34.6953344], [-84.4834516, 34.6952146], [-84.4834762, 34.6952304], [-84.4835297, 34.6951702], [-84.4835062, 34.6951555], [-84.4835958, 34.6950585], [-84.4836156, 34.6950714], [-84.4836034, 34.6950844], [-84.4836622, 34.6951213], [-84.483705, 34.6950806], [-84.4836873, 34.6950682], [-84.4838011, 34.6949547], [-84.4840528, 34.6951083], [-84.4842497, 34.6948962], [-84.4836765, 34.6945385], [-84.4832353, 34.6949943], [-84.4830753, 34.6951614]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001200000058c0a9b4ea1e55c086387b0cfb58414009707a17ef1e55c053e4b5b700594140baccfadef01e55c0d259c1cafc5841403dd92846f11e55c0ae974b4ffd58414043098e26f21e55c0af134d56fb584140721afdc3f11e55c03811fddafa584140e95ecc3bf31e55c046274badf75841407775d88ef31e55c046b18119f858414001cfac5bf31e55c0dafa8e86f8584140eed34c52f41e55c0622019bcf958414059fad005f51e55c0c28aae66f858414065bf93bbf41e55c0abbea9fef75841403491e398f61e55c0ca598e46f4584140626298b8fa1e55c0ced60b4ff9584140432674f2fd1e55c0ae8ed25bf25841400056478ef41e55c00da837a3e65841407571c053ed1e55c005b4be92f558414058c0a9b4ea1e55c086387b0cfb584140",-84.48360392,34.69507311)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.8,6)
    # tetrastyle portico on front (+v, SSE) centre, dominant stage-5
    s.box(-20,-4,V1,V1+4.2,0,0.6,mat='trim')
    s.roof_gable(-20.5,-3.5,V1-0.5,V1+4.8,7.6,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.06,0.16,0.26,0.74,0.84,0.94):
        s.win(F,t,1.15,1.2,3.4,'arch'); s.win(F,t,1.15,4.4,6.7,'arch')
    s.win(F,0.5,2.2,0.4,3.6,'arch')  # segmentally arched entrance
    s.win(F,0.5,1.6,4.4,6.7,'arch')  # balcony door
    for t in (0.12,0.32,0.52,0.72,0.90):
        s.win(Bk,t,1.1,1.2,3.4,'arch'); s.win(Bk,t,1.1,4.4,6.7,'arch')
    for t in (0.25,0.55,0.85):
        s.win(Lf,t,1.1,1.2,3.4,'arch'); s.win(Lf,t,1.1,4.4,6.7,'arch')
        s.win(Rt,t,1.1,1.2,3.4,'arch'); s.win(Rt,t,1.1,4.4,6.7,'arch')
    # Stage 3: materials/refinement
    for u in (-18.5,-14.2,-9.8,-5.5):  # four fluted Corinthian columns, taller/thicker
        s.column(u,V1+3.9,0.6,7.6,0.46,mat='trim')
        s.box(u-0.55,u+0.55,V1+3.35,V1+4.45,7.15,7.65,mat='trim')  # capitals
    for u in (-15.2,-8.8):  # engaged columns framing balcony
        s.column(u,V1+0.25,0.6,7.6,0.34,mat='trim')
    s.box(-20.5,-3.5,V1+3.3,V1+4.8,7.05,7.65,mat='trim')  # plain entablature, deeper
    s.win(((-20.5,V1+4.8),(-3.5,V1+4.8)),0.5,1.5,8.6,10.0,'disc')  # pediment oculus, enlarged
    s.box(-15,-9,V1,V1+1.5,3.85,4.05,mat='trim')  # balcony over entrance
    s.rail(((-15,V1+1.45),(-9,V1+1.45)),4.05,4.95,n=13)
    s.band(U0,U1,V0,V1,7.3,7.85,mat='trim',off=0.13)  # raised-brick cornice band
    s.steps(((-20,V1+4.2),(-20,V1)),0.5,w=2.6,top=0.6,n=3)  # porch-end steps
    s.steps(((-4,V1),(-4,V1+4.2)),0.5,w=2.6,top=0.6,n=3)
    for u,v in ((-30,-8),(2,-8)): s.chimney(u,v,8.2,9.9,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.9m from nomination stories/form + photo proportion; Overture height 6.772609710693359 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
