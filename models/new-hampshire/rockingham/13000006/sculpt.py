#!/usr/bin/env python3
"""North Hampton Town Hall (13000006), 231 Atlantic Ave., North Hampton, NH.
Evidence: Text+photos in Text PDF viewed: 1844 Greek Revival clapboard, granite foundation, recessed-panel pilasters/entablature, front pediment semi-elliptical blind fan, asphalt gable, 2-stage square tower +1920 clock stage pyramidal roof gold weathervane, open belfry arched openings Revere bell, center south entrance platform, 6/6 front windows, side 4 evenly spaced 12/12 (1886 rear addition), basement east doors.
MATCH: REJECTED top b96b7f8e score105.6 point-in-footprint area1482 name 'North Hampton Fire & Rescue' - wrong identity/oversize merged. Reassigned 07391a9b exact name 'North Hampton Town Hall' dist38.3m area230, 10x24m gable-front form fits text/photo; NPS point sits in fire station footprint south.
Identity: confident reassigned exact-name. Frame u at -9deg from east, explicit dimensions rooted in Overture footprint 07391a9b-75c8-48b5-ba04-e1def2ba76f8 v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="13000006"; NAME="North Hampton Town Hall"; GERS="07391a9b-75c8-48b5-ba04-e1def2ba76f8"
ANG=-9; EAVE=5.8; TOTAL=14.8
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.829453950,42.973318950)
FOOTPRINTS=[{'gersId': '07391a9b-75c8-48b5-ba04-e1def2ba76f8', 'version': 2, 'outline': [[-70.8293828, 42.9733954], [-70.8294898, 42.9734075], [-70.8295019, 42.9733502], [-70.8295097, 42.9733511], [-70.8295429, 42.9731934], [-70.8294213, 42.9731797], [-70.8293882, 42.9733368], [-70.829395, 42.9733375], [-70.8293828, 42.9733954]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005b77989b14b551c0d6897038987c454066d7625c16b551c02f17f19d987c4540121e238f16b551c00c4746bd967c4540bf4ddaaf16b551c04803d3c4967c454042881a3b17b551c06ed7f099917c4540c686133d15b551c0c8500427917c45400dac3eb214b551c024ffdd4c967c4540d21dc4ce14b551c0363cbd52967c45405b77989b14b551c0d6897038987c4540",-70.829453950,42.973318950)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.5,3.5,-14,2,0,5.8)
    s.roof_gable(-6.5,3.5,-14,2,5.8,8.6,axis='v',over=0.35)
    s.walls(-3.5,5.5,2,9.5,0,4.2)
    s.roof_gable(-3.5,5.5,2,9.5,4.2,6.1,axis='v',over=0.3)
    s.walls(-3.4,0.4,-14,-10.2,5.8,10.4)
    s.walls(-3.1,0.1,-13.7,-10.5,10.4,12.6)
    s.pyramid(-1.5,-12.1,2.0,2.0,12.6,14.4,mat='roof')
    # Openings/features
    F=((-6.5,-14),(3.5,-14))
    s.win(F,0.5,1.25,0.2,2.9,'door')
    s.win(F,0.18,1.0,1.2,3.4); s.win(F,0.82,1.0,1.2,3.4)
    s.win(F,0.5,1.5,6.6,7.6,'disc')
    for seg in (((-6.5,-14),(-6.5,2)),((3.5,2),(3.5,-14))):
        for t in (0.16,0.4,0.64,0.88): s.win(seg,t,1.05,1.5,4.6)
    for t in (0.3,0.7): s.win(((-3.5,9.5),(5.5,9.5)),t,0.95,1.2,3.1)
    for seg in (((-3.4,-14),(0.4,-14)),((0.4,-10.2),(-3.4,-10.2)),((-3.4,-10.2),(-3.4,-14)),((0.4,-14),(0.4,-10.2))):
        s.win(seg,0.5,1.15,8.4,10.1,'arch')
    for seg in (((-3.1,-13.7),(0.1,-13.7)),((0.1,-10.5),(-3.1,-10.5)),((-3.1,-10.5),(-3.1,-13.7)),((0.1,-13.7),(0.1,-10.5))):
        s.win(seg,0.5,1.25,11.0,12.2,'disc')
    # Materials/refinement
    s.band(-6.5,3.5,-14,2,5.35,5.8,mat='trim',off=0.1)
    s.band(-6.5,3.5,-14,2,0,0.7,mat='accent',off=0.07)
    s.band(-3.4,0.4,-14,-10.2,10.05,10.4,mat='trim',off=0.09)
    s.box(-1.58,-1.42,-12.18,-12.02,14.4,14.8,mat='accent')
    s.box(-4.2,1.2,-15.0,-14,0,0.45,mat='trim')
    s.steps(F,0.5,w=2.2,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 14.8m from nomination/web form + photo proportion; Overture height None not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
