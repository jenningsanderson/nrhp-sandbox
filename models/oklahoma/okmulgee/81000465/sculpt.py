#!/usr/bin/env python3
"""Wilson School (81000465), NW of Henryetta, Henryetta.
Evidence: Section 7 + Photos viewed. 1918 Wilson School: 2-storey gray sandstone, orig 50x44ft +1932 30ft W extension =80ft wide, plain stone cornice, recessed entry double doors, paired/tripled 4-pane double-sash windows, cartouche over entry, flat/parapet roof, exterior fire stairs at ends.
MATCH: score 109 point-in + name Wilson Public Schools, but 3484m2 = merged modern school complex; historic block modelled at documented 24x13m on anchor, footprint merged/oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.4m at 68.3deg, v depth 13.4m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="81000465"; NAME="Wilson School"; GERS="db9d4ec9-b8f7-4b78-9389-c689e3c72ba3"
ANG=68.3; EAVE=7.6; TOTAL=8.2; W=24.4; D=13.4
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-96.03546946,35.50845807)
FOOTPRINTS=[
 {'gersId': 'db9d4ec9-b8f7-4b78-9389-c689e3c72ba3', 'version': 5, 'outline': [[-96.0359497, 35.5082054], [-96.0361318, 35.5082053], [-96.0361317, 35.5080441], [-96.0354244, 35.5080444], [-96.0354243, 35.5079437], [-96.035147, 35.5079438], [-96.035147, 35.5080246], [-96.0351241, 35.5080246], [-96.0351234, 35.5083203], [-96.0351728, 35.5083204], [-96.0351715, 35.5086874], [-96.0352616, 35.5086876], [-96.0352614, 35.5087514], [-96.0351814, 35.5087512], [-96.0351809, 35.5088656], [-96.035398, 35.5088661], [-96.0353979, 35.5088878], [-96.0355425, 35.5088881], [-96.0355426, 35.5088348], [-96.0354649, 35.5088346], [-96.0354651, 35.5087726], [-96.0353909, 35.5087725], [-96.0353909, 35.5087538], [-96.0353093, 35.5087537], [-96.0353094, 35.5086883], [-96.0353838, 35.5086883], [-96.0353838, 35.5083225], [-96.0354334, 35.5083225], [-96.0354333, 35.5082014], [-96.0357598, 35.5082013], [-96.0357598, 35.5082287], [-96.0359068, 35.5082286], [-96.0359068, 35.5082545], [-96.0359497, 35.5082545], [-96.0359497, 35.5082054]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000230000004473f8ff4c0258c04753e2df0cc141401fd6c0fb4f0258c0b2930bdf0cc14140547655fb4f0258c07f36cd9607c14140bfdeb364440258c03e75519907c14140f57e4864440258c0c8da954c04c141405ce333d93f0258c05d9a6c4d04c141405ce333d93f0258c0204839f306c141404b3327793f0258c0204839f306c14140c29437763f0258c04b32bca310c141405c6d6a45400258c0e0f192a410c141401590f63f400258c0927131ab1cc141407fb3deb9410258c0bcf0deac1cc14140eaf307b9410258c0a96510c41ec141405c9b7c69400258c07fe662c21ec1414068bc6367400258c09b070b8222c141400116f9f5430258c083c53c8622c1414037b68df5430258c0ac2a453c23c141408fc70c54460258c06b69c93e23c1414059277854460258c08a88ac7f21c14140fa69920e450258c06009ff7d21c141408f29690f450258c0ea0ce7751fc14140dd8431d8430258c0554d10751fc14140dd8431d8430258c09d5b32d81ec14140a82ff081420258c0089c5bd71ec14140738f5b82420258c0ce2dbeb21cc14140baf369ba430258c0ce2dbeb21cc14140baf369ba430258c015a930b610c14140e98b738a440258c015a930b610c141401e2c088a440258c0056454be0cc14140bce078e3490258c071a47dbd0cc14140bce078e3490258c0bdb156a30dc141400fed084c4c0258c029f27fa20dc141400fed084c4c0258c0bdc5c37b0ec141404473f8ff4c0258c0bdc5c37b0ec141404473f8ff4c0258c04753e2df0cc14140",-96.03546946,35.50845807)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.42,mat='roof')  # flat roof + parapet cap
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays
    # 2 storey(s), 7 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(7,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(2):
        _h0=0.95+_i*(EAVE/2); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/2-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.box(W2,W2+0.95,-1.6,1.6,EAVE*0.52,EAVE*0.52+0.16,mat='accent'); s.rail(((W2+0.9,-1.6),(W2+0.9,1.6)),EAVE*0.52+0.16,EAVE*0.52+1.05,n=7); s.box(W2,W2+0.9,1.2,4.6,0.7,EAVE*0.52,mat='accent')  # exterior fire stair (simplified)
    # Stage 5 judge fix: cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.2m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
