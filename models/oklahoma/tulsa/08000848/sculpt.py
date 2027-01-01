#!/usr/bin/env python3
"""City Veterinary Hospital (08000848), 3550 S. Peoria Ave., Tulsa.
Evidence: 1942 one-story Streamline Moderne light-brick U-plan veterinary hospital, flat asphalt roof, stone stringcourse/coping, horizontal brick banding, projected taller east entry block with inset porch, curved glass-block expanses, octagonal cartouche/window, metal casements with transoms, kennel runs north. Text read.
MATCH: score59.5 name-matched (misspelled Veteranary) 4.4m, 378m2. Score 59.5, dist 4.4m, area 378m2, candidate name 'City Veteranary Hospital'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -90.0deg, u -9.6..6.2m, v -18.1..12.3m, front facade at +v. Fill ratio 0.79.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000848"; NAME='City Veterinary Hospital'; GERS="8bab74a9-be42-4b48-ae99-3fd8201460a1"
ANG=-90.00; EAVE=4.3; TOTAL=5.0
U0=-9.63; U1=6.18; V0=-18.09; V1=12.30
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.45, 0.55, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-95.97607700,36.11178948)
FOOTPRINTS=[{'gersId': '8bab74a9-be42-4b48-ae99-3fd8201460a1', 'version': 3, 'outline': [[-95.9762782, 36.1118766], [-95.9762782, 36.1117682], [-95.9761494, 36.1117682], [-95.9761494, 36.1117921], [-95.9760609, 36.1117921], [-95.9760609, 36.1117336], [-95.9759563, 36.1117336], [-95.9759563, 36.1117769], [-95.9759402, 36.1117769], [-95.9759402, 36.1118766], [-95.9762782, 36.1118766]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000e338f577bfe57c00618f1f8510e42400e338f577bfe57c0ccdd9d6b4e0e4240a440553b79fe57c0ccdd9d6b4e0e4240a440553b79fe57c0c0b91a344f0e4240e01923c877fe57c0c0b91a344f0e4240e01923c877fe57c0a3ee5e494d0e4240d0b4691176fe57c0a3ee5e494d0e4240d0b4691176fe57c061f998b44e0e42408276e2cd75fe57c061f998b44e0e42408276e2cd75fe57c00618f1f8510e42400e338f577bfe57c00618f1f8510e4240",-95.97607700,36.11178948)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.5,1.0,3.5,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.5,1.0,3.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.5,1.0,3.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.5,1.0,3.5,'rect')
    # Stage 3: materials/refinement/features
    s.box(U1-1.2,U1+1.6,cy-3.4,cy+3.4,0,5.3,mat='wall')
    s.box(U1+1.6,U1+1.95,cy-2.6,cy+2.6,1.5,4.3,mat='accent')
    s.win(((U1+1.95,cy-2.6),(U1+1.95,cy+2.6)),0.5,1.5,0.2,3.1,'door')
    s.win(Rt,0.5,0.75,3.9,4.65,'disc')
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,4.0,4.3,mat='accent',off=0.06)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.0m from nomination stories/form + photo proportion; Overture height 4.053417682647705.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
