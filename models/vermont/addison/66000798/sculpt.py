#!/usr/bin/env python3
"""Willard, Emma, House (66000798), Middlebury, Addison County, VT.
Evidence: Emma Willard House: main block + rear wing + small ell, main/wing brick 2-story hipped roofs with interior chimneys, frame clapboard ell 1.5-story pitched roof, low stone foundation, painted white (Sec.7).
Evidence: Fanlights/sidelights over windows and entrances; full-length front porches removed.
Evidence: Middlebury College campus complex; footprint merges house with adjacent campus volumes, modelled as three masses within it.
Match: confident (named Emma Willard House, score 85.4, 2.7m). Chosen 5566b928-ba90-418f-9ec2-c492bd05318d score 85.4 dist 2.7m.
Footprint problem: merged/oversize campus footprint 550m2; house masses modelled inside, internal partition inferred
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 48.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="66000798"; NAME='Willard, Emma, House'; GERS="5566b928-ba90-418f-9ec2-c492bd05318d"
ANG=48.9; EAVE=6.8; TOTAL=11.2
WALL=[0.96, 0.95, 0.92]; ROOF=[0.38, 0.38, 0.39]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="brick"
ANCHOR=(-73.1739935388889, 44.00775623333333)
FOOTPRINTS=[
 {'gersId': '5566b928-ba90-418f-9ec2-c492bd05318d', 'version': 1, 'outline': [[-73.1740181, 44.007808], [-73.1740723, 44.0078417], [-73.1741009, 44.007818], [-73.1741741, 44.0077571], [-73.1741226, 44.007725], [-73.1741718, 44.0076841], [-73.1740526, 44.0076099], [-73.1740395, 44.0076208], [-73.1739464, 44.007563], [-73.1738886, 44.007611], [-73.1740176, 44.0076912], [-73.1738863, 44.0078004], [-73.1738318, 44.0077666], [-73.173745, 44.0078387], [-73.173891, 44.0079295], [-73.1739771, 44.0078579], [-73.1739662, 44.0078511], [-73.1739818, 44.0078382], [-73.1740181, 44.007808]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000005f1ad01c234b52c0d65240daff004640eee82400244b52c0c485f2f40001464011ed1978244b52c0fa28232e00014640dbd31fab254b52c0e967452ffe004640a61f1ed3244b52c0492eff21fd004640ab387aa1254b52c07f19e7cafb004640293284ad234b52c01bd0775cf9004640952d9276234b52c07a62e7b7f900464072d014f0214b52c06fd40ad3f70046406c89a6fd204b52c0800bb265f90046406b3bb71a234b52c0c63b7606fc0046403dee00f4204b52c0a7727f9aff0046404f006a0f204b52c02480f67efe004640fc3559a31e4b52c05312c8db000146406684b707214b52c03a9677d50301464030b0d870224b52c0f3c1d77c0101464000e72043224b52c06bdecc43010146405a468f84224b52c06b5496d7000146405f1ad01c234b52c0d65240daff004640",-73.1739935388889,44.00775623333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-15.4,3.0,-7.1,11.0,0,6.8)
    s.roof_hip(-15.4,3.0,-7.1,11.0,6.8,9.2,5.8)
    s.walls(3.0,19.9,-9.0,6.4,0,6.4)
    s.roof_hip(3.0,19.9,-9.0,6.4,6.4,8.8,4.9)
    s.walls(-13.6,-6.6,-16.9,-7.1,0,4.2)
    s.roof_gable(-13.6,-6.6,-16.9,-7.1,4.2,6.6,axis='v')
    # identity/openings
    W(((-15.4,-7.1),(3.0,-7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((3.0,11.0),(-15.4,11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((-15.4,11.0),(-15.4,-7.1)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.2,'rect')
    W(((3.0,-7.1),(3.0,11.0)),[0.125, 0.375, 0.625, 0.875],1.22,1.1,3.2,'rect')
    W(((-15.4,-7.1),(3.0,-7.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.3,6.4,'rect')
    W(((3.0,11.0),(-15.4,11.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.3,6.4,'rect')
    W(((-15.4,11.0),(-15.4,-7.1)),[0.125, 0.375, 0.625, 0.875],1.22,4.3,6.4,'rect')
    W(((3.0,-7.1),(3.0,11.0)),[0.125, 0.375, 0.625, 0.875],1.22,4.3,6.4,'rect')
    W(((3.0,-9.0),(19.9,-9.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((19.9,6.4),(3.0,6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,1.1,3.2,'rect')
    W(((3.0,6.4),(3.0,-9.0)),[0.167, 0.5, 0.833],1.22,1.1,3.2,'rect')
    W(((19.9,-9.0),(19.9,6.4)),[0.167, 0.5, 0.833],1.22,1.1,3.2,'rect')
    W(((3.0,-9.0),(19.9,-9.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.3,6.0,'rect')
    W(((19.9,6.4),(3.0,6.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.22,4.3,6.0,'rect')
    W(((3.0,6.4),(3.0,-9.0)),[0.167, 0.5, 0.833],1.22,4.3,6.0,'rect')
    W(((19.9,-9.0),(19.9,6.4)),[0.167, 0.5, 0.833],1.22,4.3,6.0,'rect')
    W(((-13.6,-16.9),(-6.6,-16.9)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-6.6,-7.1),(-13.6,-7.1)),[0.25, 0.75],1.22,1.0,2.8,'rect')
    W(((-13.6,-7.1),(-13.6,-16.9)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    W(((-6.6,-16.9),(-6.6,-7.1)),[0.167, 0.5, 0.833],1.22,1.0,2.8,'rect')
    s.win(((3.0,11.0),(-15.4,11.0)),0.5,1.35,0.2,2.9,'door')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for u,v in [(-10,2),(0,2),(10,-1)]: s.chimney(u,v,7.8,11.2,w=0.70,mat='wall')
    s.band(-15.4,3.0,-7.1,11.0,6.35,6.8,mat='trim',off=0.12); s.band(-15.4,3.0,-7.1,11.0,0,0.6,mat='trim',off=0.07)
    for u in (-12.2,-8.5,-4.9,-1.2,2.5): s.win(((3.0,11.0),(-15.4,11.0)),(3.0-u)/18.4,1.25,3.3,3.95,'arch')
    for t in (0.42,0.58): s.win(((3.0,11.0),(-15.4,11.0)),t,0.75,0.4,2.9,'rect')
    s.band(3.0,19.9,-9.0,6.4,5.95,6.4,mat='trim',off=0.12); s.band(-13.6,-6.6,-16.9,-7.1,3.85,4.2,mat='trim',off=0.10); s.band(3.0,19.9,-9.0,6.4,0,0.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/hip 9.2m from 2 stories; Overture height 7.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
