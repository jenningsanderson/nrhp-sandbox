#!/usr/bin/env python3
"""Tiffany House (16000375), 5505 N. Brookline Ave., Oklahoma City.
Evidence: Tiffany House: 12-story rectangular apartment, painted poured concrete, broad balconies each floor on east/west principal elevations, flat roof central elevator penthouse, projecting centre east entrance, taller glazed ground floor, 62x153ft, 151ft high, three balconies/floor separated by narrow window banks. Nomination photos in text.
MATCH: chosen GERS b19a5aac-984f-4401-8a56-a0c64bda6cc7 v2, score 90.0, dist 0.0m, area 741m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 81.4 over next candidate. awaiting judge
Frame: u axis 89.7deg from east, model 40.2x18.4m centred (0.0,0.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000375"; NAME='Tiffany House'; GERS="b19a5aac-984f-4401-8a56-a0c64bda6cc7"
ANG=89.69; EAVE=44.0; TOTAL=46.0; W=40.18; D=18.45; CU=0.00; CV=0.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.82, 0.8, 0.76, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.35, 0.45, 0.5, 1]; TEXTURE="concrete"
ANCHOR=(-97.56838998,35.52608668)
FOOTPRINTS=[{'gersId': 'b19a5aac-984f-4401-8a56-a0c64bda6cc7', 'version': 2, 'outline': [[-97.568287, 35.526268], [-97.5684906, 35.5262688], [-97.5684929, 35.5259054], [-97.5682894, 35.5259045], [-97.568287, 35.526268]]}]
OUTLINE_UV=[[20.09, -9.22], [20.08, 9.23], [-20.09, 9.22], [-20.09, -9.22]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007cef6fd05e6458c03677f4bf5cc3414057c56526626458c0dc73aac65cc3414086600b30626458c018e53ede50c3414076ea80da5e6458c0dd28b2d650c341407cef6fd05e6458c03677f4bf5cc34140",-97.56838998,35.52608668)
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
    for f in range(11):
     lv=4.6+f*3.55
     bays(s,F,9,1.5,lv,lv+2.2); bays(s,Bk,9,1.5,lv,lv+2.2)
    bays(s,F,8,2.4,0.5,4.0); bays(s,Bk,8,2.4,0.5,4.0); bays(s,Lf,3,1.4,6,40); bays(s,Rt,3,1.4,6,40)
    s.win(F,0.5,2.4,0.1,3.8,'door')
    # STAGE3
    for f in range(11):
     lv=4.4+f*3.55
     for cu in (CU-13,CU,CU+13):
      s.box(cu-4.6,cu+4.6,V1,V1+1.5,lv,lv+0.35,mat='trim'); s.rail(((cu-4.6,V1+1.45),(cu+4.6,V1+1.45)),lv+0.35,lv+1.35,n=10)
      s.box(cu-4.6,cu+4.6,V0-1.5,V0,lv,lv+0.35,mat='trim'); s.rail(((cu+4.6,V0-1.45),(cu-4.6,V0-1.45)),lv+0.35,lv+1.35,n=10)
    s.box(CU-4,CU+4,CV-3,CV+3,EAVE,46.0,mat='wall'); s.box(CU-2.5,CU+2.5,V1,V1+2.2,0,4.4,mat='trim')
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
