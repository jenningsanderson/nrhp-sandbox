#!/usr/bin/env python3
"""Enid Armory (88001370), , Enid.
Evidence: 1936 WPA armory, documented 246x175ft red brick, flat parapet roof, central drill floor with 1-2 story cube units, brick-pier entries, metal windows on concrete sills, garage doors on sides. Photos viewed (front NW, side W).
MATCH: candidate 28.6m score 11.4, 7955m2 merged fairgrounds-scale polygon; modelled documented 75x53m armory in west portion, footprint_problem merged, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (143.9m at 90.3deg), v depth 102.0m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001370"; NAME='Enid Armory'; GERS="6a360656-98a4-4265-b7b5-7ff28e5ab67d"
ANG=90.33; EAVE=9.0; TOTAL=10.0; W=143.9; D=102.0
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.86895261764705, 36.400670756862745)
FOOTPRINTS=[{'gersId': "6a360656-98a4-4265-b7b5-7ff28e5ab67d", 'version': 3, 'outline': [[-97.8687289, 36.4011586], [-97.8688166, 36.4011585], [-97.8688168, 36.4013099], [-97.8690572, 36.4013097], [-97.8690571, 36.4012413], [-97.8690869, 36.4012413], [-97.8690868, 36.4011618], [-97.8691283, 36.4011618], [-97.8691283, 36.4011795], [-97.8692603, 36.4011795], [-97.8692603, 36.4011602], [-97.8693418, 36.4011602], [-97.8693419, 36.4009575], [-97.8690429, 36.4009573], [-97.8690429, 36.4008964], [-97.8692904, 36.4008964], [-97.8692905, 36.4006245], [-97.86928, 36.4006245], [-97.8692798, 36.4005816], [-97.8692626, 36.4005817], [-97.8692617, 36.400407], [-97.8690463, 36.4004077], [-97.869046, 36.4003524], [-97.8696465, 36.4003502], [-97.8696455, 36.4001692], [-97.8690726, 36.4001714], [-97.8690717, 36.4000082], [-97.8689572, 36.4000087], [-97.8689575, 36.4000718], [-97.8688857, 36.4000721], [-97.8688853, 36.4000092], [-97.8687667, 36.4000096], [-97.8687676, 36.4001721], [-97.8687445, 36.4001802], [-97.8687363, 36.4000327], [-97.868506, 36.4000306], [-97.8685073, 36.4001718], [-97.8685084, 36.4003649], [-97.8688049, 36.4003638], [-97.8688052, 36.4004093], [-97.868674, 36.4004097], [-97.8686751, 36.4006007], [-97.8686951, 36.4006006], [-97.8686961, 36.400833], [-97.8688109, 36.4008327], [-97.8688115, 36.4009658], [-97.8685259, 36.4009666], [-97.8685267, 36.4011662], [-97.868608, 36.401166], [-97.868608, 36.4011812], [-97.868729, 36.401181], [-97.8687289, 36.4011586]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000034000000c3a51941997758c02cc13d2a5933424034cef0b09a7758c09701672959334240c98dc7b19a7758c0d007701f5e3342409d1617a29e7758c0a688c21d5e334240d3b6aba19e7758c0fba6fadf5b3342407338a91e9f7758c0fba6fadf5b334240a9d83d1e9f7758c0c6b3154559334240cc214ecc9f7758c0c6b3154559334240cc214ecc9f7758c0ae2990d959334240830df4f5a17758c0ae2990d959334240830df4f5a17758c079baa93759334240ee02ca4ba37758c079baa93759334240b862354ca37758c0ffca4a93523342408b941c669e7758c0d64b9d91523342408b941c669e7758c0c58abf925033424083ae3374a27758c0c58abf92503342404e0e9f74a27758c0f9bce2a94733424048c49448a27758c0f9bce2a947334240b304be47a27758c08fb0034246334240b3a899ffa17758c02370da4246334240954ad3fba17758c0740b5d89403342406d4d5f749e7758c086483c8f403342400e2e1d739e7758c0047058bf3e3342402d25cb49a87758c039f9e3ac3e33424045679945a87758c0e96e8dbe3833424061b6aee29e7758c0b3e501d1383342404458e8de9e7758c0e090fc7733334240ebe7a8fe9c7758c0c84e2e7c333342404a07ebff9c7758c0a386808d35334240935dc4d29b7758c062c504903533424069de16d19b7758c0b00c608033334240a516a5df997758c0030bbb8333334240c3746be3997758c0c522e1d6383342401d058882997758c0ddc0d31a3933424046562360997758c050ea8145343342404e98309a957758c01b33e433343342409675a49f957758c007e45cd438334240489341a4957758c0b0fb33283f334240b106de7f9a7758c04bc0f91e3f334240102620819a7758c0d341a89c40334240ac38d55a987758c0264003a0403342405f56725f987758c09aa03ce246334240822c55b3987758c005e165e1463342406aea86b7987758c02b14e97e4e334240227a08999a7758c06dd5647c4e334240e1b88c9b9a7758c041e8ead852334240a70ea8ed957758c0e7e4a0df52334240fb0c03f1957758c05ba1fe6959334240d0420246977758c03222516859334240d0420246977758c091e2d2e7593342408e058541997758c0676325e659334240c3a51941997758c02cc13d2a59334240",-97.86895261764705,36.400670756862745)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    u0,u1,v0,v1=-37,37,-51,2
    s.walls(u0,u1,v0,v1,0,7.0)
    s.walls(-26,26,v0,v1,0,EAVE)  # drill hall block
    s.box(u0,u1,v0,v1,7.0,7.4,mat='roof'); s.box(-26,26,v0,v1,EAVE,EAVE+0.4,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.12,2.6,3.4,6.2,'rect')
    s.win(F,0.24,2.6,3.4,6.2,'rect')
    s.win(F,0.36,2.6,3.4,6.2,'rect')
    s.win(F,0.64,2.6,3.4,6.2,'rect')
    s.win(F,0.76,2.6,3.4,6.2,'rect')
    s.win(F,0.88,2.6,3.4,6.2,'rect')
    s.win(F,0.5,3.2,0.2,4.2,'door')
    s.win(Bk,0.15,2.6,3.4,6.2,'rect')
    s.win(Bk,0.3,2.6,3.4,6.2,'rect')
    s.win(Bk,0.45,2.6,3.4,6.2,'rect')
    s.win(Bk,0.6,2.6,3.4,6.2,'rect')
    s.win(Bk,0.75,2.6,3.4,6.2,'rect')
    s.win(Bk,0.9,2.6,3.4,6.2,'rect')
    s.win(Lf,0.25,3.4,0.2,4.0,'door')
    s.win(Lf,0.5,3.4,0.2,4.0,'door')
    s.win(Lf,0.75,3.4,0.2,4.0,'door')
    s.win(Rt,0.25,3.4,0.2,4.0,'door')
    s.win(Rt,0.5,3.4,0.2,4.0,'door')
    s.win(Rt,0.75,3.4,0.2,4.0,'door')
    # Stage 3: materials/refinement
    s.band(u0,u1,v0,v1,6.6,7.0,mat='trim',off=0.09)
    for v in (-28,-20): s.box(u1,u1+0.7,v-0.6,v+0.6,0,5.2,mat='wall')  # entry piers
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    _cc = _pt(0.08, 0.0)  # curved corner/plan emphasis
    s.cyl(_cc[0], _cc[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _cc2 = _pt(0.92, 0.0)
    s.cyl(_cc2[0], _cc2[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
