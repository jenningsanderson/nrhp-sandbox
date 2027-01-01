#!/usr/bin/env python3
"""Lincoln Park Bathhouse (16000620), 2000 Remington Place, Oklahoma City.
Evidence: 1935 CCC Lincoln Park Bathhouse, rusticated stone+wood, one-story with two-story tower, side-gable main roof + pyramidal middle/tower, exposed rafter tails, centre section with gable-front arched entry, angled one-story wings north and southwest. Nomination photo viewed: red stone, steep shingle hip/gable.
MATCH: chosen GERS b5eea38c-e53c-4948-81e4-ffe83ad58e95 v1, score 90.0, dist 0.0m, area 355m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'], margin 69.1 over next candidate. awaiting judge; angled wings approximated by footprint prism
Frame: u axis 80.8deg from east, model 43.9x17.9m centred (0.0,1.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000620"; NAME='Lincoln Park Bathhouse'; GERS="b5eea38c-e53c-4948-81e4-ffe83ad58e95"
ANG=80.82; EAVE=4.4; TOTAL=8.6; W=43.87; D=17.91; CU=0.02; CV=1.04
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.55, 0.38, 0.28, 1]; ROOF=[0.35, 0.32, 0.28, 1]; ACCENT=[0.45, 0.32, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-97.47085241,35.51899262)
FOOTPRINTS=[{'gersId': 'b5eea38c-e53c-4948-81e4-ffe83ad58e95', 'version': 1, 'outline': [[-97.4708486, 35.5191933], [-97.4709294, 35.519169], [-97.4708654, 35.5190349], [-97.4709046, 35.5190405], [-97.4709113, 35.5189971], [-97.4709153, 35.5189712], [-97.4708967, 35.5189689], [-97.4709295, 35.5188026], [-97.4708618, 35.518793], [-97.4708338, 35.5189423], [-97.4707753, 35.5189349], [-97.4707684, 35.5189789], [-97.4707648, 35.519002], [-97.4707963, 35.519006], [-97.470785, 35.5190547], [-97.4708486, 35.5191933]]}]
OUTLINE_UV=[[21.95, 3.2], [18.13, 10.0], [4.43, 1.91], [4.47, 5.51], [-0.36, 5.35], [-3.25, 5.25], [-3.23, 3.54], [-21.85, 3.54], [-21.92, -2.68], [-5.22, -2.55], [-5.18, -7.92], [-0.28, -7.76], [2.29, -7.67], [2.27, -4.78], [7.75, -4.93]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000083972a62225e58c0b2e611ed74c2414065ee10b5235e58c06b0c3a2174c241405974a1a8225e58c0c77d50bc6fc241404d220c4d235e58c056664aeb6fc2414047342669235e58c0039c397f6ec24140e82bed79235e58c06fc8f5a56dc24140d692e92b235e58c00f92aa926dc241402f4e7cb5235e58c0360aa41f68c24140e2fb8799225e58c066321ccf67c241407d361724225e58c0698187b36cc24140ef50b92e215e58c0632074756cc24140607fc811215e58c033688de66dc24140e906af02215e58c0804754a86ec24140fbe4cd86215e58c0c136e2c96ec24140a29c6857215e58c0e4aa686270c2414083972a62225e58c0b2e611ed74c24140",-97.47085241,35.51899262)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.prism(OUTLINE_UV,0,EAVE)
    s.roof_hip(U0+6,U1-6,V0+1,V1-1,EAVE,6.8,5.0)
    # STAGE2
    bays(s,F,8,1.0,1.3,3.4); bays(s,Bk,8,1.0,1.3,3.4); bays(s,Lf,3,1.0,1.3,3.4); bays(s,Rt,3,1.0,1.3,3.4)
    s.win(F,0.5,1.9,0.1,3.3,'arch')
    # STAGE3
    s.walls(CU-3.2,CU+3.2,CV-3.2,CV+3.2,EAVE,7.0); s.pyramid(CU,CV,3.9,3.9,7.0,8.6)
    bays(s,((CU-3.2,CV+3.2),(CU+3.2,CV+3.2)),2,0.9,5.0,6.6)
    s.box(CU-2.6,CU+2.6,V1-0.5,V1+1.4,0,3.9,mat='wall'); s.roof_gable(CU-2.6,CU+2.6,V1-0.5,V1+1.4,3.9,5.1,axis='v',over=0.3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
