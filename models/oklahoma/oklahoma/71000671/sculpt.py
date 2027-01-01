#!/usr/bin/env python3
"""Old North Tower, Central State College (71000671), 400 E. Hurd St., Central State College campus, Edmond.
Evidence: Old North Tower, Central State College (UCO): 1892 three-story square pressed-red-brick core+basement, 1894 tower+wings of native red sandstone, slate roof, 32096sqft gross. Photo viewed: stone wings, central crenellated tower, steep gables, arched entry.
MATCH: chosen GERS 1269bd53-496c-4d5a-b452-8c79c1860b80 v2, score 19.8, dist 20.2m, area 836m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 20.2m'], margin 2.3 over next candidate. identity_held: nearest named footprint 'Evans Hall' 20.2m, score 19.8, size/form converge; assumptive match. Awaiting judge.
Frame: u axis 83.4deg from east, model 46.3x18.2m centred (0.0,-0.1) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="71000671"; NAME='Old North Tower, Central State College'; GERS="1269bd53-496c-4d5a-b452-8c79c1860b80"
ANG=83.39; EAVE=12.5; TOTAL=17.5; W=46.33; D=18.20; CU=0.01; CV=-0.06
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.55, 0.34, 0.28, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.78, 0.7, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-97.47383652,35.65626452)
FOOTPRINTS=[{'gersId': '1269bd53-496c-4d5a-b452-8c79c1860b80', 'version': 2, 'outline': [[-97.4737091, 35.6564626], [-97.4739063, 35.6564822], [-97.4739653, 35.6560659], [-97.4737654, 35.6560474], [-97.4737091, 35.6564626]]}]
OUTLINE_UV=[[23.08, -8.93], [23.17, 9.04], [-23.15, 9.04], [-23.1, -9.16]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005314f93f515e58c008066bf706d4414093f7167b545e58c0fcb3d59b07d4414016bc8d72555e58c0aa42a8f7f9d341407dbe1c2c525e58c01bd0775cf9d341405314f93f515e58c008066bf706d44140",-97.47383652,35.65626452)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,15.6,axis='u',over=0.4)
    # STAGE2
    for lv in (1.6,5.4,9.2): bays(s,F,10,1.2,lv,lv+2.4,'arch'); bays(s,Bk,10,1.2,lv,lv+2.4,'arch'); bays(s,Lf,4,1.2,lv,lv+2.4,'arch'); bays(s,Rt,4,1.2,lv,lv+2.4,'arch')
    s.win(F,0.5,2.4,0.1,4.0,'arch')
    # STAGE3
    s.walls(CU-3.6,CU+3.6,V1-2.2,V1+1.4,0,16.4); s.band(CU-3.6,CU+3.6,V1-2.2,V1+1.4,15.6,16.4,mat='trim',off=0.12)
    for dx in (-3.2,3.2):
     for dy in (-1.8,1.0): s.box(CU+dx-0.45,CU+dx+0.45,V1+dy-0.45,V1+dy+0.45,16.4,17.5,mat='trim')
    bays(s,((CU-3.6,V1+1.4),(CU+3.6,V1+1.4)),2,1.1,9.2,12.2,'arch'); s.win(((CU-3.6,V1+1.4),(CU+3.6,V1+1.4)),0.5,1.2,13.2,15.2,'arch')
    s.steps(F,0.5,w=3.6,top=0.7,n=3)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
