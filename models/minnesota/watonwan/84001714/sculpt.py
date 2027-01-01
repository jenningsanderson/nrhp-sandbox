#!/usr/bin/env python3
"""Flanders' Block (84001714), 30 W. Main St., Madelia.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1872 two-story cream-brick commercial block, patterned brick cornice, eight arched double-hung second-level windows inset in secondary arches on north front, 1915 street level five archways in eastern five bays + conventional storefront in western three bays (later sheathing). Photo: north elevation viewed, flat parapet roof.
MATCH: Chosen GERS score 90.0 point-in-footprint, dist 0.0m, area 910.2m2, margin 84.7. 45.4m north front = 8 bays; stepped south rear in footprint modelled as polygon prism.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, bounds u[-20.4,25.2] v[-10.2,16.9] (45.6x27.1m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001714"; NAME="Flanders' Block"; GERS="babe2146-b806-4194-8bca-103b7a097775"
ANG=0; EAVE=8.2; TOTAL=8.8; W=45.6; D=27.1
U0,U1,V0,V1=-20.35,25.24,-10.15,16.93
POLY=[(25.03, 16.93), (-20.35, 16.57), (-20.21, -1.14), (-14.53, -1.09), (-14.49, -6.55), (-13.13, -8.11), (-5.16, -8.05), (-5.24, 2.5), (2.72, 2.55), (2.77, -3.92), (5.79, -3.9), (5.7, 7.18), (12.86, 7.23), (12.99, -10.15), (25.24, -10.05)]
WALL=[0.82, 0.74, 0.58, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.25, 0.23, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-94.41785910,44.05056099)
FOOTPRINTS=[{'gersId': 'babe2146-b806-4194-8bca-103b7a097775', 'version': 2, 'outline': [[-94.4175463, 44.0507141], [-94.4181134, 44.0507109], [-94.4181117, 44.0505507], [-94.4180407, 44.0505511], [-94.4180402, 44.0505017], [-94.4180232, 44.0504876], [-94.4179236, 44.0504882], [-94.4179246, 44.0505836], [-94.4178251, 44.0505841], [-94.4178245, 44.0505255], [-94.4177867, 44.0505257], [-94.4177878, 44.0506259], [-94.4176984, 44.0506264], [-94.4176967, 44.0504692], [-94.4175436, 44.0504701], [-94.4175463, 44.0507141]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000036c41d14b99a57c01979b4cc7d0646403dc1b45ec29a57c07e86dcb17d064640cc649357c29a57c01ca501727806464068b9c72dc19a57c06fa35c757806464073daae2bc19a57c03af2f6d676064640083e61e4c09a57c0406daf6076064640808ea042bf9a57c0bdeab76576064640694cd246bf9a57c063dbfd8579064640abfc7ca5bd9a57c04b992f8a79064640ecbdf8a2bd9a57c0990e9d9e770646400a4d6d04bd9a57c0c38d4aa077064640bd6a0a09bd9a57c0506ad4e87a064640dce51192bb9a57c0382806ed7a0646406a89f08abb9a57c047ba55c675064640dda9ca08b99a57c08276e2cd7506464036c41d14b99a57c01979b4cc7d064640",-94.41785910,44.05056099)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: footprint polygon prism, flat parapet roof
    s.prism(POLY,0,EAVE,mat='wall',cap='roof')
    # STAGE2 openings: north front 8 arched upper, 5 archways east + 3 storefronts west
    NF=((-20.3,16.7),(25.0,16.7))
    for i in range(8): s.win(NF,(i+0.5)/8,1.7,4.7,7.6,'arch')
    for i in range(3): s.win(NF,(i+0.5)/8,3.6,0.3,3.7)
    for i in range(3,8): s.win(NF,(i+0.5)/8,2.6,0.2,3.9,'arch')
    EF=((25.1,-10.0),(25.0,16.7)); WF=((-20.2,-1.1),(-20.3,16.6))
    for t in (0.3,0.55,0.8): s.win(EF,t,1.2,4.8,7.2,'arch')
    for t in (0.35,0.7): s.win(WF,t,1.2,4.8,7.2,'arch')
    # STAGE3 refinement: cornice + parapet cap, storefront band
    s.box(-20.5,25.2,16.55,16.95,7.85,8.55,mat='trim')
    s.box(-20.5,25.2,16.6,16.9,4.05,4.35,mat='trim')
    for i in range(8): s.box(-20.3+45.3*i/8-0.25,-20.3+45.3*i/8+0.25,16.55,16.9,4.35,7.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.8m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
