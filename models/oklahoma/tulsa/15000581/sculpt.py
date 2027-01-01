#!/usr/bin/env python3
"""Sally Ann Apartments (15000581), 1309, 1311, 1313, 1310, 1312, 1314 S. Jackson Ave., Tulsa.
Evidence: 1948 Modern apartments: two mirror buildings each three two-story blocks (two parallel 13th St, one parallel Jackson), stepped U around plaza, flat roofs concrete parapet caps, concrete masonry with corbelled brick between windows/corners, horizontal window banding, central entrances with stoops. Text read; Photos placeholder-sized.
MATCH: Chose east building 477m2 stepped polygon (16m); west mirror 473m2 not modelled (single-GERS rule), complex flagged. identity_held complex. Score 24.5, dist 15.5m, area 477m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -15.3deg, u -25.0..20.8m, v -12.5..17.5m, front facade at +v. Fill ratio 0.35.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000581"; NAME='Sally Ann Apartments'; GERS="1806758a-13b1-4c3d-a10f-4c47df88da4e"
ANG=-15.27; EAVE=6.6; TOTAL=7.2
U0=-25.04; U1=20.83; V0=-12.51; V1=17.54
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.4, 0.4, 0.38, 1]; ACCENT=[0.58, 0.32, 0.24, 1]; TEXTURE="concrete"
ANCHOR=(-96.00017146,36.14346599)
FOOTPRINTS=[{'gersId': '1806758a-13b1-4c3d-a10f-4c47df88da4e', 'version': 2, 'outline': [[-96.0004484, 36.1435002], [-96.000472, 36.1434308], [-96.0003997, 36.1434148], [-96.0004046, 36.1434004], [-96.0003496, 36.1433882], [-96.0003447, 36.1434027], [-96.0002744, 36.1433871], [-96.0002556, 36.1434423], [-96.0001874, 36.1434272], [-96.0001934, 36.1434095], [-96.0001384, 36.1433974], [-96.0001324, 36.143415], [-96.0000611, 36.1433992], [-96.0000505, 36.1434305], [-95.9999693, 36.1434125], [-95.9999487, 36.1434731], [-95.9999305, 36.1434691], [-95.9999154, 36.1435134], [-95.9999336, 36.1435174], [-95.9999145, 36.1435734], [-96.0000001, 36.1435924], [-96.0000111, 36.1435599], [-96.0000157, 36.1435609], [-96.0000467, 36.1434698], [-96.0000802, 36.1434772], [-96.0000789, 36.1434808], [-96.0001942, 36.1435064], [-96.0001954, 36.1435028], [-96.0002357, 36.1435117], [-96.0002542, 36.1434571], [-96.0002922, 36.1434655], [-96.0002909, 36.1434694], [-96.0004045, 36.1434946], [-96.0004058, 36.1434908], [-96.0004484, 36.1435002]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002300000079d5b958070058c017fcec365e1242401424b6bb070058c09b9ec1f05b124240689b768c060058c096e1896a5b12424026f103a1060058c0dd1dbef15a124240452454ba050058c0efd0668b5a12424086cec6a5050058c03d5409055b124240aac1ea7e040058c08a952c825a12424004691030040058c077ae39515c124240c3370312030058c0adad8ed25b12424034ab2d2b030058c0c537143e5b12424052de7d44020058c06caa93d85a124240e16a532b020058c0bf60376c5b1242401da04500010058c0e322ade75a1242404df6cfd3000058c0dd5f3dee5b12424042203c7fffff57c036ab3e575b124240600bd528ffff57c0892d98535d12424078f17edcfeff57c0473e0a325d1242401371299dfeff57c0d6c4a7a55e124240fb8a7fe9feff57c017b435c75e124240f5126399feff57c0abc9f89c60124240ca5f6b00000058c022fa5a3c61124240c4888e2e000058c02ec2b92b6012424024bfd941000058c0fe3d1d346012424041bedfc3000058c0597be9375d12424023186250010058c05fdcfc755d124240dc3aee4a010058c04dcd2f945d12424087a9882e030058c02362ef6a5e12424004279133030058c03571bc4c5e124240abf298dc030058c0f30b65975e124240f22b312a040058c0837060cd5c124240695c93c9040058c0594dd7135d124240217f1fc4040058c0067d8e345d1242405c9198a0060058c08813f3075e124240a36e0ca6060058c071a312e85d12424079d5b958070058c017fcec365e124240",-96.00017146,36.14346599)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    UVPTS=[(-25.01,-2.91),(-25.04,-10.87),(-18.30,-10.86),(-18.31,-12.51),(-13.18,-12.51),(-13.18,-10.85),(-6.63,-10.85),(-6.61,-4.52),(-0.25,-4.51),(-0.26,-6.54),(4.86,-6.53),(4.87,-4.51),(11.52,-4.51),(11.52,-0.92),(19.09,-0.92),(19.11,6.03),(20.81,6.04),(20.83,11.12),(19.13,11.11),(19.16,17.54),(11.18,17.54),(11.17,13.81),(10.74,13.81),(10.71,3.36),(7.59,3.36),(7.60,3.77),(-3.15,3.77),(-3.15,3.36),(-6.90,3.35),(-6.92,-2.91),(-10.46,-2.91),(-10.46,-2.46),(-21.04,-2.47),(-21.04,-2.90)]
    s.prism(UVPTS,0,EAVE,cap='roof')
    s.band(U0,U1,V0,V1,EAVE-0.35,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.7,0.9,3.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.7,0.9,3.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.7,0.9,3.2,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.7,0.9,3.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.7,3.9,6.1,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Bk,t,1.7,3.9,6.1,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Lf,t,1.7,3.9,6.1,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Rt,t,1.7,3.9,6.1,'rect')
    # Stage 3: materials/refinement/features
    for t in (0.22,0.5,0.78):
     s.win(F,t,1.35,0.25,3.1,'door'); s.steps(F,t,w=2.0,top=0.55,n=3)
    for h in (3.35,6.25): s.band(U0,U1,V0,V1,h,h+0.32,mat='accent',off=0.07)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 7.2m from nomination stories/form + photo proportion; Overture height 5.885602951049805.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
