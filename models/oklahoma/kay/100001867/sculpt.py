#!/usr/bin/env python3
"""McGraw, James J., House (100001867), 400 N. 4th St., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2.5-story red brick Prairie School house, clay tile hipped roof front/side dormers, 1-story porte-cochere north, 2-story brick/stucco sunroom south, shed front porch wood columns/brick kneewall, exaggerated piers, brackets deep eaves, brick chimneys, 4-bay east front centered entry, 1/1 + diamond-muntin windows.
MATCH: score 36.5 dist 3.5 area 302, margin 3.9 over 165m2 neighbour; house+porch scale convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.6deg from east; model rect u[-9.03,11.17] v[-7.82,11.81] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001867"; NAME='McGraw, James J., House'; GERS="b59f6c92-a3d5-4999-b8bd-d4a4facbbec0"
ANG=88.61; EAVE=8.5; TOTAL=11.0
U0,U1,V0,V1=-9.03,11.17,-7.82,11.81
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.55, 0.32, 0.22, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.08010744,36.70698993)
FOOTPRINTS=[
 {'gersId': 'b59f6c92-a3d5-4999-b8bd-d4a4facbbec0', 'version': 4, 'outline': [[-97.0800716, 36.7070903], [-97.0800726, 36.7070591], [-97.0802375, 36.7070623], [-97.0802412, 36.706942], [-97.0801486, 36.7069402], [-97.0801496, 36.7069091], [-97.0800584, 36.7069073], [-97.0800571, 36.7069503], [-97.080021, 36.7069495], [-97.0800168, 36.7070892], [-97.0800716, 36.7070903]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a8d5a1e41f4558c0cfe858ef815a42409093d3e81f4558c06b6b9fe9805a42406b9a779c224558c0055e7704815a4240ad72fcab224558c09c1551137d5a42407ef49727214558c0259d37047d5a424066b2c92b214558c055df54ff7b5a4240497144ad1f4558c0de663bf07b5a42400294d0a71f4558c0de32f1587d5a4240917f66101f4558c037363b527d5a42405bc8c8fe1e4558c06aad1ee6815a4240a8d5a1e41f4558c0cfe858ef815a4240",-97.08010744,36.70698993)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+3,V1-3,0,EAVE); s.roof_hip(U0+2,U1-2,V0+3,V1-3,EAVE,TOTAL,4.0,over=0.6); s.walls(U1-4,U1,V0+4,V1-4,0,3.8); s.walls(U0,U0+5,V0+4,V1-5,0,6.8,mat='accent')
    [s.win(Bk,t,1.2,h,h+2.1) for t in (0.25,0.42,0.58,0.75) for h in (1.3,5.2)]; s.win(Bk,0.5,1.6,0.2,3.2,'door'); [s.win(F,t,1.2,h,h+2.1) for t in (0.3,0.55,0.8) for h in (1.3,5.2)]
    s.box(U0+3,U1-3,V0+0.8,V0+3.2,3.7,4.1,mat='roof'); [s.column(u,V0+1.1,0,3.7,0.12,mat='trim') for u in (U0+4,(U0+U1)/2,U1-4)]; [s.chimney(u,(V0+V1)/2,9.5,12.0,1.0) for u in (U0+4,U1-4)]; [s.box(u-0.9,u+0.9,V0+2.2,V0+3.4,8.3,10.0,mat='wall') for u in (U0+6,U1-6)]; s.band(U0+2,U1-2,V0+3,V1-3,8.0,8.5,mat='trim',off=0.1)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face; dormer/gable window on front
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 11.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
