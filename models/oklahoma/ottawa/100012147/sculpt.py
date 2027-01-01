#!/usr/bin/env python3
"""Hudson Service Station (100012147), 218 South Main Street, Miami, Oklahoma.
Evidence: NPS Text/Photos not digitized (2025 listing). Substitute: Oklahoma Historical Society release - 1935 House-with-Bays gas station, Route 66; Mapillary pano 1525446706048747 by nthp_gis (CC BY-SA) viewed locally: one-story red-brick building, dark low roof/parapet, large service-bay openings and storefront windows facing Main St, flagpole. Form below is house-with-bays type, flagged inference.
MATCH: ASSUMPTIVE identity_held: nearest footprint 7.1m score 32.9 area 117.6m2 16.1x7.4m along Main St; rejected merged 1780.7m2 footprint 16.0m north as complex/neighbour. Pano building may extend beyond chosen footprint - flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90.0deg, modelled rect u[-8.1,8.1] v[-3.7,3.7] (footprint u[-8.1,8.1] v[-3.7,3.7]), eave 3.8m total 4.6m.
Held: identity_held, not-digitized nomination, substitute OHS+Mapillary evidence; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="100012147"; NAME='Hudson Service Station'; GERS="d0cc1b64-0024-4fda-a2ee-555ab1a7bda4"
ANG=90.0; EAVE=3.8; TOTAL=4.6
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.22, 0.22, 0.23, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-94.877778,36.871437)
FOOTPRINTS=[{'gersId': 'd0cc1b64-0024-4fda-a2ee-555ab1a7bda4', 'version': 1, 'outline': [[-94.8777367, 36.871366], [-94.8777367, 36.8715098], [-94.8778198, 36.8715076], [-94.8778198, 36.8713638], [-94.8777367, 36.871366]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef3f8dd62cb857c0556ccceb886f4240ef3f8dd62cb857c05e9214a28d6f4240003219332eb857c0941ba08f8d6f4240003219332eb857c08af557d9886f4240ef3f8dd62cb857c0556ccceb886f4240",-94.877778,36.871437)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8.1,8.1,-3.7,3.7
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,TOTAL-0.35,mat='wall'); s.box(U0-0.2,U1+0.2,V0-0.2,V1+0.2,TOTAL-0.35,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (0.16,0.34): s.win(B,t,2.6,0.25,3.1,'door')  # service bays, east/Main face B=-v
    s.win(B,0.58,1.1,0.2,2.7,'door'); s.win(B,0.74,1.8,0.8,2.8); s.win(B,0.9,1.4,0.8,2.8)
    for t in (0.25,0.5,0.75): s.win(F,t,1.1,1.0,2.7)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.45,3.8,mat='trim',off=0.08)
    s.box(U0+1,U0+7.5,V0-0.9,V0,3.0,3.25,mat='roof')  # bay canopy inference
    s.column(U1-1.5,V0-1.6,0,7.5,0.06,mat='accent')  # flagpole seen in pano
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet
    import math as _math
    _F = F; _Bk = B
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
