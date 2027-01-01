#!/usr/bin/env python3
"""Kaiser's Ice Cream Parlour (78002246), 1039 N. Walker Ave., Oklahoma City.
Evidence: 1919 Kaiser's Ice Cream Parlour, modest one-story brick, generous glass walls north+east facing 10th/Walker, stained glass above windows, roll-down canvas awnings, KAISERS signage, factory west half. Photo viewed: corner storefront, awnings, sign band.
MATCH: chosen GERS b4ec26c0-7d89-40e1-9d94-70cf307b0de0 v1, score 43.7, dist 9.1m, area 333m2, sources ['OpenStreetMap'], evidence ['dist 9.1m', "name-sim 0.51 'Kaisers Grateful Bean'"], margin 15.8 over next candidate. awaiting judge; name-sim 'Kaisers Grateful Bean'
Frame: u axis 0.0deg from east, model 40.2x8.5m centred (-0.1,0.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002246"; NAME="Kaiser's Ice Cream Parlour"; GERS="b4ec26c0-7d89-40e1-9d94-70cf307b0de0"
ANG=0.03; EAVE=4.8; TOTAL=5.6; W=40.19; D=8.47; CU=-0.09; CV=0.07
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-97.52164532,35.47864080)
FOOTPRINTS=[{'gersId': 'b4ec26c0-7d89-40e1-9d94-70cf307b0de0', 'version': 1, 'outline': [[-97.5214247, 35.4786032], [-97.5214247, 35.4786774], [-97.5218639, 35.4786796], [-97.521868, 35.478603], [-97.5214247, 35.4786032]]}]
OUTLINE_UV=[[20.0, -4.17], [20.0, 4.03], [-19.81, 4.3], [-20.19, -4.17]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e774b4055f6158c067e1a1de42bd4140e774b4055f6158c0cb2a114d45bd4140a2ddd737666158c095a1855f45bd41400d350a49666158c03d62f4dc42bd4140e774b4055f6158c067e1a1de42bd4140",-97.52164532,35.47864080)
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
    bays(s,F,9,2.6,0.7,3.9); bays(s,Rt,2,2.4,0.7,3.9); bays(s,Bk,7,1.4,1.2,3.4); bays(s,Lf,2,1.4,1.2,3.4)
    s.win(Rt,0.5,1.8,0.1,3.6,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,4.15,4.85,mat='accent',off=0.1)
    s.box(CU+2,U1,V1,V1+1.5,3.55,3.75,mat='accent'); s.box(U1,U1+1.5,CV-3,CV+3,3.55,3.75,mat='accent')  # awnings
    for i in range(6): s.win(F,0.58+i*0.075,1.7,3.95,4.7,'arch')  # stained-glass transoms east portion
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
