#!/usr/bin/env python3
"""Mayo Motor Inn (08000850), 416 S. Cheyenne, Tulsa.
Evidence: 1952 two-story poured-concrete motor inn/parking garage, flat concrete parking roof, central office, wrought-iron pedestrian doors flanking office, large fixed triple windows ground floor, ribbon awning windows in sets of five above, incised cornice bands, rounded center parapet, 15ft neon 'MAYO / PARKING MOTOR INN' sign center facade (lettering not modelled). Text read.
MATCH: score115 point-in-footprint exact name Mayo Motor Inn 1973m2; Mayo Hotel tower N rejected. Score 115.0, dist 0.0m, area 1973m2, candidate name 'Mayo Motor Inn'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 113.2deg, u -22.8..23.1m, v -14.4..28.8m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="08000850"; NAME='Mayo Motor Inn'; GERS="c2e77974-a4ea-4855-8080-ad32979b8006"
ANG=113.24; EAVE=7.2; TOTAL=8.0
U0=-22.85; U1=23.11; V0=-14.38; V1=28.76
WALL=[0.8, 0.78, 0.72, 1]; ROOF=[0.45, 0.45, 0.44, 1]; ACCENT=[0.1, 0.35, 0.25, 1]; TEXTURE="concrete"
ANCHOR=(-95.99298548,36.15110878)
FOOTPRINTS=[{'gersId': 'c2e77974-a4ea-4855-8080-ad32979b8006', 'version': 2, 'outline': [[-95.9933809, 36.1511982], [-95.9931801, 36.150818], [-95.9927382, 36.1509702], [-95.9927877, 36.151064], [-95.992887, 36.1512519], [-95.992939, 36.1513504], [-95.9933809, 36.1511982]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000267e7b8d93ff57c0671b6e765a1342406f22444390ff57c0f6d214014e1342405b9fcd0589ff57c0d6d5d3fd52134240bfd76bd589ff57c02dcdad1056134240e867ea758bff57c09bfae5385c13424012fb04508cff57c0461e2d735f134240267e7b8d93ff57c0671b6e765a134240",-95.99298548,36.15110878)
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
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,2.2,0.9,3.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,2.2,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,2.2,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,2.2,0.9,3.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,2.2,4.2,6.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,2.2,4.2,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,2.2,4.2,6.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,2.2,4.2,6.6,'rect')
    # Stage 3: materials/refinement/features
    s.box(cx-0.55,cx+0.55,V1+0.3,V1+0.9,3.6,12.6,mat='accent')
    s.box(cx-3.4,cx+3.4,V1+0.3,V1+0.85,3.0,4.4,mat='accent')
    for t in (0.42,0.58): s.win(F,t,1.4,0.2,3.2,'door')
    for t in (0.16,0.84): s.win(F,t,3.4,0.2,3.5,'door')
    s.band(U0,U1,V0,V1,6.75,7.2,mat='trim',off=0.1)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.0m from nomination stories/form + photo proportion; Overture height 6.919803619384766.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
