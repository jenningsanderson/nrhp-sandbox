#!/usr/bin/env python3
"""Veasey, James Alexander, House (89001006), 1802 S. Cheyenne Ave., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. James Alexander Veasey House: two-story Colonial Revival wood house imitating masonry, T-plan end gables, narrow bevelled dropsiding painted white, green shutters, pedimented recessed Adams entrance with engaged Tuscan columns + sidelights/fanlight, central front dormer, porte cochere one end, masonry chimney other end, dentil/modillion cornice; photo north elevation.
MATCH: chosen dist 17.2m area 221 house-scale over nearer 98m2 narrow fragment (garage/wing); identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.3deg from east; model rect u[-6.19,6.37] v[-9.31,9.75] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89001006"; NAME='Veasey, James Alexander, House'; GERS="eda4a102-a3ac-478c-b09e-67a0638e7d5a"
ANG=89.25; EAVE=7.5; TOTAL=10.5
U0,U1,V0,V1=-6.19,6.37,-9.31,9.75
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.25, 0.38, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-95.99011001,36.13678780)
FOOTPRINTS=[
 {'gersId': 'eda4a102-a3ac-478c-b09e-67a0638e7d5a', 'version': 2, 'outline': [[-95.9902176, 36.1368391], [-95.9902193, 36.136733], [-95.9901459, 36.1367322], [-95.9901457, 36.1367421], [-95.9900733, 36.1367414], [-95.9900734, 36.1367315], [-95.9900074, 36.1367308], [-95.9900057, 36.1368369], [-95.9900735, 36.1368376], [-95.9900734, 36.136845], [-95.9901424, 36.1368457], [-95.9901425, 36.1368383], [-95.9902176, 36.1368391]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001cfba3b95fff57c034a891f1831142408e57c5c05fff57c059a48977801142402fb1e88c5eff57c0b2a7d370801142409af1118c5eff57c041bedfc3801142402409675c5dff57c02f8100be80114240ee68d25c5dff57c0a16af46a801142401273ff475cff57c08f2d156580114240a116de405cff57c069311ddf83114240b8c83d5d5dff57c07b6efce483114240ee68d25c5dff57c081cf0f238411424082983a7e5eff57c0930cef28841142404df8a57e5eff57c08dabdbea831142401cfba3b95fff57c034a891f183114240",-95.99011001,36.13678780)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+1,U1-3,V0+1,V1-1,0,EAVE); s.roof_gable(U0+1,U1-3,V0+1,V1-1,EAVE,TOTAL,axis='u',over=0.35); s.walls(U1-4,U1,V0+2,V1-2,0,3.6)
    [s.win(F,t,1.0,h,h+1.9) for t in (0.14,0.32,0.68,0.84) for h in (1.1,4.6)]; s.win(F,0.5,1.5,0.2,3.1,'door'); s.win(F,0.5,1.1,4.6,6.5,'arch'); [s.win(Rt,t,1.0,h,h+1.9) for t in (0.3,0.6) for h in (1.1,4.6)]
    s.pyramid((U0+U1)/2-1,V1+0.1,1.8,1.0,3.5,4.5,mat='trim'); [s.dormer((U0+U1)/2-1,V1-2,'N',7.4,w=1.4,h=1.6)]; s.chimney(U0+1.5,(V0+V1)/2,6,10.8,1.0); s.box(U1-4,U1+0.4,V0+2,V1-2,3.6,3.9,mat='roof'); [s.column(U1+0.2,V0+2+(V1-V0-4)*t,0,3.6,0.12,mat='trim') for t in (0,0.5,1.0)]
    # Stage 5 judge fix: cornice/parapet cap band with dentil/bracket course; dormer/gable window on front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
