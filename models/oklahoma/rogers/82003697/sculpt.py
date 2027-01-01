#!/usr/bin/env python3
"""Eastern University Preparatory School (82003697), College Hill, Claremore.
Evidence: 1909 Preparatory Hall 147x62ft red brick painted white 1950s, 2 stories+raised basement, flat roof parapet ~4ft, colossal Ionic portico triangular pediment, dome on rectangular base above portico, paired windows, brick friezes/labels, rear elevator/wing additions. Photos p1 front/p3 rear viewed.
Match: Named 'Preparatory Hall' candidate rejected-nearest logic: score27.8 dist25.4m area1157 (additions) vs Baird Hall 3034m2; name+size convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 49.58m at 55.4deg, v depth 40.28m, front facade at +v, centre offset (6.22,1.25).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003697"; NAME='Eastern University Preparatory School'; GERS="fdeb58ef-833a-48fb-aec3-e1ed256c9cd6"
ANG=55.4; EAVE=8.8; TOTAL=11.2; W=49.58; D=40.28; CU=6.22; CV=1.25
WALL=[0.82, 0.78, 0.72, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-95.63497593,36.32028918)
FOOTPRINTS=[{"gersId": "fdeb58ef-833a-48fb-aec3-e1ed256c9cd6", "version": 2, "outline": [[-95.6346541, 36.3204555], [-95.6348794, 36.3205496], [-95.6349128, 36.3204982], [-95.6349435, 36.32051], [-95.6349589, 36.3204873], [-95.6349729, 36.320493], [-95.6349921, 36.3204636], [-95.6349273, 36.3204381], [-95.6350444, 36.3202507], [-95.6350609, 36.3202552], [-95.6350801, 36.3202212], [-95.6351237, 36.3202368], [-95.6350996, 36.3202734], [-95.6352358, 36.3203308], [-95.6352859, 36.3202528], [-95.6351513, 36.3201964], [-95.6351422, 36.3202078], [-95.6351, 36.3201903], [-95.6351097, 36.3201723], [-95.6350178, 36.3201331], [-95.6350298, 36.3201168], [-95.634996, 36.3201056], [-95.6349848, 36.3201235], [-95.6348896, 36.3200831], [-95.6348392, 36.3201627], [-95.6348486, 36.320168], [-95.6348054, 36.3202329], [-95.6347611, 36.3203122], [-95.6347234, 36.3203802], [-95.6347075, 36.3203742], [-95.6346541, 36.3204555]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f0000006ef13a2c9ee857c0632992af04294240ddf934dda1e857c0795ff0c407294240f4f34b69a2e857c0a4b6c31506294240b3d30feaa2e857c03e05c078062942407773a72aa3e857c0452454ba0529424029d65f65a3e857c068cc24ea05294240faade7b5a3e857c07ac784f3042942409b351da6a2e857c039f29b1d0429424082604491a4e857c0b48295f9fd284240f91d79d6a4e857c0dd2f551ffe284240c9f50027a5e857c031be1e02fd284240871ae0dda5e857c0e47cfb84fd284240f9ecca78a5e857c0ad6301b8fe284240e68f0eb4a7e857c065f382990029424009073186a8e857c0e939330bfe284240c360a351a6e857c002261532fc284240cf53782ba6e857c04976b691fc284240226c787aa5e857c08b7fe9fefb284240d5b727a3a5e857c0e5caea67fb2842402fd8b221a4e857c0fd6e151ffa28424011bf0754a4e857c039735996f9284240d04543c6a3e857c01ba26538f9284240415d4997a3e857c02d978dcef92842408324fd07a2e857c04b40a77bf8284240018e9834a1e857c014f36217fb28424054ba055ca1e857c0e59cd843fb284240c014d4a6a0e857c0374d4464fd284240795105ed9fe857c041c17bfdff2842406140e54e9fe857c09aa4e83702294240a9c1340c9fe857c0b8bd9305022942406ef13a2c9ee857c0632992af04294240",-95.63497593,36.32028918)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]:  # front floor 1
        if abs(t-0.5)>0.6/11: s.win(F,t,1.05,0.95,3.85)
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Lf,t,0.95,0.95,3.85); s.win(Rt,t,0.95,0.95,3.85)  # sides floor 1
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Bk,t,0.95,0.95,3.85)  # rear floor 1
    for t in [0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955]:  # front floor 2
        s.win(F,t,1.05,5.35,8.25)
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Lf,t,0.95,5.35,8.25); s.win(Rt,t,0.95,5.35,8.25)  # sides floor 2
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(Bk,t,0.95,5.35,8.25)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,8.350000000000001,8.75,mat="trim",off=0.08)  # cornice/string band
    s.band(U0,U1,V0,V1,11.049999999999999,11.549999999999999,mat="trim",off=0.1)  # parapet coping
    s.box(CU-7.00,CU+7.00,V1,V1+2.4,0,0.35,mat="trim")  # portico platform
    for i in range(4): s.column(CU-7.00+14.00*(i+0.5)/4,V1+2.05,0.35,8.100000000000001,0.17,mat="trim")
    s.box(CU-7.30,CU+7.30,V1-0.1,V1+2.5,8.100000000000001,8.55,mat="trim")  # entablature
    s.roof_gable(CU-7.00,CU+7.00,V1,V1+2.4,8.55,11.2,axis="v",over=0.2)  # pediment
    s.cyl(CU,CV+ D*0.18,2.3,8.8,9.9,mat="wall",seg=14)  # dome drum
    s.cone(CU,CV+D*0.18,2.65,9.9,12.899999999999999,mat="accent",seg=14)  # dome
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 11.2m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
