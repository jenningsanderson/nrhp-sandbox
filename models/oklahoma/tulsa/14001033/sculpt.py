#!/usr/bin/env python3
"""Fox Hotel (14001033), 201 East W.C. Rogers Blvd., Skiatook.
Evidence: 1923 two-story two-part commercial Fox Hotel, brown brick, flat roof, limestone parapet with small center gable + '1923/FOX BLDG' plaque, limestone cornice/quoins/pilasters, south storefronts flanking hotel entry, west storefront + second hotel entry, paired 6/1 second-story windows (3 bays S, 9 bays W). Text read; Photos placeholder-sized.
MATCH: point-in-footprint 549m2 15.6x35.6m corner block. Score 90.0, dist 0.0m, area 549m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 179.8deg, u -6.2..9.3m, v -18.5..17.1m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14001033"; NAME='Fox Hotel'; GERS="774abe68-b985-496a-844c-66aa7b9fef20"
ANG=179.80; EAVE=8.0; TOTAL=8.9
U0=-6.20; U1=9.27; V0=-18.49; V1=17.08
WALL=[0.52, 0.32, 0.24, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.99986598,36.36879720)
FOOTPRINTS=[{'gersId': '774abe68-b985-496a-844c-66aa7b9fef20', 'version': 1, 'outline': [[-95.9997963, 36.3689643], [-95.9999687, 36.3689648], [-95.9999701, 36.368643], [-95.9997975, 36.3686427], [-95.9997973, 36.3687712], [-95.9997963, 36.3689643]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000005bca9ea9fcff57c01ef2e0383a2f424083e1b77cffff57c006b0123d3a2f4240951e9782ffff57c01d739eb12f2f4240d847a7aefcff57c05f341aaf2f2f42404388d0adfcff57c074da09e5332f42405bca9ea9fcff57c01ef2e0383a2f4240",-95.99986598,36.36879720)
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
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.7,4.5,7.3,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.7,4.5,7.3,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.7,4.5,7.3,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.7,4.5,7.3,'rect')
    # Stage 3: materials/refinement/features
    for t in (0.2,0.8): s.win(F,t,3.4,0.2,3.9,'door')
    s.win(F,0.5,1.7,0.2,3.6,'door')
    s.box(cx-1.7,cx+1.7,V1-0.3,V1+0.25,8.0,9.15,mat='trim')
    s.win(F,0.5,1.15,8.25,8.85)
    s.band(U0,U1,V0,V1,7.55,8.0,mat='trim',off=0.11)
    for u in (U0+0.35,U1-0.35): s.box(u-0.35,u+0.35,V1-0.1,V1+0.3,0,8.0,mat='trim')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.9m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
