#!/usr/bin/env python3
"""Harrison, Sen. James A., House (85001854), 449 Morley, Nogales.
Evidence read/viewed: Text PDF not digitized; inventory form+photo in Photos PDF viewed. 1915 Sen. James A. Harrison House, best preserved 2-story Bungalow in Nogales, tufa-stone coursed ashlar, high-pitch gable asphalt shingle, exposed rafters with purlins, offset entry wood door sidelights/toplight, 1/1 wood double-hung, photo shows front dormer gables, bay windows both floors, stone chimney; 30x60 slump-block rear addition noted, not modelled.
MATCH: identity_held near-tie: chosen fd499b06 score37.9 dist2.1m area121.5m2 nearest fragment; rival fragments b37a36fc/d8e2ba60/2732fdb3 (148-161m2, 4-9m) are addition/neighbour masses, rejected for primary. Modelled block is the chosen footprint rectangle, openings on its walls only.
Frame: u at -44deg, modelled block u[-5.6,5.6] v[-5.4,5.4] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001854"; NAME='Harrison, Sen. James A., House'; GERS="fd499b06-40f3-4b3f-abc8-fefb34412b6d"
ANG=-44; EAVE=6.2; TOTAL=9.4
WALL=[0.6, 0.53, 0.46, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="ashlar"
ANCHOR=(-110.93667827,31.33816712)
FOOTPRINTS=[{'gersId': 'fd499b06-40f3-4b3f-abc8-fefb34412b6d', 'version': 1, 'outline': [[-110.936596, 31.3381671], [-110.9366812, 31.3382374], [-110.9367605, 31.3381671], [-110.9366754, 31.3380969], [-110.936596, 31.3381671]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f645930f1bb5bc04a157b1e92563f40cb31b495f2bb5bc0b948ebb996563f40d1eb4fe2f3bb5bc04a157b1e92563f40ef7d607df2bb5bc00561b8848d563f401f645930f1bb5bc04a157b1e92563f40",-110.93667827,31.33816712)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-5.6,5.6,-5.4,5.4
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.5)
    # Stage 2
    s.win(Bk,0.34,1.15,0.15,2.85,'door')
    s.win(Bk,0.72,1.7,0.85,3.0); s.win(Bk,0.72,1.55,3.85,5.85)
    s.win(Bk,0.3,1.0,3.85,5.85)
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,0.95,1.15,2.95); s.win(seg,t,0.95,3.9,5.8)
    for t in (0.35,0.65): s.win(F,t,0.95,3.9,5.8)
    # Stage 3
    s.dormer(-3.2,-3.4,'S',6.7,w=1.5,h=1.6,depth=1.9)
    s.dormer(3.2,-3.4,'S',6.7,w=1.5,h=1.6,depth=1.9)
    s.box(2.2,5.2,V0-0.85,V0,0,6.2,mat='wall')  # two-storey bay (both floors, photo)
    s.roof_hip(2.2,5.2,V0-0.85,V0,6.2,6.85,0.9,over=0.18)
    for h0,h1 in ((0.85,3.0),(3.85,5.85)): s.win(((2.2,V0-0.85),(5.2,V0-0.85)),0.5,1.7,h0,h1)
    for t in (0.22,0.46): s.win(Bk,t,0.42,0.35,2.85)  # entry sidelights
    s.win(Bk,0.34,1.3,2.95,3.35)  # entry toplight
    s.brackets(Bk,6.15,n=8)  # exposed rafters/purlin tails on front
    s.chimney(-4.2,3.8,7.2,9.8,0.7)
    s.band(U0,U1,V0,V1,5.95,6.2,mat='trim',off=0.1)
    s.steps(Bk,0.34,w=1.8,top=0.35,n=2)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m two-story, high gable total 9.4m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
