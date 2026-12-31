#!/usr/bin/env python3
"""Wiswell House (100009035), Cabot, Washington County, VT.
Evidence: Nomination PDFs placeholders; substitute SAH Archipedia entry via web search 2026-12-30.
Evidence: 1868/c.1890 Classic Cottage rebuilt with second story to front, eclectic ornament: pedimented window hoods, oriel window, iron-crested balcony over Greek Revival entrance, mansard roof added 1889 replacing dormers.
Evidence: Tiered two-story shingle-covered round bay one side of entrance, rounded porch other side (squared/expanded 1923); original colours red, ochre, white, dark gray.
Match: confident (point-in-footprint, score 90). Chosen f859a543-19dd-4388-a547-7059ac4e3d78 score 90.0 dist 0.0m.
Footprint problem: footprint merges house and rear ell/barn wing; main block + wing modelled; mansard approximated as steep gable/hip mass, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -31.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100009035"; NAME='Wiswell House'; GERS="f859a543-19dd-4388-a547-7059ac4e3d78"
ANG=-31.3; EAVE=6.8; TOTAL=9.6
WALL=[0.58, 0.26, 0.2]; ROOF=[0.28, 0.28, 0.3]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="clapboard"
ANCHOR=(-72.3085838, 44.404729608333334)
FOOTPRINTS=[
 {'gersId': 'f859a543-19dd-4388-a547-7059ac4e3d78', 'version': 1, 'outline': [[-72.308502, 44.4048387], [-72.3086161, 44.4048886], [-72.3087021, 44.4047881], [-72.3087254, 44.4047983], [-72.308759, 44.404759], [-72.3085714, 44.404677], [-72.3086039, 44.4046391], [-72.3084623, 44.4045772], [-72.3084061, 44.4046428], [-72.3085378, 44.4047004], [-72.3085297, 44.4047099], [-72.3085898, 44.4047362], [-72.308502, 44.4048387]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000000a302c7fbe1352c0dc5328c1d13346403821be5dc01352c0f9c2bf63d333464038ed73c6c11352c0ada7b118d0334640731c2e28c21352c0fbfc416ed03346401fd61bb5c21352c07ee19524cf334640c8de41a2bf1352c0c138b874cc334640c17a922ac01352c06897ca36cb33464022a3a8d8bd1352c0875a892fc9334640c358f0ecbc1352c0eb47d455cb3346401b255415bf1352c0cd560339cd3346400fd65af3be1352c0086fb488cd33464044b86eefbf1352c0f0405365ce3346400a302c7fbe1352c0dc5328c1d1334640",-72.3085838,44.404729608333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.4,4.8,-4.5,13.7,0,6.8)
    s.roof_gable(-11.4,4.8,-4.5,13.7,6.8,8.35,axis='v')
    s.walls(3.8,17.1,-9.4,-0.9,0,4.8)
    s.roof_gable(3.8,17.1,-9.4,-0.9,4.8,7.2,axis='u')
    # stage-2 identity/openings
    W(((-11.4,-4.5),(4.8,-4.5)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((4.8,13.7),(-11.4,13.7)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((-11.4,13.7),(-11.4,-4.5)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((4.8,-4.5),(4.8,13.7)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,3.0)
    W(((-11.4,-4.5),(4.8,-4.5)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.3)
    W(((4.8,13.7),(-11.4,13.7)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.3)
    W(((-11.4,13.7),(-11.4,-4.5)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.3)
    W(((4.8,-4.5),(4.8,13.7)),[0.125, 0.375, 0.625, 0.875],1.3,4.2,6.3)
    W(((3.8,-9.4),(17.1,-9.4)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,2.9)
    W(((17.1,-0.9),(3.8,-0.9)),[0.125, 0.375, 0.625, 0.875],1.3,1.0,2.9)
    W(((3.8,-0.9),(3.8,-9.4)),[0.25, 0.75],1.3,1.0,2.9)
    W(((17.1,-9.4),(17.1,-0.9)),[0.25, 0.75],1.3,1.0,2.9)
    s.win(((-11.4,-4.5),(4.8,-4.5)),0.5,1.25,0.25,2.85,'door')
    s.cyl(-9.5,-5.2,1.9,0,6.4,mat='wall',seg=12); s.cone(-9.5,-5.2,2.2,6.4,7.6,mat='roof',seg=12)
    BX(-6,1,-6.2,-4.5,3.0,3.3,mat='roof')
    for u in (-5.6,-2.5,0.6): s.column(u,-6.0,0,3.0,r=0.11)
    for u in (-8,-3,2): s.dormer(u,-4.15,'S',7.15,w=1.3,h=1.45,depth=1.4)
    # stage-3 materials/refinement
    s.band(-11.4,4.8,-4.5,13.7,6.4,6.8,mat='trim',off=0.1); s.chimney(-3,4,9.2,10.7,w=0.8,mat='wall')
    # stage-5 judge fix: mansard frustum, tiered round bay with conical cap,
    # oriel window, iron-crested balcony, pedimented hoods, rounded porch
    _a=[(-11.65,-4.75),(5.05,-4.75),(5.05,13.95),(-11.65,13.95)]
    _b=[(-9.7,-2.8),(3.1,-2.8),(3.1,12.0),(-9.7,12.0)]
    for _k in range(4):
        s.B.roof_quad('roof',(s.T(*_a[_k]),6.7),(s.T(*_a[(_k+1)%4]),6.7),
                      (s.T(*_b[(_k+1)%4]),9.5),(s.T(*_b[_k]),9.5))
    BX(-9.7,3.1,-2.8,12.0,9.4,9.68,mat='roof')
    s.cyl(-9.5,-5.2,2.02,3.25,3.52,mat='trim',seg=14)
    s.cyl(-9.5,-5.2,1.78,6.35,8.15,mat='wall',seg=14)
    s.cone(-9.5,-5.2,2.15,8.15,9.45,mat='roof',seg=14)
    for _da in (-0.65,0,0.65):
        import math as _m
        _cx,_cy=-9.5+1.92*_m.sin(_da),-5.2-1.92*_m.cos(_da)
        s.win(((_cx-0.5,_cy),(_cx+0.5,_cy)),0.5,0.95,1.05,2.95)
        s.win(((_cx-0.5,_cy),(_cx+0.5,_cy)),0.5,0.95,4.25,6.1)
    BX(1.0,3.5,-6.15,-4.35,3.75,6.45,mat='wall')
    s.pyramid(2.25,-5.25,1.45,1.1,6.45,7.35,mat='roof')
    s.win(((1.0,-6.15),(3.5,-6.15)),0.5,1.7,4.15,6.05)
    BX(-5.1,-1.5,-6.45,-4.35,3.32,3.55,mat='trim')
    s.rail(((-5.0,-6.35),(-1.6,-6.35)),3.58,4.42,n=22)
    s.cyl(-3.3,-5.55,2.65,0,0.34,mat='trim',seg=16)
    for u in (-9.4,-5.35,-1.3,2.75):
        BX(u-0.85,u+0.85,-4.78,-4.38,3.08,3.34,mat='trim')
        BX(u-0.85,u+0.85,-4.78,-4.38,6.35,6.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/top 9.6m from 2.5 stories; Overture height 11.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
