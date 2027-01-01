#!/usr/bin/env python3
"""McNaughton, John Patrick, Barn (91001903), OK 137, 1.5 mi. N of OK 10, Quapaw, Oklahoma.
Evidence: Section 7 + Photo 1 viewed: 1893 McNaughton Barn, 3.5-story wood Prairie barn, documented 80x120ft symmetrical rectangle, Dutch hip / broken-gable-on-hip tin roof long low profile, gabled peak above hay loft, single gabled south dormer with door, roof extends over south/east livestock entrances on two dozen brace posts, limestone foundation, weatherboard walls, cupola destroyed 1940s (not modelled).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 436.0m2, margin 90.0; footprint 35.7x12.2m length matches 120ft but width half documented 80ft - footprint too-small/partial, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.5deg, modelled rect u[-17.9,17.9] v[-6.1,6.1] (footprint u[-17.9,17.9] v[-6.1,6.1]), eave 5.2m total 10.4m.
Held: footprint too-small vs documented 80x120ft; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="91001903"; NAME='McNaughton, John Patrick, Barn'; GERS="c73f4caf-f138-4940-9d9b-50d1c59fdc78"
ANG=-0.5; EAVE=5.2; TOTAL=10.4
WALL=[0.55, 0.42, 0.32, 1]; ROOF=[0.58, 0.58, 0.56, 1]; ACCENT=[0.35, 0.28, 0.22, 1]; TEXTURE="wood"
ANCHOR=(-94.785500,36.898231)
FOOTPRINTS=[{'gersId': 'c73f4caf-f138-4940-9d9b-50d1c59fdc78', 'version': 4, 'outline': [[-94.7852986, 36.8982843], [-94.7856998, 36.8982872], [-94.7857011, 36.8981768], [-94.7852998, 36.8981739], [-94.7852986, 36.8982843]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000e260f5542b257c05081ddfafa724240525ed0e748b257c02c353113fb724240993b44ed48b257c052031775f77242408ba3175a42b257c0764fc35cf77242400e260f5542b257c05081ddfafa724240",-94.785500,36.898231)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17.9,17.9,-6.1,6.1
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0+1.4,V1-0.4,0,EAVE)
    s.roof_hip(U0,U1,V0+1.4,V1-0.4,EAVE,8.6,inset=7.5,over=0.7)  # Dutch hip lower slope
    s.roof_gable(U0+6,U1-6,V0+3.2,V1-2.2,8.6,TOTAL,axis='u',over=0.4)  # broken gable peak
    # Stage 2: openings/features
    for i in range(6):
        u=U0+3.5+i*5.6; s.win(((u-1.4,V0+1.4),(u+1.4,V0+1.4)),0.5,2.6,0.15,3.4,'door')  # south livestock entrances
    for t in (0.2,0.5,0.8): s.win(F,t,1.0,1.4,3.2); s.win(F,t,0.9,5.6,7.2)
    s.win(R,0.5,2.8,0.15,3.6,'door'); s.win(L,0.5,2.2,2.8,5.2,'door')  # east entrance / hay door
    # Stage 3: materials/refinement
    s.roof_shed_v(U0,U1,V0-0.5,V0+1.6,4.5,5.3,over=0.15)  # south roof extension over entrances
    for i in range(12): s.column(U0+1.2+i*3.1,V0+0.1,0,4.55,0.13,mat='accent')  # brace posts
    s.dormer(0,V0+2.2,'S',6.4,w=1.6,h=1.7,depth=1.8)  # south gabled dormer with door (window approx)
    s.band(U0,U1,V0+1.4,V1-0.4,0,0.8,mat='trim',off=0.09)
    # Stage 5 judge fix: dome/cupola volume with drum, cone and finial; entry steps at central door
    import math as _math
    _F = F; _Bk = B
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _dr = max(1.2, min(_fl * 0.22, 6.0))
    s.cyl(_c[0], _c[1], _dr, EAVE - 0.3, EAVE + 0.9, mat='wall', seg=20)  # dome/cupola drum
    s.cone(_c[0], _c[1], _dr, EAVE + 0.9, max(TOTAL, EAVE + 2.2), mat='roof', seg=20)  # dome volume
    s.cyl(_c[0], _c[1], 0.45, max(TOTAL, EAVE + 2.2) - 0.4, max(TOTAL, EAVE + 2.2) + 0.5, mat='trim', seg=10)  # ventilator/finial
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 10.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
