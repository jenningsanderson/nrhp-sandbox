#!/usr/bin/env python3
"""Medical Arts Building (16000849), 100 Park Ave., Oklahoma City.
Evidence: 1924-25 twelve-story stone Medical Arts Building (100 Park Ave), three-part vertical block, east+north visible elevations, temple-front entry centre east, two-story pilasters with Corinthian capitals dividing lower floors, 1/1 metal windows, 1965 modernization of lower block/windows. Nomination photos in text.
MATCH: chosen GERS 98b541ea-6379-4f8c-971d-3b9277f388f2 v1, score 130.0, dist 0.0m, area 1021m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', 'road-name in building name', 'house-number in building name'], margin 87.8 over next candidate. awaiting judge
Frame: u axis -2.4deg from east, model 41.1x25.3m centred (-1.4,0.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000849"; NAME='Medical Arts Building'; GERS="98b541ea-6379-4f8c-971d-3b9277f388f2"
ANG=-2.40; EAVE=38.0; TOTAL=39.2; W=41.12; D=25.34; CU=-1.42; CV=0.08
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.32, 0.34, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51484533,35.46854062)
FOOTPRINTS=[{'gersId': '98b541ea-6379-4f8c-971d-3b9277f388f2', 'version': 1, 'outline': [[-97.5149819, 35.4686557], [-97.5150819, 35.4686582], [-97.5150934, 35.4684352], [-97.5146404, 35.4684196], [-97.5146399, 35.4684262], [-97.5146345, 35.4686488], [-97.5149819, 35.4686557]]}]
OUTLINE_UV=[[-12.9, 12.19], [-21.97, 12.09], [-21.98, -12.59], [19.12, -12.59], [19.14, -11.86], [18.6, 12.75]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000ba2a476f56058c0c04af4e8fcbb4140bdd0121af76058c04900edfdfcbb4140abd84e4af76058c0ca2544aff5bb4140d3cc49deef6058c01767672cf5bb4140dfed30dcef6058c077cbc463f5bb41402cb98ac5ef6058c0a2a712affcbb41400ba2a476f56058c0c04af4e8fcbb4140",-97.51484533,35.46854062)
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
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    for f in range(10):
     lv=7.2+f*3.0; bays(s,Rt,6,1.5,lv,lv+1.9); bays(s,F,9,1.5,lv,lv+1.9); bays(s,Bk,9,1.5,lv,lv+1.9); bays(s,Lf,6,1.5,lv,lv+1.9)
    bays(s,Rt,6,1.9,1.0,5.6,'arch'); bays(s,F,9,1.9,1.0,5.6,'arch'); s.win(Rt,0.5,2.6,0.1,5.2,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,6.4,7.2,mat='trim',off=0.12); s.band(U0,U1,V0,V1,36.8,38.0,mat='trim',off=0.14)
    for i in range(7): s.column(U1+0.35,V0+1.5+i*(D-3)/6,0,6.4,0.32)
    s.box(U1,U1+1.0,CV-3.4,CV+3.4,6.0,6.7,mat='trim')
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
