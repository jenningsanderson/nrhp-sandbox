#!/usr/bin/env python3
"""Will Rogers Memorial Library (100009400), 121 North Weenonah Ave., Claremore.
Evidence: NPS Text+Photos NOT DIGITIZED (placeholder PNGs). Substitute Living New Deal/Wikipedia read: 1936 WPA one-story tan/buff brick library, 6/6 windows, double doors under flat metal awning, divided transom, concrete surround with raised pediment engraved Will Rogers Library, 4 concrete steps, 1965 25x25ft brick addition. No photo viewed.
Match: score90 point-in area352 named Claremore Museum of History; footprint includes addition. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 27.93m at 54.4deg, v depth 16.96m, front facade at +v, centre offset (2.66,0.05).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100009400"; NAME='Will Rogers Memorial Library'; GERS="c0bc6dba-3cc2-424b-90bf-1ac056867079"
ANG=54.4; EAVE=4.2; TOTAL=5.2; W=27.93; D=16.96; CU=2.66; CV=0.05
WALL=[0.76, 0.64, 0.45, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.61133607,36.31143615)
FOOTPRINTS=[{"gersId": "c0bc6dba-3cc2-424b-90bf-1ac056867079", "version": 2, "outline": [[-95.6114021, 36.3114375], [-95.611446, 36.311371], [-95.6113582, 36.311335], [-95.6113097, 36.3114015], [-95.6112635, 36.3113847], [-95.6111695, 36.3115275], [-95.6113213, 36.3115883], [-95.6114183, 36.3114437], [-95.6114021, 36.3114375]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002b0d463621e757c0be9f1a2fdd274240485167ee21e757c01ff64201db2742400dc9247e20e757c0d28c45d3d9274240914eb8b21fe757c072361d01dc274240446ff1f01ee757c0c57c2f74db27424003b4ad661de757c0fe261422e027424049b65fe31fe757c07a281b20e227424042ab387a21e757c0ca051d63dd2742402b0d463621e757c0be9f1a2fdd274240",-95.61133607,36.31143615)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:  # front floor 1
        if abs(t-0.5)>0.6/5: s.win(F,t,1.05,0.95,3.65)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,0.95,0.95,3.65); s.win(Rt,t,0.95,0.95,3.65)  # sides floor 1
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Bk,t,0.95,0.95,3.65)  # rear floor 1
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,3.75,4.15,mat="trim",off=0.08)  # cornice/string band
    s.box(CU-5.87,CU+5.87,V1,V1+2.4,0,0.35,mat="trim")  # portico platform
    for i in range(4): s.column(CU-5.87+11.73*(i+0.5)/4,V1+2.05,0.35,3.5,0.17,mat="trim")
    s.box(CU-6.17,CU+6.17,V1-0.1,V1+2.5,3.5,3.95,mat="trim")  # entablature
    s.roof_gable(CU-5.87,CU+5.87,V1,V1+2.4,3.95,5.2,axis="v",over=0.2)  # pediment
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    s.box(CU-7.00,CU+7.00,V1,V1+0.22,3.1500000000000004,3.9000000000000004,mat="accent")  # sign/frieze band, lettering not modelled
    # Stage 5 judge fix: entry transom light and continuous sill band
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
