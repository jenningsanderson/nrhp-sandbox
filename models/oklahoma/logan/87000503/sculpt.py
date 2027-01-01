#!/usr/bin/env python3
"""Scottish Rite Temple (87000503), 900 E. Oklahoma, Guthrie.
Evidence: Text+photo: Neo-Classical Revival Indiana limestone over steel/concrete, temple 260x270ft joined to earlier annex, complex 260x470ft two stories half-basement, west main facade large Doric engaged+free columns flat-roofed portico, central pediment, multi-light windows between columns, pitched skylight/atrium roof, auditorium pitched roof parapet, massive masonry unadorned rectangular openings. Photo facing east viewed.
MATCH: score 134.3 point-in polygon-overlap 1.0 name Guthrie Scottish Rite Masonic Center; footprint is whole complex merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2deg, modelled 82x72m at centre (-22,0), front W, eave 13.5m total 17.0m.
Gaps: complex/merged footprint; temple+annex massing simplified, colonnade regularised. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000503"; NAME='Scottish Rite Temple'; GERS="c066f92f-f170-40d8-9afe-7d7e2952b65d"
ANG=-2; EAVE=13.5; TOTAL=17.0; W=82; D=72; CU=-22; CV=0
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="ashlar"
ANCHOR=(-97.413678,35.878056)
FOOTPRINTS=[{'gersId': 'c066f92f-f170-40d8-9afe-7d7e2952b65d', 'version': 1, 'outline': [[-97.414138, 35.8781735], [-97.4141699, 35.8781714], [-97.4141713, 35.8780599], [-97.4141728, 35.8779453], [-97.4141351, 35.8779472], [-97.414138, 35.8777171], [-97.4140655, 35.8777193], [-97.4140521, 35.8777062], [-97.4138268, 35.8777106], [-97.4138321, 35.8777582], [-97.4135761, 35.8777555], [-97.4134109, 35.8777538], [-97.413411, 35.8778159], [-97.4134111, 35.8779192], [-97.41309, 35.8779208], [-97.4130887, 35.8778205], [-97.4127617, 35.8778154], [-97.4127566, 35.8783148], [-97.4130946, 35.8783082], [-97.4130999, 35.8782452], [-97.4134111, 35.8782539], [-97.4134111, 35.8783669], [-97.4138088, 35.878369], [-97.4138268, 35.8783691], [-97.4138241, 35.8784126], [-97.4140709, 35.8784126], [-97.4140736, 35.8783973], [-97.4141487, 35.8784017], [-97.414138, 35.8781735]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000f981ab3c815a58c0605b3ffd67f0414035df77c2815a58c02aa4a1eb67f04140471c57c8815a58c0ea364d4464f0414023b9a1ce815a58c0a596f78260f041400ba88130815a58c0b1cee79260f04140f981ab3c815a58c0ead1af0859f04140b939950c805a58c0b548241b59f04140c51561d47f5a58c08b3f40ad58f04140550d67237c5a58c0202d29d258f041403de2a1397c5a58c0de6575615af0414010fae307785a58c02b31cf4a5af04140d6d3fd52755a58c049788c3c5af04140a0336953755a58c054347b455cf041406b93d453755a58c0e74306a85ff041407f130a11705a58c0343d72b55ff041403836960b705a58c012a1116c5cf04140a6a20cb06a5a58c06c7649415cf04140528da89a6a5a58c0e0cb8e9e6cf04140de495524705a58c0816731676cf04140c71e903a705a58c03befb5566af041406b93d453755a58c0cf0ab19f6af041406b93d453755a58c0c8b19a536ef0414002b3e7d77b5a58c0fd6838656ef04140550d67237c5a58c092280f666ef04140fcf213187c5a58c079b2f6d26ff041406b6e3b23805a58c079b2f6d26ff04140c4888e2e805a58c086329e526ff04140948b8c69815a58c01a2087776ff04140f981ab3c815a58c0605b3ffd67f04140",-97.413678,35.878056)
T,_th=uv_transform(ANG)
F=((-63.0, 36.0), (-63.0, -36.0)); Bk=((19.0, -36.0), (19.0, 36.0)); Lf=((19.0, -36.0), (-63.0, -36.0)); Rt=((-63.0, 36.0), (19.0, 36.0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-63.00,19.00,-36.00,36.00,0,13.5)
    s.box(-63.00,19.00,-36.00,36.00,13.5,13.78,mat='roof')  # flat roof/parapet cap
    s.walls(4.00,48.00,-27.00,27.00,0,10.5)
    s.box(4.00,48.00,-27.00,27.00,10.5,10.75,mat='roof')
    for t in (0.08, 0.185, 0.29, 0.395, 0.605, 0.71, 0.815, 0.92): s.win(F,t,1.6,0.95,4.15,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(Bk,t,1.6,0.95,4.15,'rect')
    for t in (0.08, 0.164, 0.248, 0.332, 0.416, 0.5, 0.584, 0.668, 0.752, 0.836, 0.92): s.win(Lf,t,1.6,0.95,4.15,'rect'); s.win(Rt,t,1.6,0.95,4.15,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(F,t,1.6,6.45,9.65,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(Bk,t,1.6,6.45,9.65,'rect')
    for t in (0.08, 0.164, 0.248, 0.332, 0.416, 0.5, 0.584, 0.668, 0.752, 0.836, 0.92): s.win(Lf,t,1.6,6.45,9.65,'rect'); s.win(Rt,t,1.6,6.45,9.65,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.column(-65.20,-34.00,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,-28.33,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,-22.67,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,-17.00,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,-11.33,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,-5.67,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,0.00,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,5.67,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,11.33,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,17.00,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,22.67,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,28.33,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.column(-65.20,34.00,0.5,12.90,0.42,mat='trim')  # Doric colonnade
    s.box(-65.90,-63.00,-36.00,36.00,12.90,13.50,mat='trim')  # entablature
    s.roof_gable(-65.90,-56.00,-13.00,13.00,13.50,17.00,axis='u',over=0.2)  # central pediment
    s.band(-63.00,19.00,-36.00,36.00,12.60,12.92,mat='trim',off=0.08)
    s.steps(((-63.0, 36.0), (-63.0, -36.0)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 17.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
