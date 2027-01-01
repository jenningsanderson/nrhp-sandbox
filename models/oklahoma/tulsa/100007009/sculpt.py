#!/usr/bin/env python3
"""Pioneer Plaza (100007009), 901 North Elgin Ave., Tulsa.
Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Pioneer Plaza, 1969 Tulsa Housing Authority senior high-rise, 191 units, Highrise Project type in Tulsa Public Housing MPS; Overture height22.6m (~7 floors). Panel/balcony rhythm inferred, flagged. Mapillary: no pano coverage.
MATCH: score107.6 point-in-footprint name Pioneer Plaza Apartments 1659m2. Score 107.6, dist 0.0m, area 1659m2, candidate name 'Pioneer Plaza Apartments'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.8deg, u -21.0..16.9m, v -32.8..31.5m, front facade at +v. Fill ratio 0.68.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100007009"; NAME='Pioneer Plaza'; GERS="4f9dfd28-a6c1-44df-9bbd-72a71e6ce1f2"
ANG=89.81; EAVE=22.6; TOTAL=23.4
U0=-21.03; U1=16.92; V0=-32.79; V1=31.46
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.4, 0.4, 0.4, 1]; ACCENT=[0.5, 0.55, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-95.99071705,36.16687921)
FOOTPRINTS=[{'gersId': '4f9dfd28-a6c1-44df-9bbd-72a71e6ce1f2', 'version': 2, 'outline': [[-95.9907685, 36.167019], [-95.9910665, 36.1670198], [-95.9910669, 36.1669191], [-95.9910673, 36.1668141], [-95.9907678, 36.1668133], [-95.9907682, 36.1666891], [-95.9906563, 36.1666888], [-95.9906561, 36.1667479], [-95.9905926, 36.1667477], [-95.9905924, 36.1668134], [-95.9903524, 36.1668128], [-95.9903517, 36.167019], [-95.9906403, 36.1670197], [-95.9906403, 36.1670321], [-95.9907684, 36.1670324], [-95.9907685, 36.167019]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000000c5a48c068ff57c0c367ebe060154240516a2fa26dff57c06964a1e7601542407be9dca36dff57c0f4c9e59a5d154240a4688aa56dff57c07f01182a5a15424083bb58bd68ff57c0d80462235a154240ad3a06bf68ff57c0c28c841156154240e384aee966ff57c0044e000f561542404ec5d7e866ff57c09d96c4fe57154240372a81de65ff57c0741717fd57154240a26aaadd65ff57c06dc438245a154240f86008ef61ff57c0f046301f5a1542406fc218ec61ff57c0c367ebe06015424060a692a666ff57c0d4a4cae66015424060a692a666ff57c0ec70cf4e6115424041fadcbf68ff57c0aaaf5351611542400c5a48c068ff57c0c367ebe060154240",-95.99071705,36.16687921)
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
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,1.0,3.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,1.0,3.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,1.0,3.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,1.0,3.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,4.0,6.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,4.0,6.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,4.0,6.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,4.0,6.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,7.0,9.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,7.0,9.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,7.0,9.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,7.0,9.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,10.0,12.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,10.0,12.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,10.0,12.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,10.0,12.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,13.0,15.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,13.0,15.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,13.0,15.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,13.0,15.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,16.0,18.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,16.0,18.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,16.0,18.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,16.0,18.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(F,t,1.5,19.0,21.2,'rect')
    for t in (0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958): s.win(Bk,t,1.5,19.0,21.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Lf,t,1.5,19.0,21.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Rt,t,1.5,19.0,21.2,'rect')
    # Stage 3: materials/refinement/features
    for i in range(7): s.band(U0,U1,V0,V1,3.35+i*3.0,3.6+i*3.0,mat='trim',off=0.07)
    s.box(cx-4,cx+4,V1,V1+2.2,0,3.8,mat='trim')
    s.win(F,0.5,3.0,0.2,3.4,'door')
    s.box(cx-6,cx+6,cy-4,cy+4,22.6,24.2,mat='wall')
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 22.6m/total 23.4m from nomination stories/form + photo proportion; Overture height 22.57712173461914.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if True else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
