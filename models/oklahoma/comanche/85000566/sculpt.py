#!/usr/bin/env python3
"""First Christian Church (85000566), 701 D Ave., Lawton.
Evidence: First Christian Church 1929 three-story Gothic Revival brick, pitched intersecting-ridge cross roof composition shingles, brick gables/parapets, compound Gothic arch main entry, twelve-section stained-glass rose window above, narrow Gothic windows, buttresses, broken parapet limestone finials/caps/sills, five two-story Gothic stained windows each sanctuary side, east side Gothic entry, one brick chimney. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, margin 73.4; 1545.8m2 incl. wings/1958 education building west; identity confident, complex flag. Chosen GERS 70405f30-919d-46d3-a7f3-cb701b4464d6 v2, score 90.0, dist 0.0m, area 1545.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39882179, 34.60442069), never NRHP point [-98.39874746299995, 34.604455880000046].
Frame: u width 54.54m at 179.9deg, v depth 39.98m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000566"; NAME='First Christian Church'; GERS="70405f30-919d-46d3-a7f3-cb701b4464d6"
ANG=179.94; EAVE=9.0; TOTAL=14.5; W=54.54; D=39.98
WALL=[0.52, 0.34, 0.28, 1]; ROOF=[0.34, 0.32, 0.34, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-98.39882179, 34.60442069)
FOOTPRINTS=[{'gersId': '70405f30-919d-46d3-a7f3-cb701b4464d6', 'version': 2, 'outline': [[-98.3988081, 34.6042294], [-98.3986383, 34.6042292], [-98.398638, 34.6044848], [-98.3985108, 34.6044847], [-98.3985107, 34.6045908], [-98.3991059, 34.6045913], [-98.399106, 34.6045141], [-98.3990459, 34.604514], [-98.3990462, 34.6042844], [-98.398808, 34.6042842], [-98.3988081, 34.6042294]]}]
PRISM=[(-0.06, 19.99), (-15.62, 19.99), (-15.61, -8.26), (-27.27, -8.26), (-27.27, -19.99), (27.27, -19.99), (27.27, -11.46), (21.76, -11.45), (21.76, 13.93), (-0.06, 13.93)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000050b86812869958c00f249463574d4140b75b374a839958c0e5a4e661574d4140583cf548839958c0ed7607c25f4d414094467133819958c058b730c15f4d4140cae60533819958c032bb383b634d4140000979f38a9958c01b796a3f634d4140cb68e4f38a9958c046bcd0b7604d41409686d0f7899958c0b1fcf9b6604d4140f5a512f9899958c0d2bdf330594d41408658fd11869958c0a93e462f594d414050b86812869958c00f249463574d4140",-98.39882179,34.60442069)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-1.218,1.159
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.5,2.0,7.6,'gothic'); s.win(Rt,(i+1)/(5+1),1.5,2.0,7.6,'gothic')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.win(F,0.5,2.4,0.3,4.6,'gothic'); s.win(F,0.5,3.2,6.0,9.2,'disc')
    s.steps(F,0.5,w=4.2,top=0.8,n=4)
    for v in (-D*0.36,-D*0.18,0,D*0.18,D*0.36):
        s.box(-W2-0.5,-W2,v-0.4,v+0.4,0,5.2,mat='wall'); s.box(W2,W2+0.5,v-0.4,v+0.4,0,5.2,mat='wall')
    for u in (-W2+0.4,W2-0.4): s.cone(u,D2,0.4,9.0,10.6,mat='trim',seg=8)
    s.column(0,D2,14.3,15.8,0.07,mat='trim'); s.chimney(W*0.25,-D*0.2,11.0,14.8,0.9)
    # Stage 5 judge fix: rose/disc window centred on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.5, 1.35, max(1.6, EAVE - 2.0), max(2.6, EAVE - 0.65), 'disc')  # rose window
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 14.5m from nomination form, story count and photo proportion; Overture height 6.981916427612305 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
