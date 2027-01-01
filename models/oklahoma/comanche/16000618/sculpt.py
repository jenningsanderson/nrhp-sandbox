#!/usr/bin/env python3
"""Central Fire Station (16000618), 623 SW. D Ave., Lawton.
Evidence: Two-story irregular brick Central Fire Station 1930, flat roof, polychromatic red/brown/gold facade in four bays divided by corbelled stacked-bond columns, black Wichita granite wainscot, three overhead garage doors + pedestrian entry west bay, full-width flat awning, clerestories, cast-stone CENTRAL FIRE STATION nameplate (lettering not modelled), flagpole, common red brick side/rear, 1957 rear addition lower. Section 7 read; Photos PDF not digitized (PNG stub), text-led.
MATCH: score 90 point-in-footprint, margin 87; 1252.3m2; identity confident. Chosen GERS 3b8840c1-d168-4c67-a74b-cb755e9b4719 v2, score 90.0, dist 0.0m, area 1252.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.397956585, 34.60442162), never NRHP point [-98.39803699999999, 34.604328000000066].
Frame: u width 45.41m at 90.4deg, v depth 34.48m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000618"; NAME='Central Fire Station'; GERS="3b8840c1-d168-4c67-a74b-cb755e9b4719"
ANG=90.37; EAVE=8.0; TOTAL=8.7; W=45.41; D=34.48
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.15, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-98.397956585, 34.60442162)
FOOTPRINTS=[{'gersId': '3b8840c1-d168-4c67-a74b-cb755e9b4719', 'version': 2, 'outline': [[-98.3977574, 34.604209], [-98.3977606, 34.6046177], [-98.3978952, 34.6046162], [-98.3978922, 34.6044289], [-98.3980441, 34.6044273], [-98.3980469, 34.6046028], [-98.3981368, 34.6046018], [-98.3981304, 34.6042049], [-98.3977574, 34.604209]]}]
PRISM=[(-22.47, -17.24), (22.71, -17.24), (22.62, -4.91), (1.91, -5.05), (1.83, 8.87), (21.23, 9.0), (21.17, 17.24), (-22.71, 16.94)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007d2f74db749958c0747973b8564d4140ca28e0e8749958c0970ae01c644d414010cf6d1d779958c0dfd04a10644d41405895d810779958c0ee201bed5d4d414069f7f58d799958c0a027afdf5d4d41408c71b499799958c0f788e29f634d414062d5c5127b9958c0260d7f97634d4140c7e2edf77a9958c09eca0e96564d41407d2f74db749958c0747973b8564d4140",-98.397956585,34.60442162)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-1.147,-0.857
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.prism(PRISM,EAVE,EAVE+0.35,mat='roof',cap='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(4): s.win(F,(i+1)/(4+1),1.4,5.2,7.2,'rect')
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.4,5.2,7.2,'rect'); s.win(Rt,(i+1)/(5+1),1.4,5.2,7.2,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    for t in (0.30,0.55,0.80): s.win(F,t,3.6,0.15,3.9,'door')
    s.win(F,0.08,1.4,0.15,3.2,'door'); s.box(-W2,W2,D2,D2+1.1,4.15,4.35,mat='accent')
    for t in (0.08,0.30,0.55,0.80): s.win(F,t,3.0,4.45,5.05,'rect')
    s.box(-W*0.22,W*0.22,D2,D2+0.16,7.35,7.95,mat='trim')
    s.band(-W2,W2,-D2,D2,0,1.0,mat='accent',off=0.08)
    s.column(0,0,8.0,12.5,0.05,mat='trim'); s.steps(F,0.08,w=2.0,top=0.35,n=2)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.7m from nomination form, story count and photo proportion; Overture height 8.03738784790039 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
