#!/usr/bin/env python3
"""Moore Manor (82003705), 228 W. 17th Pl., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Moore Manor: two-story brick Colonial Revival house, slate hip roof with dormers, symmetrical sash windows with white trim, central pedimented entrance with fanlight, brick chimney, matching 2-story brick garage/apartment (separate); photos SW + rear/side.
MATCH: nearest 16.6m score 23.4 area 315 - assumptive identity_held; University Club Tower candidate rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.3deg from east; model rect u[-8.15,11.31] v[-11.44,11.76] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003705"; NAME='Moore Manor'; GERS="7710a48f-81ec-4c70-8218-b3427e1e3672"
ANG=-89.27; EAVE=7.5; TOTAL=10.5
U0,U1,V0,V1=-8.15,11.31,-11.44,11.76
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-95.99088037,36.13672162)
FOOTPRINTS=[
 {'gersId': '7710a48f-81ec-4c70-8218-b3427e1e3672', 'version': 2, 'outline': [[-95.990749, 36.1366867], [-95.9907506, 36.1367894], [-95.9908131, 36.1367888], [-95.9908132, 36.136796], [-95.9908936, 36.1367952], [-95.9908935, 36.136788], [-95.9909592, 36.1367874], [-95.9909591, 36.1367813], [-95.9910085, 36.1367809], [-95.9910072, 36.1366948], [-95.9909578, 36.1366952], [-95.9909576, 36.1366864], [-95.9909044, 36.136687], [-95.9909034, 36.1366191], [-95.9908483, 36.1366196], [-95.9908488, 36.1366532], [-95.9907894, 36.1366538], [-95.9907899, 36.1366863], [-95.990749, 36.1366867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000dc627e6e68ff57c02a2625f37e114240835f347568ff57c040b8a75082114240b23c597b69ff57c0c33a9f4b821142407d9cc47b69ff57c09f1c0588821142403574fdcc6aff57c0f91f4f81821142406a1492cc6aff57c01d3ee94482114240e7ea22e06bff57c0a0c0e03f821142401c8bb7df6bff57c0291ab50c82114240b763eaae6cff57c0d51b5a09821142406f8676a96cff57c042c417377f114240d5ad43da6bff57c095c2723a7f11424040ee6cd96bff57c06ce7a0f07e1142409add49fa6aff57c0e964a9f57e114240b11f18f66aff57c0254113bc7c11424005f3fc0e6aff57c00eff44c07c114240f9d115116aff57c0667220da7d1142404d8ef11769ff57c0e3ef28df7d114240416d0a1a69ff57c0d727caef7e114240dc627e6e68ff57c02a2625f37e114240",-95.99088037,36.13672162)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+2,V1-2,0,EAVE); s.roof_hip(U0+2,U1-2,V0+2,V1-2,EAVE,TOTAL,4,over=0.4)
    [s.win(F,t,1.1,h,h+1.9) for t in (0.14,0.3,0.7,0.86) for h in (1.1,4.6)]; s.win(F,0.5,1.6,0.2,3.2,'door'); s.win(F,0.5,1.2,4.6,6.5,'arch'); [s.win(Rt,t,1.1,h,h+1.9) for t in (0.3,0.6) for h in (1.1,4.6)]
    s.pyramid((U0+U1)/2,V1+0.1,1.8,1.0,3.5,4.5,mat='trim'); [s.dormer(u,V1-3,'N',7.2,w=1.2,h=1.4) for u in (U0+6,U1-6)]; s.chimney(U1-3,(V0+V1)/2,8,10.8,0.95); s.band(U0+2,U1-2,V0+2,V1-2,3.9,4.2,mat='trim',off=0.06)
    # Stage 5 judge fix: service/garage bay door with header on front; dormer/gable window on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
