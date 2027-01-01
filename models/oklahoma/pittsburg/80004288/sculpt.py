#!/usr/bin/env python3
"""McAlester DX (80004288), 5th St. and Carl Albert Pkwy., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. McAlester DX service station: Art Deco low horizontal wood/brick building with pale green glass-tile overlay, banded frieze with lettering (not modelled), rounded/angled glass corner, canopy over pumps (photo), striking clear glass-tile tower once neon-lit topped by red revolving Pegasus (modelled as red finial form, not literal sculpture).
MATCH: nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 71.5deg from east; model rect u[-13.56,13.56] v[-7.63,7.62] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80004288"; NAME='McAlester DX'; GERS="ced549ec-8c29-471d-93ea-71b3f191cc0a"
ANG=71.54; EAVE=4.2; TOTAL=8.5
U0,U1,V0,V1=-13.56,13.56,-7.63,7.62
WALL=[0.62, 0.78, 0.7, 1]; ROOF=[0.35, 0.36, 0.36, 1]; ACCENT=[0.75, 0.2, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-95.76444390,34.93229553)
FOOTPRINTS=[
 {'gersId': 'ced549ec-8c29-471d-93ea-71b3f191cc0a', 'version': 1, 'outline': [[-95.7645702, 34.932201], [-95.7644115, 34.9321579], [-95.7643176, 34.93239], [-95.7644763, 34.9324332], [-95.7645702, 34.932201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c11fd9b7eef057c03526c45c52774140ec4b361eecf057c0a19a37f35077414076f05d94eaf057c0088f368e587741404bc4002eedf057c031da99f859774140c11fd9b7eef057c03526c45c52774140",-95.76444390,34.93229553)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+5,U1,V0,V1,0,EAVE); s.box(U0+5,U1,V0,V1,EAVE,EAVE+0.35,mat='roof'); s.box(U0-1,U0+8,V0-1,V1+1,4.6,5.0,mat='trim')
    [s.win(F,t,2.4,0.6,3.4) for t in (0.45,0.65,0.85)]; s.win(F,0.3,1.4,0.2,3.2,'door'); [s.win(Rt,t,2.0,0.6,3.4) for t in (0.3,0.7)]
    [s.column(u,v,0,4.6,0.14,mat='trim') for u,v in ((U0,V0),(U0,V1),(U0+7,V0),(U0+7,V1))]; s.walls((U0+U1)/2-1.2,(U0+U1)/2+1.2,(V0+V1)/2-1.2,(V0+V1)/2+1.2,4.2,7.2,mat='accent'); s.box((U0+U1)/2-1.4,(U0+U1)/2+1.4,(V0+V1)/2-0.35,(V0+V1)/2+0.35,7.2,8.5,mat='accent'); s.band(U0+5,U1,V0,V1,3.7,4.2,mat='trim',off=0.08)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band and awning brackets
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.brackets(_F, min(2.95, EAVE - 0.5), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 8.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
