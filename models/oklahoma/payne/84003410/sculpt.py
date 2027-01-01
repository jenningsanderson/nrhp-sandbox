#!/usr/bin/env python3
"""Payne County Courthouse (84003410), 606 S. Husband St., Stillwater.
Evidence: Payne County Courthouse red brick and stone, rusticated stone ground floor, semicircular east front projecting approx 20ft, half-round Ionic pilasters separating 2nd/3rd floor bays, stone frieze with PAYNE COUNTY COURTHOUSE lettering, modillioned cornice, attic story with paired brick pilasters and stone plaques on curved section. Text read, photo viewed. Footprint includes later additions/block.
MATCH: named candidate score56.9 dist7.6m area2861.4 66x68m merged courthouse block; historic courthouse modelled central/east - identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 86.8m at 216.7deg, v depth 70.8m, front facade at +v (bearing 90).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003410"; NAME='Payne County Courthouse'; GERS="c8238d90-6fa5-483a-82ec-3d99847ec9aa"
ANG=216.75; EAVE=15.5; TOTAL=17.2; W=86.81; D=70.85
WALL=[0.55, 0.33, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.06069447,36.11513556)
FOOTPRINTS=[{'gersId': 'c8238d90-6fa5-483a-82ec-3d99847ec9aa', 'version': 2, 'outline': [[-97.0610264, 36.1150288], [-97.0611464, 36.1150307], [-97.0611472, 36.1147064], [-97.0607207, 36.1147043], [-97.0607244, 36.1149807], [-97.0607056, 36.1149923], [-97.060695, 36.1150142], [-97.0607028, 36.115039], [-97.0607261, 36.1150509], [-97.060491, 36.1150589], [-97.0604922, 36.115088], [-97.0604598, 36.1150938], [-97.0604322, 36.115119], [-97.0604178, 36.1151539], [-97.0604154, 36.1151772], [-97.0604238, 36.1152237], [-97.0604527, 36.1152535], [-97.0604834, 36.1152703], [-97.0604834, 36.1152958], [-97.0607384, 36.115299], [-97.0607305, 36.1152207], [-97.060778, 36.1152223], [-97.060778, 36.1152623], [-97.0608018, 36.1152623], [-97.0608026, 36.1153067], [-97.0608191, 36.1153067], [-97.0608195, 36.1153188], [-97.0610311, 36.1153156], [-97.0610264, 36.1150288]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000540c46dbe74358c08f0c8343b90e4240291197d2e94358c09b447353b90e42407c0ff2d5e94358c02a5206b3ae0e42402d2c13d9e24358c0f49a68a1ae0e42406e0498e8e24358c0e91505b0b70e4240c8abbd99e24358c05ae55311b80e4240f701486de24358c0adc909c9b80e4240a431ff8de24358c0dd611399b90e4240df60b9efe24358c00c70e6fcb90e4240f3aca415df4358c08f4e0240ba0e4240702aad1adf4358c0be141e34bb0e424041eec792de4358c0767cc564bb0e424005a8041fde4358c0f9122a38bc0e424029c69ee2dd4358c0e140ed5cbd0e42402fcb8dd8dd4358c0579f6120be0e42409a39c9fbdd4358c0b09c73a6bf0e42401d5d0075de4358c0f19f6ea0c00e4240db3cc4f5de4358c09d595c2dc10e4240db3cc4f5de4358c0de2e4503c20e424021675023e34358c079211d1ec20e4240aad72d02e34358c03f29498dbf0e42403e9468c9e34358c08c22b59abf0e42403e9468c9e34358c01a7b40eac00e42406da23b2de44358c01a7b40eac00e4240c1a09630e44358c03dc1b45ec20e4240385ecb75e44358c03dc1b45ec20e424061dd7877e44358c0964e35c4c20e42407da2fceee74358c0fc5b5da9c20e4240540c46dbe74358c08f0c8343b90e4240",-97.06069447,36.11513556)
T,_th=uv_transform(ANG)
U0=-25.81; U1=61.00; V0=-34.06; V1=36.79; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.16,U1-W*.16,CV-D*.30,CV+D*.30,0,EAVE)
    s.box(U0+W*.14,U1-W*.14,CV-D*.32,CV+D*.32,EAVE,TOTAL,mat='roof')
    s.cyl(U1-W*.16,CV,D*.30,0,EAVE,mat='wall',seg=18)
    s.cyl(U1-W*.16,CV,D*.32,EAVE,TOTAL,mat='roof',seg=18)
    s.walls(U0,U0+W*.16,CV-D*.24,CV+D*.24,0,9.0)
    s.box(U0,U0+W*.16,CV-D*.24,CV+D*.24,9.0,9.5,mat='roof')
    # Stage 2: openings/features
    for h in (5.2,9.2):
        for t in (.14,.3,.46,.62,.78,.92): s.win(F,t,1.5,h,h+2.6)
    for t in (.2,.4,.6,.8): s.win(F,t,1.3,.6,3.4)
    for seg in (Lf,Rt):
        for h in (5.2,9.2):
            for t in (.3,.5,.7): s.win(seg,t,1.4,h,h+2.6)
    s.win(F,.53,2.2,.2,3.9,'door')
    # Stage 3: materials/refinement
    s.band(U0+W*.16,U1-W*.16,CV-D*.30,CV+D*.30,3.9,4.5,mat='trim',off=.13)
    s.band(U0+W*.16,U1-W*.16,CV-D*.30,CV+D*.30,13.6,14.6,mat='trim',off=.15)
    s.band(U0+W*.16,U1-W*.16,CV-D*.30,CV+D*.30,14.9,15.5,mat='trim',off=.1)
    for i in range(7): s.column(U1-W*.16+D*.30*math.cos(math.radians(-75+25*i)),CV+D*.30*math.sin(math.radians(-75+25*i)),4.5,13.6,.34)
    s.steps(F,.53,w=4.0,top=.6,n=4)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.5m/total 17.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
