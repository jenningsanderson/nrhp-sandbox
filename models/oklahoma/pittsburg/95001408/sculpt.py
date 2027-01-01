#!/usr/bin/env python3
"""Aldridge Hotel (95001408), 200 E. Carl Albert Pkwy., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Aldridge Hotel 1929-30: eleven-story rectangular brick-veneered concrete, approx 135x150ft, small penthouse, one-story base, Sullivanesque, polychromatic red/dark-grey brick with white cast stone, regular window grid, HOTEL ALDRIDGE rooftop sign (photo, lettering not modelled as text), built-up concrete roof.
MATCH: score 106.7 point-in-footprint name-sim 0.67 'Aldridge Apartments' area 1499 vs nomination ~1880m2 (truncated); Overture height 21.9m below 11-story form, nomination storeys govern. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16.6deg from east; model rect u[-21.11,21.11] v[-17.81,17.81] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001408"; NAME='Aldridge Hotel'; GERS="c7fc07bb-0c6a-4911-af81-62946c81d1d0"
ANG=-16.64; EAVE=34.0; TOTAL=37.0
U0,U1,V0,V1=-21.11,21.11,-17.81,17.81
WALL=[0.52, 0.34, 0.28, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-95.76679730,34.93226160)
FOOTPRINTS=[
 {'gersId': 'c7fc07bb-0c6a-4911-af81-62946c81d1d0', 'version': 3, 'outline': [[-95.7669616, 34.9324703], [-95.7670748, 34.9321619], [-95.766633, 34.9320529], [-95.7665198, 34.9323613], [-95.7669616, 34.9324703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006c521be615f157c0e37ed12f5b7741407de5e6c017f157c0e289c5145177414033c2db8310f157c02cd269824d774140222f10a90ef157c02cc7759d577741406c521be615f157c0e37ed12f5b774140",-95.76679730,34.93226160)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof'); s.walls(U0-0.5,U1+0.5,V0-0.5,V1+0.5,0,4.5)
    [s.win(F,t,1.2,h,h+1.9) for t in (0.08,0.16,0.24,0.32,0.4,0.48,0.56,0.64,0.72,0.8,0.88,0.96) for h in (6,9,12,15,18,21,24,27,30)]; [s.win(Rt,t,1.2,h,h+1.9) for t in (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9) for h in (6,12,18,24,30)]; [s.win(Lf,t,1.2,h,h+1.9) for t in (0.1,0.3,0.5,0.7,0.9) for h in (6,12,18,24,30)]; s.win(F,0.5,4.0,0.2,4.0,'door')
    s.band(U0,U1,V0,V1,4.2,4.8,mat='trim',off=0.1); s.band(U0,U1,V0,V1,32.8,34.0,mat='trim',off=0.12); s.walls((U0+U1)/2-6,(U0+U1)/2+6,(V0+V1)/2-5,(V0+V1)/2+5,34.0,37.0); s.box((U0+U1)/2-8,(U0+U1)/2+8,V1-0.3,V1+0.3,37.0,39.5,mat='accent')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; penthouse/rooftop mass and rooftop sign band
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
    s.box(_c[0] - _fl * 0.16, _c[0] + _fl * 0.16, _c[1] - 1.6, _c[1] + 1.6, EAVE - 0.2, EAVE + 1.7, mat='wall')  # penthouse/rooftop mass
    s.seg(*_sub(0.3, 0.7), EAVE + 0.55, EAVE + 1.25, mat='accent', off=0.14)  # rooftop sign band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 34.0m/total 37.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
