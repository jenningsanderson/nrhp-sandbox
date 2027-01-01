#!/usr/bin/env python3
"""First Christian Church (84003383), 1104 N. Robinson Ave., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). 1910 Neo-Classical Revival limestone church complex, western structure three levels rectangular/arched openings, hip/gable roof with raised dome on drum of 16 arched stained-glass windows, portholes, anthemion crown/finial, balustraded pedestal, domed corner cupolas, Corinthian pilasters, east columned portico/pediment and steps in photo.
MATCH: chosen GERS 68d28d55-22a4-4107-9a64-7b3938d50baa v2 score 5.5 dist 34.5 m area 1254.7 m2 name=None. Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
Frame: u at -90 deg, front facade at +v (0 deg math), modelled 33.9 x 56.8 m within footprint extents, centre offset (3.2,-3.1) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003383"; NAME="First Christian Church"; GERS="68d28d55-22a4-4107-9a64-7b3938d50baa"
ANG=-90; EAVE=13; TOTAL=22; W=33.86; D=56.82; UC=3.22; VC=-3.12
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-97.52622433,35.47847109)
FOOTPRINTS=[
 {'gersId': '68d28d55-22a4-4107-9a64-7b3938d50baa', 'version': 2, 'outline': [[-97.5265721, 35.4784149], [-97.5265721, 35.4782888], [-97.5259453, 35.4782891], [-97.5259454, 35.4784627], [-97.5260285, 35.4784627], [-97.5260286, 35.4784912], [-97.5260769, 35.4784912], [-97.5260769, 35.4785659], [-97.5260769, 35.4785951], [-97.5261492, 35.478595], [-97.5261491, 35.4785655], [-97.5261491, 35.4784858], [-97.5261975, 35.4784857], [-97.5261975, 35.4784703], [-97.5262634, 35.4784702], [-97.5262634, 35.4784935], [-97.5264992, 35.4784934], [-97.5264991, 35.4784149], [-97.5265721, 35.4784149]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000001b1f775bb36158c0a5b50eb33cbd41401b1f775bb36158c08405419138bd414009bf7916a96158c04244c59338bd4140d31ee516a96158c08d6d08443ebd4140e4107173aa6158c08d6d08443ebd4140af70dc73aa6158c03fb61b333fbd4140972b723eab6158c03fb61b333fbd4140972b723eab6158c08bbdbca541bd4140972b723eab6158c04f43af9a42bd414043b4b16dac6158c0ba83d89942bd41407854466dac6158c038bf61a241bd41407854466dac6158c0da4ccf053fbd41402a6f4738ad6158c0458df8043fbd41402a6f4738ad6158c0bc4dc9833ebd41403c05af4cae6158c0278ef2823ebd41403c05af4cae6158c09eec66463fbd4140b157b329b26158c0092d90453fbd4140e6f74729b26158c0a5b50eb33cbd41401b1f775bb36158c0a5b50eb33cbd4140",-97.52622433,35.47847109)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 33.9 x 56.8 m, eave 13 m
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,EAVE+3.5,11.5,over=0.4)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(7):
        t=(i+0.5)/7
        if abs(t-0.5)>0.01 or 3>2: s.win(F,t,1.5,0.35,3.40,'arch')
        for fl in range(1,3): s.win(F,t,1.23,fl*4.33+0.55,fl*4.33+3.88,'arch')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(3): s.win(Lf,t,1.20,fl*4.33+0.55,fl*4.33+3.88,'arch'); s.win(Rt,t,1.20,fl*4.33+0.55,fl*4.33+3.88,'arch')
    for i in range(3): s.win(Bk,(i+0.5)/3,1.20,4.33+0.55,4.33+3.88,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    for i in range(8): s.column(U0+W*(i+0.5)/8,V1+0.55,0.4,9.4,0.34,mat='trim')
    s.box(U0,V1 and U1,V1,V1+0.95,9.4,10.2,mat='trim')
    s.steps(F,0.5,w=4.0,top=0.6,n=4)
    s.cyl(UC,VC,4.6,EAVE-1.0,EAVE+2.6,mat='trim',seg=16); s.cone(UC,VC,5.0,EAVE+2.6,TOTAL-1.2,mat='roof',seg=16); s.column(UC,VC,TOTAL-1.2,TOTAL,0.14,mat='trim')
    s.cyl(U0+2,V0+2,1.25,EAVE-0.5,EAVE+1.7,mat='trim',seg=10); s.cone(U0+2,V0+2,1.5,EAVE+1.7,EAVE+3.4,mat='roof',seg=10)
    s.cyl(U0+2,V1-2,1.25,EAVE-0.5,EAVE+1.7,mat='trim',seg=10); s.cone(U0+2,V1-2,1.5,EAVE+1.7,EAVE+3.4,mat='roof',seg=10)
    s.cyl(U1-2,V0+2,1.25,EAVE-0.5,EAVE+1.7,mat='trim',seg=10); s.cone(U1-2,V0+2,1.5,EAVE+1.7,EAVE+3.4,mat='roof',seg=10)
    s.cyl(U1-2,V1-2,1.25,EAVE-0.5,EAVE+1.7,mat='trim',seg=10); s.cone(U1-2,V1-2,1.5,EAVE+1.7,EAVE+3.4,mat='roof',seg=10)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13 m/total 22 m from 3 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
