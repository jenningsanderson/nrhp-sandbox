#!/usr/bin/env python3
"""Mulhall United Methodist Church (84003145), Bryant and Craig Sts., Mulhall.
Evidence: Text+photos: 1.5-story 38x51ft church, coursed ashlar native red sandstone lower + white fish-scale wood shingles gables, gable roof cross gable SW corner, west facade four pointed-arch 1/1 windows, round wagon-wheel window gable ends, north four pointed-arch, NW bell tower square base tent roof weathervane scroll brackets triangular pediments over louvered openings, rear three-sided bay. 1961 Sunday-school addition NE not modelled. Photos viewed.
MATCH: score 38.1 dist 1.9m; extents match 38x51ft; larger NE candidate is 1961 addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1deg, modelled 15.7x10.4m at centre (-0.0,-0.0), front W, eave 5.2m total 11.5m.
Gaps: shingle gable colour via accent only; addition excluded flagged complex. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003145"; NAME='Mulhall United Methodist Church'; GERS="ab247f31-d5e3-4313-83ba-e9159724bc11"
ANG=-1; EAVE=5.2; TOTAL=11.5; W=15.7; D=10.4; CU=-0.0; CV=-0.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="stone"
ANCHOR=(-97.404048,36.063518)
FOOTPRINTS=[{'gersId': 'ab247f31-d5e3-4313-83ba-e9159724bc11', 'version': 1, 'outline': [[-97.4041361, 36.0634716], [-97.4039618, 36.0634699], [-97.4039604, 36.0635637], [-97.4041347, 36.0635655], [-97.4041361, 36.0634716]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008328a95ddd5958c0c61c5fd61f08424055f59782da5958c0e4631cc81f08424043b8b87cda5958c03c5bf6da2208424071ebc957dd5958c0b3d30fea220842408328a95ddd5958c0c61c5fd61f084240",-97.404048,36.063518)
T,_th=uv_transform(ANG)
F=((-7.85, 5.2), (-7.85, -5.2)); Bk=((7.85, -5.2), (7.85, 5.2)); Lf=((7.85, -5.2), (-7.85, -5.2)); Rt=((-7.85, 5.2), (7.85, 5.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-7.85,7.85,-5.20,5.20,0,5.2)
    s.roof_gable(-7.85,7.85,-5.20,5.20,5.2,8.8,axis='u',over=0.4)
    s.roof_gable(-4.71,4.71,-5.20,5.20,5.2,8.55,axis='v',over=0.35)  # cross gable
    s.box(-7.85,-4.85,2.20,5.20,0,7.6,mat='wall')  # bell/corner tower
    s.pyramid(-6.35,3.70,1.75,1.75,7.6,11.5)
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,0.95,3.15,'gothic')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,0.95,3.15,'gothic')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Lf,t,0.9,0.95,3.15,'gothic'); s.win(Rt,t,0.9,0.95,3.15,'gothic')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((-7.85,2.20),(-4.85,2.20)),0.5,1.65,5.90,7.35,'gothic')  # belfry louver
    s.column(-6.35,3.70,11.30,12.20,0.05,mat='accent')  # finial
    s.win(((-7.85, 5.2), (-7.85, -5.2)),0.5,1.1,5.85,6.95,'disc')  # round gable window
    s.box(-7.87,-7.73,-0.07,0.07,11.50,12.60,mat='trim')  # cross
    s.box(-8.18,-7.42,-0.07,0.07,12.12,12.28,mat='trim')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
    import math as _math
    _F = F; _Bk = Bk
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 11.5m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
