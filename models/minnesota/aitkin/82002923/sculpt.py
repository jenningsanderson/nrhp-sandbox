#!/usr/bin/env python3
"""Aitkin County Courthouse and Jail (82002923), 209 and 217 2nd St., NW, Aitkin.
Evidence: Courthouse 1929 Beaux-Arts: 2-storey flat roof/parapet, light brick + Bedford stone, slightly projecting 3-bay centre flanked by single bays, stone raised foundation, paired engaged pilasters, inscription stone 'Aitkin County' on parapet, symmetrical multi-pane windows in recessed panels, upper shorter, hoods/consoles over 3 central 1st-floor openings. Jail 1915 west: 2-storey red-brick hip-roof sheriff residence + rear cell block, columned portico/transom/sidelights, quoined corners, entablature, stone sills/lintels/keystones, 6/1 windows, segmental dormers. Photos viewed (both).
MATCH: chosen candidate idx0 score 111.1 dist 0.0m area 2513.2m2 margin_vs_other 78.2 sources OpenStreetMap,Microsoft ML Buildings name=Aitkin County Courthouse; footprint 72.9x64.6m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 72.9m at 0deg, v depth 64.6m, centre offset (2.45,-0.13).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002923"; NAME='Aitkin County Courthouse and Jail'; GERS="9afa9ecb-3c98-4770-92fe-d80c663fa0c9"
ANG=0; EAVE=9.5; TOTAL=11.0; W=72.9; D=64.6; CU=2.45; CV=-0.13
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-93.71051521,46.53279137)
FOOTPRINTS=[{'gersId': '9afa9ecb-3c98-4770-92fe-d80c663fa0c9', 'version': 2, 'outline': [[-93.7102134, 46.5330809], [-93.7104583, 46.5330791], [-93.7104572, 46.5330043], [-93.7105156, 46.5330039], [-93.710626, 46.5330031], [-93.7106219, 46.5328524], [-93.7107199, 46.5328511], [-93.7107188, 46.5327749], [-93.7109592, 46.5327732], [-93.7109568, 46.5326144], [-93.7108201, 46.5326153], [-93.7108191, 46.5325468], [-93.7107509, 46.5325473], [-93.7107501, 46.532498], [-93.7104178, 46.5324985], [-93.7104084, 46.5325377], [-93.7103536, 46.5325408], [-93.7103701, 46.5328108], [-93.7103708, 46.5328581], [-93.7100072, 46.5328641], [-93.7100089, 46.532973], [-93.7100106, 46.5330824], [-93.7102134, 46.5330809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000958be722746d57c0a6cfb3fe3b444740feea1626786d57c02f579aef3b4447404bcd7921786d57c04e90227c394447400f536c16796d57c0fa91c77839444740fd6b79e57a6d57c05495117239444740921447d47a6d57c02dcce7813444474073c7516f7c6d57c09e11007734444740c0a9b46a7c6d57c099d0c9f7314447409532045b806d57c0b71787e9314447409b37f350806d57c078b06ab52c444740bab596137e6d57c0b46cf7bc2c444740d1f7640f7e6d57c073cb587e2a44474090c657f17c6d57c05b898a822a4447403dc8fced7c6d57c0bb97fbe428444740c35f387c776d57c0a4552de9284447407033cb54776d57c08bb102322a4447402326f26e766d57c091e4034c2a4447409ae326b4766d57c0517af02433444740238216b7766d57c05074b8b1344447402cfb09c2706d57c0325b0de4344447409d572bc9706d57c054539275384447400eb44cd0706d57c05e09490b3c444740958be722746d57c0a6cfb3fe3b444740",-93.71051521,46.53279137)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-2,34,-14,16,0,EAVE); s.box(-2,34,-14,16,EAVE,TOTAL-0.5,mat='roof')  # courthouse east (in footprint bbox)
    s.walls(-34,-12,-8,10,0,7.6); s.roof_hip(-34,-12,-8,10,7.6,10.2,4.5)  # jail west
    s.walls(-30,-16,-24,-8,0,6.5); s.roof_hip(-30,-16,-24,-8,6.5,8.6,3.5)  # rear cell block
    # Stage 2: openings/features
    for t in (0.08,0.24,0.40,0.56,0.72,0.88):
        s.win((( -2,16),(34,16)),t,1.8,1.4,4.6); s.win(((-2,16),(34,16)),t,1.8,5.8,8.4)
    s.win(((-2,16),(34,16)),0.5,2.4,0.2,3.8,'door')
    for t in (0.2,0.4,0.6,0.8):
        s.win(((-34,10),(-12,10)),t,1.1,1.2,3.4); s.win(((-34,10),(-12,10)),t,1.1,4.6,6.8)
    s.win(((-34,10),(-12,10)),0.5,1.6,0.2,3.2,'door')
    # Stage 3: materials/refinement
    s.band(-2,34,-14,16,0,1.4,mat='trim',off=0.09); s.band(-2,34,-14,16,8.9,9.5,mat='trim',off=0.12)
    for u in (8,16,24): s.column(u,16.25,1.4,8.9,0.34,mat='trim')
    s.box(11,21,16,16.18,9.5,10.5,mat='trim')  # inscription stone, lettering not modelled
    for u in (-29,-23): s.column(u,11.2,0.4,4.2,0.18,mat='trim')
    s.box(-31,-15,10,11.6,4.2,4.55,mat='roof'); s.steps(((-34,10),(-12,10)),0.5,w=2.4,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 11.0m from nomination form + photo proportion; Overture height 8.246466636657715 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
