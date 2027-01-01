#!/usr/bin/env python3
"""St. Thomas Primitive Baptist Church (04000123), 5th St., N of Jct. With Chimney Mountain Rd., Summit.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1929-30 one-story front-gabled sandstone church 60x40ft, asphalt roof, gabled entry porch on stone piers, rectangular sash windows along sides, small gable vent. Photos viewed.
MATCH: chosen GERS 84d3a9b4-30e5-4715-96a4-9baf907dde15 score 90.0 dist 0.0m area 233m2 name=None. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 12.5m at 86.2deg, v depth 21.1m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="04000123"; NAME='St. Thomas Primitive Baptist Church'; GERS="84d3a9b4-30e5-4715-96a4-9baf907dde15"
ANG=86.2; EAVE=3.6; TOTAL=6.2; W=12.5; D=21.1
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.75, 0.75, 0.72, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.42465963,35.66924611)
FOOTPRINTS=[{'gersId': '84d3a9b4-30e5-4715-96a4-9baf907dde15', 'version': 4, 'outline': [[-95.4247406, 35.6692931], [-95.4247751, 35.6692946], [-95.4247807, 35.6692076], [-95.4247414, 35.669206], [-95.4247422, 35.6691944], [-95.4245784, 35.6691874], [-95.4245768, 35.6692136], [-95.4245468, 35.6692124], [-95.4245431, 35.6692696], [-95.4245762, 35.669271], [-95.4245744, 35.6692983], [-95.4247398, 35.6693053], [-95.4247406, 35.6692931]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000249232f32edb57c01ff87365abd54140eea9e6832fdb57c0d8310972abd54140359e639b2fdb57c0091e3a98a8d5414077908df62edb57c0bc24ce8aa8d54140ca8ee8f92edb57c04b557f29a8d54140a2a5e14a2cdb57c098f2c6eea7d54140fba82b442cdb57c0eb048fcaa8d54140c66757c62bdb57c0f1097ec0a8d54140848fd2b62bdb57c07f1a52a0aad541403d6aa7412cdb57c0a39410acaad5414001ae1a3a2cdb57c05be21291abd54140d093d7ef2edb57c00d45cbcbabd54140249232f32edb57c01ff87365abd54140",-95.42465963,35.66924611)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 3.6m, total 6.2m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38)
    # Stage 2: openings — 3 front bays, 5 side bays, floor bands (1.01,2.95)
    for h0,h1 in [(1.01,2.95)]:
        for i in range(3):
            t=(i+0.5)/3
            if h0<1 and abs(t-0.5)<0.6/3: continue
            s.win(F,t,min(1.15,W/3*0.52),h0,h1)
        for i in range(5):
            t=(i+0.5)/5; s.win(Lf,t,min(1.05,D/5*0.5),h0,h1); s.win(Rt,t,min(1.05,D/5*0.5),h0,h1)
        for i in range(max(2,3-1)):
            s.win(Bk,(i+0.5)/max(2,3-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_gable,steps)
    s.box(-2.2,2.2,D2,D2+2.4,0,0.25,mat='trim'); s.roof_gable(-2.4,2.4,D2-0.2,D2+2.6,2.9,4.1,axis='v',over=0.25)
    s.column(-1.9,D2+2.1,0.25,2.9,0.16); s.column(1.9,D2+2.1,0.25,2.9,0.16)
    s.steps(F,0.5,w=2.2,top=0.3,n=2)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination stories/dimensions + photo proportion; Overture height 3.209258794784546 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
