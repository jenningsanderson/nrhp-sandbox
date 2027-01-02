#!/usr/bin/env python3
"""Cherokee County Courthouse (79001692), Peachtree and Central Sts., Murphy.
Evidence: 1926-27 Cherokee County Courthouse, Murphy: two-story blue-gray marble Neoclassical Revival, five-bay diagonal entrance pavilion, tetrastyle Corinthian portico, tan-stone cornice, monumental cupola rising two stories above roof with balustrade/urns, louvered round-arch cupola openings, copper lantern. NPS PDFs placeholders; NC HPO thematic nomination extract (files.nc.gov CE0002) + web read, no photos viewed. 2013 expansion inside footprint not marble-clad.
MATCH: IDENTITY CORRECTION identity_held: top candidate 106.9/479m2 named Cherokee County Historical Museum is the separate 1919 Carnegie library at 87 Peachtree next door (town tour), NOT the courthouse - explicitly rejected despite point-in-footprint (NRHP point falls in museum). Chosen named Cherokee County Courthouse footprint score 49.7, dist 15.3m, area 1693.5m2: historic courthouse merged with 2013 expansion, too-big/merged; historic block modelled in south portion, expansion mass as plain rear block. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.9m at -58.4deg, v depth 70.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001692"; NAME='Cherokee County Courthouse'; GERS="3a5a9da4-853e-499c-8697-6fa8ecdf3721"
ANG=-58.39; EAVE=9.0; TOTAL=26.0; W=31.95; D=70.70
U0=-14.49; U1=17.46; V0=-33.43; V1=37.27; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.52, 0.58, 0.64, 1]; ROOF=[0.42, 0.44, 0.47, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="stone"
ANCHOR=(-84.03290833170732,35.087055702439024)
FOOTPRINTS=[{'gersId': '3a5a9da4-853e-499c-8697-6fa8ecdf3721', 'version': 3, 'outline': [[-84.0332486, 35.086982], [-84.0332559, 35.0869441], [-84.0332196, 35.0869394], [-84.0332231, 35.0869212], [-84.0331973, 35.0869178], [-84.0332029, 35.0868887], [-84.0331626, 35.0868835], [-84.0331162, 35.0868253], [-84.0329608, 35.0869083], [-84.0329799, 35.0869322], [-84.0329688, 35.0869618], [-84.0329132, 35.0869896], [-84.0329011, 35.0869734], [-84.0327893, 35.0870294], [-84.0327607, 35.0869913], [-84.0327334, 35.087005], [-84.0327439, 35.087019], [-84.0326811, 35.0870506], [-84.032674, 35.0870412], [-84.0326499, 35.0870533], [-84.0326215, 35.0870158], [-84.0325154, 35.0870695], [-84.0325394, 35.0871013], [-84.0325075, 35.0871174], [-84.0325327, 35.0871507], [-84.0325082, 35.0871632], [-84.0326346, 35.0873298], [-84.0326627, 35.0873156], [-84.0326729, 35.087329], [-84.0328604, 35.0872339], [-84.032853, 35.0872241], [-84.0328907, 35.087205], [-84.0328975, 35.087214], [-84.0330435, 35.0871403], [-84.0330267, 35.0871181], [-84.0331275, 35.0870672], [-84.0331642, 35.087072], [-84.0331693, 35.0870454], [-84.0331949, 35.0870487], [-84.0331984, 35.0870303], [-84.0332383, 35.0870354], [-84.0332486, 35.086982]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002a000000d168bcbe200255c09babe639228b41408ab95add200255c0420af9fb208b414084e51945200255c0efdd8bd4208b414031fec753200255c01faadf3b208b4140317491e71f0255c05b385a1f208b414079680eff1f0255c02c723e2b1f8b4140d29c06561f0255c0f0879fff1e8b4140f0fd68931e0255c092fb67171d8b414033839d071c0255c01f20a9cf1f8b414039fbb9571c0255c013fc2598208b414075722b291c0255c02a807390218b4140d466f73f1b0255c0cb8ba779228b41402820370d1b0255c09b4fc2f1218b414029ca4a38190255c02f6585c7238b414005c655c0180255c0ad44ea87228b4140299fd44d180255c053cbd6fa228b41402fe9de79180255c0b8904770238b4140a1ec7772170255c0700c5c79248b41407d5bb054170255c0cab3812a248b4140ee2d9bef160255c023410290248b414060e97c78160255c01e9e6f55238b414072e778bb140255c0527de717258b414037b52220150255c03478a922268b4140fb57569a140255c0cef4b7a9268b41403da30804150255c069290fc1278b414084f6459d140255c015b5ea29288b4140f4ed6eaf160255c0ad7b759f2d8b414024134b25170255c01e3757282d8b4140ca3d1350170255c0067fbf982d8b414058d581621a0255c020cdfd7a2a8b4140d52478431a0255c02676c8282a8b4140ec3598e11a0255c01a868f88298b4140b1a71dfe1a0255c06ee00ed4298b41401bf67b621d0255c0f254d169278b41404419051c1d0255c0e03197af268b41404a46cec21e0255c0f3469c04258b41407999bc5c1f0255c0db32e02c258b4140ccae20721f0255c03522bd4d248b4140377980dd1f0255c064d46b69248b4140e4912eec1f0255c06b2112cf238b414060de8893200255c0114cdaf9238b4140d168bcbe200255c09babe639228b4140",-84.03290833170732,35.087055702439024)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    s.walls(U0+4,U1-4,V0,V0+16,0,EAVE)  # historic block, south portion of merged footprint
    s.walls(U0+6,U1-6,V0+16,V1-2,0,7.5)  # 2013 expansion plain rear mass
    s.roof_hip(U0+4,U1-4,V0,V0+16,EAVE,11.0,5.0)
    s.roof_hip(U0+6,U1-6,V0+16,V1-2,7.5,9.0,6.0)
    [s.win(S,t,1.4,1.4,4.2,'arch') for t in (0.15,0.32,0.68,0.85)]
    [s.win(S,t,1.4,5.2,8.2) for t in (0.15,0.32,0.5,0.68,0.85)]
    s.win(S,0.5,2.2,0.2,4.0,'door')
    [s.win(seg,t,1.3,1.6,4.2,'arch') for seg in (E,Wd) for t in (0.25,0.5,0.75)]
    s.box(CU-6,CU+6,V0-2.2,V0,8.2,9.0,mat='trim')  # portico entablature, tan stone
    [s.column(CU+x,V0-1.8,0.5,8.2,0.42) for x in (-5.2,-1.75,1.75,5.2)]  # tetrastyle Corinthian
    s.box(CU-6.4,CU+6.4,V0-2.6,V0+0.4,0,0.5,mat='trim')
    s.steps(S,0.5,w=4.0,top=0.5,n=3)
    s.band(U0+4,U1-4,V0,V0+16,8.3,9.0,mat='trim',off=0.14)  # tan cornice
    s.cyl(CU,V0+8,4.6,10.6,11.4,mat='trim',seg=16)  # cupola balustrade base
    s.cyl(CU,V0+8,3.6,11.4,17.5,mat='wall',seg=16)  # cupola lower stage
    s.cyl(CU,V0+8,2.7,17.5,21.5,mat='wall',seg=16)
    s.cone(CU,V0+8,3.1,21.5,24.2,mat='roof',seg=16)
    s.cyl(CU,V0+8,0.9,24.2,25.4,mat='accent',seg=12)  # copper lantern
    s.cone(CU,V0+8,1.1,25.4,26.0,mat='accent',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m two stories, cupola top 26.0m inferred (nomination: cupola rises full two stories above roof); Overture height 7.93m is expansion/eave scale, not cupola.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
