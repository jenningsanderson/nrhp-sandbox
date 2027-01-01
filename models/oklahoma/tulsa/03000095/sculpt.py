#!/usr/bin/env python3
"""Broken Arrow Elementary--Junior High School (03000095), 210 N. Main, Broken Arrow.
Evidence: Mission/Spanish Colonial Revival school, two-story center with one-story N/S wings, flat roofs, dark red brick, light stone inlays, metal mansard projections resembling red clay tile, triple round-arched portico on square brick columns, brick parapets with stone, buff 'CENTRAL MIDDLE SCHOOL' lettering above portico (lettering not modelled). Text read.
MATCH: nearest 6.7m but 396m2 is central element only; E-plan wings/additions outside footprint. identity_held, footprint fragment. Score 33.3, dist 6.7m, area 396m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -89.9deg, u -11.5..7.3m, v -19.7..10.9m, front facade at +v. Fill ratio 0.69.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000095"; NAME='Broken Arrow Elementary--Junior High School'; GERS="4e7c8b55-d5ee-41c9-a804-820a7d6fbcef"
ANG=-89.93; EAVE=8.2; TOTAL=9.6
U0=-11.45; U1=7.27; V0=-19.68; V1=10.85
WALL=[0.45, 0.18, 0.14, 1]; ROOF=[0.6, 0.25, 0.16, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-95.79113057,36.05515957)
FOOTPRINTS=[{'gersId': '4e7c8b55-d5ee-41c9-a804-820a7d6fbcef', 'version': 1, 'outline': [[-95.7910341, 36.0552079], [-95.7910342, 36.0552633], [-95.7911803, 36.0552631], [-95.7911801, 36.0551939], [-95.7912449, 36.0551938], [-95.7912449, 36.0551669], [-95.7913493, 36.0551668], [-95.7913491, 36.0550936], [-95.7911543, 36.0550938], [-95.7911543, 36.055097], [-95.7910379, 36.0550971], [-95.791038, 36.0551035], [-95.7910338, 36.0551035], [-95.7910339, 36.0551505], [-95.79101, 36.0551506], [-95.7910101, 36.0552079], [-95.7910341, 36.0552079]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000055617d4da0f257c08c7d6e0d110742401fc1e84da0f257c0a31529de12074240536fb2b2a2f257c079967bdc12074240bfafdbb1a2f257c027b8fd97100742401d28a6c1a3f257c092f82697100742401d28a6c1a3f257c02ea97fb50f07424099cd8877a5f257c099e9a8b40f074240050eb276a5f257c0051c9d4e0d074240bf25a545a2f257c02f9b4a500d074240bf25a545a2f257c0ca8d226b0d07424061996d5da0f257c05e4df96b0d0742402bf9d85da0f257c09432a9a10d074240f5413b4ca0f257c09432a9a10d074240c0a1a64ca0f257c0d5edec2b0f074240c63368e89ff257c069adc32c0f0742409093d3e89ff257c08c7d6e0d1107424055617d4da0f257c08c7d6e0d11074240",-95.79113057,36.05515957)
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
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.5,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.5,0.9,3.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.5,0.9,3.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.5,0.9,3.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.5,4.4,7.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.5,4.4,7.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.5,4.4,7.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.5,4.4,7.4,'rect')
    # Stage 3: materials/refinement/features
    s.box(U1,U1+2.8,cy-4.2,cy+4.2,0,4.6,mat='wall')
    s.roof_hip(U1,U1+2.8,cy-4.2,cy+4.2,4.6,6.0,inset=1.4,over=0.35)
    for t in (0.25,0.5,0.75): s.win(((U1+2.8,cy-4.2),(U1+2.8,cy+4.2)),t,1.7,0.2,3.9,'arch')
    s.box(U1-0.15,U1+0.2,cy-4.5,cy+4.5,6.1,6.9,mat='accent')
    s.band(U0,U1,V0,V1,7.8,8.2,mat='trim',off=0.1)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 9.6m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
