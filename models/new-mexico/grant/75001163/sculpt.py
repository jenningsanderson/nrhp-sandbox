#!/usr/bin/env python3
"""Ailman, H. B., House (75001163), 314 W. Broadway, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1881 two-story locally-fired brick, 2.5-story square turret inset SW, Mansard metal roofs, decorated shingles upper story/turret, gable dormers all turret sides + main east/west/south, large bay windows south/east lower, wooden urns, bracketed entablatures, 1890s flat-roof single-story west addition, metal veranda on eight squared posts sheltering front door. Photos viewed.
MATCH: Point-in-footprint, but footprint is merged/oversize (1031m2, incl. later garage/grounds structures); model at house scale centred on anchor, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28m at 180deg, v depth 14m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001163"; NAME='Ailman, H. B., House'; GERS="4a67c7ff-ed80-45f6-bb9c-983c0ee0540e"
ANG=180; EAVE=6.4; TOTAL=9.8; W=28; D=14; CU=0; CV=0
WALL=[0.46, 0.25, 0.19, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.16, 0.2, 0.25, 1]; TEXTURE='brick'
ANCHOR=(-108.27845279, 32.77035449)
FOOTPRINTS=[
 {'gersId': '4a67c7ff-ed80-45f6-bb9c-983c0ee0540e', 'version': 2, 'outline': [[-108.278465, 32.7703978], [-108.2782492, 32.7703777], [-108.2782323, 32.7705057], [-108.2784128, 32.7705225], [-108.2784027, 32.770599], [-108.2784951, 32.7706076], [-108.2785048, 32.7705336], [-108.2785294, 32.7705359], [-108.278543, 32.7704323], [-108.2785732, 32.7704351], [-108.2786121, 32.7701396], [-108.2785176, 32.7701308], [-108.2785262, 32.7700654], [-108.2783977, 32.7700535], [-108.2783769, 32.770211], [-108.2784151, 32.7702146], [-108.278406, 32.7702843], [-108.278479, 32.7702911], [-108.278465, 32.7703978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000130000002905dd5ed2115bc086f425659c624040d888bbd5ce115bc0aa8889bc9b624040374cd98ece115bc0d87047ee9f6240406bb2eb83d1115bc0842a357ba06240408fe78e59d1115bc047aaeffca262404029a61cddd2115bc047061445a3624040dbf1cb05d3115bc00d3c52d8a06240405efef96cd3115bc06c729deba0624040e7e104a6d3115bc01b248e869d624040b1e2af24d4115bc062180b9e9d6240404671d8c7d4115bc061ad35ef9362404011d77b3bd3115bc037d263a59362404011058e5fd3115bc0fd63c6809162404006329644d1115bc0ce55f31c916240408f5d58edd0115bc07e022846966240409b4d918dd1115bc06cf35a6496624040a7406667d1115bc0a68f0aad98624040dc679599d2115bc02f7315e6986240402905dd5ed2115bc086f425659c624040',-108.27845279,32.77035449)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: compact house (not long block): low flat-roof west addition,
    # dominant 2.5-storey SW turret, main brick block with steep Mansard.
    s.walls(-12.4,-7.2,-4.6,4.2,0,3.0); s.box(-12.55,-7.05,-4.75,4.35,3.0,3.28,mat='roof')  # west addition demoted (merged footprint)  # west addition + veranda roof level
    s.walls(-7.2,-2.4,0.8,6.4,0,7.9)  # SW turret, inset, full 2.5 storeys
    s.roof_hip(-7.2,-2.4,0.8,6.4,7.9,9.7,1.5,over=0.3)  # turret Mansard
    s.box(-5.7,-3.9,2.5,4.7,9.55,10.55,mat='wall'); s.pyramid(-4.8,3.6,1.15,1.35,10.55,11.5)  # turret cupola/dormer cap
    s.walls(-2.4,8.2,-5.6,6,0,EAVE)  # main block shortened (was oversized/long)  # main two-story brick block
    s.roof_hip(-2.4,8.2,-5.6,6,EAVE,8.7,2.0,over=0.35)  # steep lower Mansard slope
    s.roof_hip(-0.6,6.6,-4.0,4.2,8.55,9.6,1.6,over=0.15)  # upper Mansard tier
    s.band(-7.2,8.2,-5.6,6.4,3.3,3.6,mat='trim',off=0.09)  # bracketed entablature line
    s.brackets(((-2.4,6),(8.2,6)),6.35,n=10); s.brackets(((-7.2,6.4),(-2.4,6.4)),7.85,n=6)
    MF=((-2.4,6),(8.2,6)); TF=((-7.2,6.4),(-2.4,6.4)); WF=((-12.4,4.2),(-7.2,4.2))
    for tt in (0.18,0.42,0.66,0.9): s.win(MF,tt,1.15,0.95,2.75,'rect'); s.win(MF,tt,1.15,4.1,5.95,'rect')
    for tt in (0.5,): s.win(TF,tt,1.25,0.95,2.85,'rect'); s.win(TF,tt,1.25,4.1,6.1,'rect'); s.win(TF,tt,1.1,6.55,7.6,'arch')
    for tt in (0.3,0.7): s.win(WF,tt,1.1,0.95,2.6,'rect')
    for tt in (0.25,0.6,0.9): s.win(((8.2,6),(8.2,-5.6)),tt,1.05,0.95,2.75,'rect'); s.win(((8.2,6),(8.2,-5.6)),tt,1.05,4.1,5.95,'rect')  # east bays rhythm
    s.box(3.2,6.4,6,6.9,0,3.2,mat='wall'); s.box(3.0,6.6,6,7.05,3.2,3.5,mat='roof')  # south bay window
    s.win(((3.2,6.9),(6.4,6.9)),0.5,1.9,0.8,2.8,'rect')
    s.box(8.2,9.05,-1.6,1.6,0,3.2,mat='wall'); s.win(((9.05,1.6),(9.05,-1.6)),0.5,1.9,0.8,2.8,'rect')  # east bay
    s.dormer(-4.8,6.4,'S',7.55,w=1.35,h=1.5,depth=0.8)  # turret dormer
    s.dormer(1.2,5.6,'S',6.15,w=1.45,h=1.65,depth=1.1); s.dormer(5.2,5.6,'S',6.15,w=1.45,h=1.65,depth=1.1); s.dormer(6.9,5.6,'S',6.15,w=1.3,h=1.55,depth=1.0)
    # Stage 6: veranda only across turret+main front (not the west addition),
    # on squared posts with bases; decorated-shingle courses upper storey/turret.
    s.box(-7.4,8.2,6.2,8.15,3.02,3.3,mat='roof')  # veranda roof, house front only
    s.box(-7.4,8.2,7.95,8.15,2.72,3.02,mat='trim')  # veranda entablature
    for u in (-6.8,-3.6,-0.4,2.8,6.0,7.9):
        s.box(u-0.16,u+0.16,7.82,8.14,0,2.72,mat='trim'); s.box(u-0.24,u+0.24,7.74,8.22,0,0.35,mat='wall')  # squared posts + bases
    for u in (-6.8,-0.4,6.0,7.9): s.cyl(u,8.05,0.24,3.3,3.68,mat='trim'); s.cone(u,8.05,0.3,3.68,4.08,mat='trim')  # urns
    for h in (4.02,4.62,5.22,5.82): s.box(-2.35,8.15,6.0,6.1,h,h+0.16,mat='roof')  # decorated shingle courses, main upper front
    for h in (6.35,6.9,7.45): s.box(-7.15,-2.45,6.4,6.5,h,h+0.16,mat='roof')  # shingle courses, turret upper
    s.win(MF,0.06,1.5,0.15,2.95,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
