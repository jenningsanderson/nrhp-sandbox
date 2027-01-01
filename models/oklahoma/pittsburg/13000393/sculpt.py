#!/usr/bin/env python3
"""International Temple, Supreme Assembly, Order of the Rainbow for Girls (13000393), 315 E. Carl Albert Pkwy., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1950-51 buff-brick International Temple, flat roof, brick foundation, three-story center section with matching two-story side wings, prominent half-circular bowed end wings with seven-part fenestration, ribbon/awning windows, stone copings/sills, red granite columns, green marble panels, glazed double entrance with transom, front patio/stairs; Photos PDF 1 page viewed + Section 7.
MATCH: exact-name candidate e0f6b100 score 25.0 name-sim 1.00 area 775.7, dist 185.9m because NRHP point is ~212m north of building; address 315 E Carl Albert + flanked west by Federal Building (00000242) converges. Nearest small/school candidates rejected. identity_held for point offset only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 67.9deg from east; model rect u[-13.76,25.68] v[-14.96,11.94] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000393"; NAME='International Temple, Supreme Assembly, Order of the Rainbow for Girls'; GERS="e0f6b100-89ef-440b-ad0b-c98c6d7df049"
ANG=67.94; EAVE=10.5; TOTAL=11.2
U0,U1,V0,V1=-13.76,25.68,-14.96,11.94
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.32, 0.32, 0.33, 1]; ACCENT=[0.45, 0.2, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-95.76481565,34.93246782)
FOOTPRINTS=[
 {'gersId': 'e0f6b100-89ef-440b-ad0b-c98c6d7df049', 'version': 3, 'outline': [[-95.7647274, 34.9323255], [-95.7647005, 34.932342], [-95.7646536, 34.9324629], [-95.7647086, 34.9324728], [-95.7646201, 34.9326531], [-95.764836, 34.9327048], [-95.7648588, 34.9326674], [-95.7648373, 34.9326586], [-95.7649044, 34.9325223], [-95.7649232, 34.93253], [-95.7649755, 34.9324134], [-95.7649755, 34.932387], [-95.7649446, 34.9323771], [-95.7649044, 34.9324024], [-95.7647703, 34.9323727], [-95.7647757, 34.9323398], [-95.7647502, 34.9323211], [-95.7647274, 34.9323255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000ba56314bf1f057c009dd25715677414008af5ddaf0f057c0f7578ffb567741403231a715f0f057c0dd1dbef15a77414014fe56fcf0f057c06c34ca445b77414050d72489eff057c0ab81412d617741406cb3b112f3f057c03f69f2de62774140b3035372f3f057c0ce8536a561774140b3902518f3f057c0a5aa645b6177414042a49531f4f057c036a506e45c774140e8fc6f80f4f057c0fa449e245d77414071afcc5bf5f057c014ad81525977414071afcc5bf5f057c0971b0c75587741401e1032daf4f057c0080500225877414042a49531f4f057c0205b3bf658774140efdc20fff1f057c0741717fd57774140a211c715f2f057c02de11ae95677414001a7d2aaf1f057c075ef3c4c56774140ba56314bf1f057c009dd257156774140",-95.76481565,34.93246782)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+8,U1-8,V0,V1,0,EAVE); s.walls(U0,U0+9,V0+2,V1-2,0,7.0); s.walls(U1-9,U1,V0+2,V1-2,0,7.0); s.box(U0,U1,V0,V1,7.0,7.3,mat='roof'); s.box(U0+8,U1-8,V0,V1,EAVE,EAVE+0.4,mat='roof'); s.cyl(U0+3,(V0+V1)/2,5.5,0,7.0); s.cyl(U1-3,(V0+V1)/2,5.5,0,7.0)
    [s.win(F,t,2.2,h,h+1.6) for t in (0.15,0.3,0.45,0.6,0.75,0.9) for h in (1.2,4.6,8.0)]; s.win(F,0.5,3.2,0.2,3.4,'door'); [s.win(Bk,t,2.0,h,h+1.6) for t in (0.2,0.4,0.6,0.8) for h in (1.2,4.6)]
    [s.column(U0+(U1-U0)*t,V1+0.5,0,3.8,0.28,mat='accent') for t in (0.42,0.5,0.58)]; s.band(U0+8,U1-8,V0,V1,10.1,10.5,mat='trim',off=0.09); s.steps(F,0.5,w=8,top=0.8,n=4)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; entry transom light and continuous sill band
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.2m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
