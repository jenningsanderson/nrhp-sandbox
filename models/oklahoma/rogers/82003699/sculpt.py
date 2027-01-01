#!/usr/bin/env python3
"""Oologah Bank (82003699), 105 S. Maple St., Oologah.
Evidence: 1906 Oologah Bank, 1-story five-sided row commercial 25x40ft brick, flat roof 2ft parapet polychromatic toothing, segmental relieving arches over entrances/windows, large display windows, corner entry. Photos p1/p3 viewed.
Match: score38.5 dist1.5m area182 margin6.2; footprint oversize/merged vs 93m2 bank, identity_held merged. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 18.56m at -21.1deg, v depth 16.48m, front facade at +v, centre offset (-1.75,-0.44).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003699"; NAME='Oologah Bank'; GERS="bcf780d0-72d1-4177-876b-2ac049030466"
ANG=-21.1; EAVE=4.4; TOTAL=5.0; W=18.56; D=16.48; CU=-1.75; CV=-0.44
WALL=[0.56, 0.34, 0.27, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.8, 0.7, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-95.70998877,36.44691373)
FOOTPRINTS=[{"gersId": "bcf780d0-72d1-4177-876b-2ac049030466", "version": 4, "outline": [[-95.7100908, 36.4469817], [-95.7100947, 36.446861], [-95.7099232, 36.4468574], [-95.7099218, 36.4469014], [-95.7099523, 36.4469021], [-95.7099498, 36.4469788], [-95.7100908, 36.4469817]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000031ccae2072ed57c08bb443b23639424007640a3172ed57c0ce6dc2bd32394240fdaab7616fed57c0e07c8f9f32394240eb6dd85b6fed57c0b0c4a81034394240148ec5db6fed57c0c201881634394240503349d16fed57c0ae00f0993639424031ccae2072ed57c08bb443b236394240",-95.70998877,36.44691373)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.167, 0.5, 0.833]:  # front floor 1
        if abs(t-0.5)>0.6/3: s.win(F,t,2.2,0.35,3.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.35,3.85); s.win(Rt,t,0.95,0.35,3.85)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.35,3.85)  # rear floor 1
    s.win(F,0.5,1.7,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,3.95,4.3500000000000005,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,4.85,5.35,mat="trim",off=0.1)  # parapet coping
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.0m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
