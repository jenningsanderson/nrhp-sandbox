#!/usr/bin/env python3
"""OKLA Theater (03000513), 18 E. Choctaw, McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1931 three-story concrete/steel Art Deco theater, painted brick facade, barrel-vault roof, 50ft11in wide x 110ft4in deep, three-bay upper facade with vertical stepped Deco piers, recessed lobby, second-generation marquee with OKLA lettering (lettering not modelled), small square upper windows; photos 1-2 facade.
MATCH: nearest 15.0m score 25.0 area 161.5, width 14.8m matches 50ft11in facade width; depth truncated by ML footprint (11.7m vs 33.6m nomination) - identity_held, footprintProblem too-small expected. Next candidate east rejected as neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.5deg from east; model rect u[-6.15,8.63] v[-6.8,4.86] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000513"; NAME='OKLA Theater'; GERS="d170b42a-14f8-43f0-9137-9adcc4d990fd"
ANG=-1.50; EAVE=11.5; TOTAL=13.0
U0,U1,V0,V1=-6.15,8.63,-6.8,4.86
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.35, 0.45, 1]; TEXTURE="stucco"
ANCHOR=(-95.77947333,34.94056477)
FOOTPRINTS=[
 {'gersId': 'd170b42a-14f8-43f0-9137-9adcc4d990fd', 'version': 4, 'outline': [[-95.7793774, 34.9406066], [-95.779499, 34.9406093], [-95.7794999, 34.940583], [-95.7795401, 34.9405838], [-95.7795427, 34.9405047], [-95.7793809, 34.9405012], [-95.7793774, 34.9406066]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000750fbf51e1f157c06db30ccc65784140f110c64fe3f157c01fe8b2e2657841400f6f8c53e3f157c03716140665784140ebda28fce3f157c0de12ca0c6578414079951007e4f157c0fd1d40756278414022286d60e1f157c0a4ece35762784140750fbf51e1f157c06db30ccc65784140",-95.77947333,34.94056477)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.2)
    s.win(F,0.5,6.0,0.2,3.4,'door'); [s.win(F,t,1.0,0.6,3.2) for t in (0.12,0.88)]; [s.win(F,t,0.7,8.6,9.4) for t in (0.3,0.7)]
    s.box(U0+1,U1-1,V1,V1+1.6,3.5,4.3,mat='accent'); s.box(U0+2,U1-2,V1+0.2,V1+0.7,4.3,5.4,mat='trim'); [s.box(u-0.35,u+0.35,V1-0.1,V1+0.25,4.3,12.2,mat='trim') for u in (U0+2.5,(U0+U1)/2,U1-2.5)]; s.box(U0+4,U1-4,V1-0.1,V1+0.3,11.5,12.6,mat='wall')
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 13.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
