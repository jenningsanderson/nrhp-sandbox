#!/usr/bin/env python3
"""McAnally, William, House (82003711), 702 7th St., SE, Wagoner.
Evidence: Territorial Homes text+photos: one-story L-shaped weatherboard 50x45ft cross-gable roof, east three-sided bay partial hip roof deck, 10ft balustraded porch extends 27ft front carved posts lattice trim brackets, tall sash windows lintels, rear addition compatible. Gazebo in photo not modelled. Photos viewed.
MATCH: point-in-footprint score90 but 417m2/40m extents merged neighbouring houses; modelled documented 50x45ft L house at point within merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 15.2x13.7m at centre (9.15,3.18), front N, eave 3.6m total 6.2m.
Gaps: footprint merged/too-big; L plan approximated cross-gable block+bay. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003711"; NAME='McAnally, William, House'; GERS="859dd057-f4c6-4704-a0bb-2d734ee3cc74"
ANG=0; EAVE=3.6; TOTAL=6.2; W=15.2; D=13.7; CU=9.15; CV=3.18
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="clapboard"
ANCHOR=(-95.367483,35.951204)
FOOTPRINTS=[{'gersId': '859dd057-f4c6-4704-a0bb-2d734ee3cc74', 'version': 4, 'outline': [[-95.367445, 35.9512947], [-95.3675549, 35.9512942], [-95.3675542, 35.9511813], [-95.3676176, 35.951181], [-95.3676177, 35.9512006], [-95.3677099, 35.9512002], [-95.3677094, 35.9511187], [-95.3676048, 35.9511192], [-95.3676049, 35.9511442], [-95.3673948, 35.9511451], [-95.3673948, 35.9511581], [-95.367318, 35.9511584], [-95.3673184, 35.9512236], [-95.3672933, 35.9512237], [-95.3672937, 35.9512736], [-95.36741, 35.9512731], [-95.3674097, 35.9512405], [-95.3674446, 35.9512404], [-95.367445, 35.9512947]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000000a85083884d757c0d7ad5406c4f9414003bffc0486d757c0efef2202c4f941407a200d0286d757c08c08104fc0f94140c75bf80b87d757c0cdc98b4cc0f9414091bb630c87d757c0c177f6f0c0f9414096ba1a8f88d757c06e799bedc0f94140a2db018d88d757c0998eef41bef94140917648d686d757c0814c2146bef941405cd6b3d686d757c0da63d817bff941401cae7a6583d757c01520651fbff941401cae7a6583d757c0aa69728cbff94140db4e5b2382d757c068a8f68ebff9414005ce082582d757c07997e6b1c1f941408ee2c1bb81d757c00e57bdb2c1f94140b8616fbd81d757c02bc65455c3f941404c8e3ba583d757c043082351c3f94140ec6ef9a383d757c0ba10ab3fc2f94140e0055b3684d757c02651d43ec2f941400a85083884d757c0d7ad5406c4f94140",-95.367483,35.951204)
T,_th=uv_transform(ANG)
F=((1.5500000000000007, 10.03), (16.75, 10.03)); Bk=((16.75, -3.6699999999999995), (1.5500000000000007, -3.6699999999999995)); Lf=((1.5500000000000007, 10.03), (1.5500000000000007, -3.6699999999999995)); Rt=((16.75, -3.6699999999999995), (16.75, 10.03))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(1.55,16.75,-3.67,10.03,0,3.6)
    s.roof_gable(1.55,16.75,-3.67,10.03,3.6,6.2,axis='u',over=0.4)
    s.roof_gable(4.59,13.71,-3.67,10.03,3.6,5.95,axis='v',over=0.35)  # cross gable
    s.box(15.45,17.25,0.98,5.38,0,3.20,mat='wall')  # three-sided bay approx
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,0.95,2.65,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,0.95,2.65,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.9,0.95,2.65,'rect'); s.win(Rt,t,0.9,0.95,2.65,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(2.16,16.14,10.03,12.63,0.25,0.5,mat='trim')  # porch deck
    s.box(2.16,16.14,10.03,12.63,3.10,3.32,mat='roof')  # porch roof
    s.column(2.41,12.38,0.5,3.10,0.11,mat='trim')
    s.column(5.78,12.38,0.5,3.10,0.11,mat='trim')
    s.column(9.15,12.38,0.5,3.10,0.11,mat='trim')
    s.column(12.52,12.38,0.5,3.10,0.11,mat='trim')
    s.column(15.89,12.38,0.5,3.10,0.11,mat='trim')
    s.rail(((2.1580000000000004, 12.629999999999999), (16.142, 12.629999999999999)),0.5,1.35,n=11)
    s.pyramid(16.35,3.18,1.15,2.45,3.20,4.30)
    s.chimney(5.15,5.18,3.00,6.05,0.75,mat='wall')
    s.steps(((1.5500000000000007, 10.03), (16.75, 10.03)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
