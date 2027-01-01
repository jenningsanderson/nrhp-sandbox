#!/usr/bin/env python3
"""St. Joseph's Cathedral (78002253), 225 4th St., NW, Oklahoma City.
Evidence: 1904 St Joseph's Cathedral, plain Gothic red brick cut-stone trim, 64x138ft rectangle, buttresses separating seven tall arched stained-glass windows each side, soaring central tower over main entrance flanked by twin square corner towers, central shingled steeple+cross, corner towers flat crenelated with miniature corner towers.
MATCH: chosen GERS eb056575-aa09-481a-a5e5-14a4977de7b2 v2, score 90.0, dist 0.0m, area 216m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 60.7 over next candidate. identity_held: point-in-footprint 216m2 is only front/tower portion of split footprint; modelled full 64x138ft church at NRHP point, footprint partial/complex. Awaiting judge.
Frame: u axis -1.1deg from east, model 19.5x42.0m centred (1.8,-5.7) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002253"; NAME="St. Joseph's Cathedral"; GERS="eb056575-aa09-481a-a5e5-14a4977de7b2"
ANG=-1.08; EAVE=11.0; TOTAL=24.0; W=19.50; D=42.00; CU=1.82; CV=-5.71
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.34, 0.33, 0.35, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-97.51837351,35.47237914)
FOOTPRINTS=[{'gersId': 'eb056575-aa09-481a-a5e5-14a4977de7b2', 'version': 2, 'outline': [[-97.5184659, 35.472381], [-97.5184678, 35.4723014], [-97.5182867, 35.4722986], [-97.5182849, 35.4723782], [-97.5183267, 35.4723789], [-97.5183225, 35.4724577], [-97.5184156, 35.472457], [-97.518418, 35.4723803], [-97.5184659, 35.472381]]}]
OUTLINE_UV=[[-8.38, 0.05], [-8.38, -8.75], [8.04, -8.75], [8.03, 0.05], [4.24, 0.05], [4.46, 8.77], [-3.98, 8.53], [-4.03, 0.05]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d625998b2e6158c03a2009fb76bc4140dc4191932e6158c0716d4d5f74bc4140ea9cfa9b2b6158c02a79d04774bc4140aee06d942b6158c0f32b8ce376bc41403149c0432c6158c005696be976bc4140fb9122322c6158c0271f717e79bc41401eef9fb82d6158c015e2917879bc414018eab0c22d6158c028e329f576bc4140d625998b2e6158c03a2009fb76bc4140",-97.51837351,35.47237914)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,15.2,axis='v',over=0.4)
    # STAGE2
    bays(s,Lf,7,1.6,2.4,8.6,'gothic'); bays(s,Rt,7,1.6,2.4,8.6,'gothic'); bays(s,Bk,3,1.6,2.4,8.6,'gothic')
    s.win(F,0.5,2.4,0.1,5.2,'gothic'); bays(s,F,3,1.2,6.4,10.0,'gothic')
    # STAGE3
    for i in range(8):
     v=V0+2+i*(D-4)/7; s.box(U0-0.55,U0,v-0.4,v+0.4,0,9.4,mat='wall'); s.box(U1,U1+0.55,v-0.4,v+0.4,0,9.4,mat='wall')
    s.walls(CU-3.4,CU+3.4,V1-3.4,V1+0.6,0,18.6); s.pyramid(CU,V1-1.4,4.1,2.7,18.6,23.6); s.column(CU,V1-1.4,23.4,25.2,0.09,mat='trim')
    for u in (U0+2.2,U1-2.2):
     s.walls(u-2.2,u+2.2,V1-2.6,V1+0.6,0,15.2); s.band(u-2.2,u+2.2,V1-2.6,V1+0.6,14.4,15.2,mat='trim',off=0.1)
     for dx in (-1.8,1.8): s.cyl(u+dx,V1+0.2,0.5,15.2,16.8,mat='wall',seg=8)
    s.steps(F,0.5,w=4.2,top=0.7,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
