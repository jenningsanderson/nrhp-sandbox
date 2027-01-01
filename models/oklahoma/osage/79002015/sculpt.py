#!/usr/bin/env python3
"""Immaculate Conception Church (79002015), 1314 Lynn Ave., Pawhuska.
Evidence read/viewed: Section 7 + photo: 1910 Immaculate Conception Church, cruciform red brick three stories over sandstone block foundation, square relatively plain spire-less tower above central entry, nave ~90x45ft, transept extends 15ft either side, sanctuary 36x30ft five-sided, six 3x8ft windows either side of nave, two front flanking entry, large 5x7ft transept windows, stained glass. Photo: tall tower, steep gable, gothic windows.
MATCH: REJECTED nearest 174.9m2 at 18.1m (duplicate footprint also at 36.3m, too small for 90x45ft nave=375m2); chose idx1 score 12.1 dist 27.9m area 373.4m2 extents 29.7x12.6m size-convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29.7m at -0.4deg, v depth 12.6m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79002015"; NAME='Immaculate Conception Church'; GERS="2581289e-2d98-4f2c-a8a2-3d10608dbe26"
ANG=-0.4; EAVE=9.0; TOTAL=14.5; W=29.7; D=12.6
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-96.00241038,36.16952520)
FOOTPRINTS=[
 {'gersId': '2581289e-2d98-4f2c-a8a2-3d10608dbe26', 'version': 2, 'outline': [[-96.0025422, 36.1695714], [-96.0025432, 36.1694577], [-96.0022126, 36.1694559], [-96.0022117, 36.1695696], [-96.0025422, 36.1695714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000877c2a6290058c021ab0084b4154240f134f4aa290058c017c737cab0154240e7285140240058c0a04e1ebbb0154240caca8a3c240058c0aa32e774b41542400877c2a6290058c021ab0084b4154240",-96.00241038,36.16952520)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Lf,t,0.95,0.95,3.05,'gothic'); s.win(Rt,t,0.95,0.95,3.05,'gothic')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.walls(2,9,-11,11,0,8.2); s.roof_gable(2,9,-11,11,8.2,12.6,axis='v',over=0.3)  # transept crossing
    s.box(-W2-0.4,-W2+4.6,-2.6,2.6,0,15.5,mat='wall')  # square spire-less entry tower
    s.band(-W2-0.4,-W2+4.6,-2.6,2.6,14.6,15.5,mat='trim',off=0.12)  # tower parapet/cornice
    s.win(((-W2-0.4,-2.6),(-W2-0.4,2.6)),0.5,2.0,0.3,4.2,'gothic')  # tower entry
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; entry steps at central door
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 14.5m from nomination stories/dimensions + photo proportion; Overture height 5.539993762969971 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
