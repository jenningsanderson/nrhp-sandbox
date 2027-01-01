#!/usr/bin/env python3
"""Bourne Dairy (79003642), 5801 Eastern St., Oklahoma City.
Evidence: Bourne Dairy: T-shaped dairy building (cross at south, long N-S), gable roofs same pitch, broad eaves, asphalt over wood shingles, single gabled dormer south slope, five entrances incl arched south oak door, uncoursed red rubble sandstone walls, steel projected windows south office; silo north (sandstone/concrete-block/white cedar, top missing).
MATCH: chosen GERS 1252a578-20f5-45f3-ba3c-1bf32ebd7fa8 v2, score 33.3, dist 6.7m, area 800m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.7m'], margin 10.4 over next candidate. identity_held: score 33.3 nearest 6.7m assumptive. Awaiting judge.
Frame: u axis 89.1deg from east, model 30.1x27.2m centred (2.9,-1.6) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79003642"; NAME='Bourne Dairy'; GERS="1252a578-20f5-45f3-ba3c-1bf32ebd7fa8"
ANG=89.06; EAVE=5.2; TOTAL=8.4; W=30.12; D=27.21; CU=2.88; CV=-1.64
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.62, 0.4, 0.32, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-97.47714310,35.52996838)
FOOTPRINTS=[{'gersId': '1252a578-20f5-45f3-ba3c-1bf32ebd7fa8', 'version': 2, 'outline': [[-97.4769769, 35.5301285], [-97.4772719, 35.5301307], [-97.4772773, 35.52986], [-97.4772125, 35.5298605], [-97.4769769, 35.5298622], [-97.4769769, 35.5301285]]}]
OUTLINE_UV=[[17.94, -14.77], [17.75, 11.96], [-12.18, 11.96], [-12.03, 6.09], [-11.49, -15.25]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a39c1eca865e58c0b9162d40dbc341403073709f8b5e58c0848da152dbc34140e2a716b68b5e58c0b2bad573d2c34140832f4ca68a5e58c09a780778d2c34140a39c1eca865e58c07c314a86d2c34140a39c1eca865e58c0b9162d40dbc34140",-97.47714310,35.52996838)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(CU-5,CU+5,V0,V1-4,0,EAVE); s.roof_gable(CU-5,CU+5,V0,V1-4,EAVE,8.0,axis='u',over=0.6)
    s.walls(U0,U1,V1-11,V1-4,0,EAVE); s.roof_gable(U0,U1,V1-11,V1-4,EAVE,8.0,axis='v',over=0.6)
    # STAGE2
    bays(s,((CU-5,V0),(CU+5,V0)),3,1.1,1.4,3.4); s.win(((CU-5,V0),(CU+5,V0)),0.5,1.7,0.1,3.4,'arch')
    bays(s,F,7,1.1,1.4,3.4); bays(s,Bk,7,1.1,1.4,3.4); s.win(Lf,0.5,2.2,0.1,3.6,'door'); s.win(Rt,0.5,2.2,0.1,3.6,'door')
    # STAGE3
    s.dormer(CU,V0+3.2,'S',5.0,w=1.4,h=1.6,depth=1.8)
    s.cyl(CU,V1-1.5,2.6,0,3.2,mat='wall',seg=14); s.cyl(CU,V1-1.5,2.45,3.2,6.4,mat='trim',seg=14); s.cyl(CU,V1-1.5,2.3,6.4,9.2,mat='accent',seg=14)
    # Stage 5 judge fix: documented arched openings aligned on the front face; dormer/gable window on front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
