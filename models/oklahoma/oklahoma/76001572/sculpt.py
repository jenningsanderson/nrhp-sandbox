#!/usr/bin/env python3
"""Oklahoma State Capitol (76001572), 22nd St. and Lincoln Blvd., Oklahoma City.
Evidence: 1917 Oklahoma State Capitol as nominated: six stories+basement, cross plan with pedimented central pavilions front/rear, low central tower base of never-built dome, E-W section ~472x136ft, N-S ~304x88ft, Georgia granite to 2nd floor, Indiana limestone above, Corinthian porticoes N/S, pilasters E/W. Photo viewed pre-dome.
MATCH: chosen GERS 3b945de3-9260-4c8b-9c2c-95843ba102bf v3, score 115.0, dist 0.0m, area 6899m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Oklahoma State Capitol'"], margin 102.0 over next candidate. awaiting judge; modelled as nominated (domeless) - 2002 dome/statue not in nomination evidence
Frame: u axis -0.1deg from east, model 130.0x92.8m centred (-0.3,1.5) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001572"; NAME='Oklahoma State Capitol'; GERS="3b945de3-9260-4c8b-9c2c-95843ba102bf"
ANG=-0.06; EAVE=21.0; TOTAL=27.0; W=129.99; D=92.79; CU=-0.27; CV=1.54
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.7, 0.66, 0.6, 1]; TEXTURE="ashlar"
ANCHOR=(-97.50333036,35.49219204)
FOOTPRINTS=[{'gersId': '3b945de3-9260-4c8b-9c2c-95843ba102bf', 'version': 3, 'outline': [[-97.5035226, 35.4924075], [-97.5040136, 35.4924083], [-97.5040138, 35.4923294], [-97.5040499, 35.4923295], [-97.5040506, 35.4920878], [-97.5040119, 35.4920878], [-97.5040121, 35.49201], [-97.5035208, 35.492009], [-97.5035208, 35.4919918], [-97.5034799, 35.4919917], [-97.5034805, 35.4917867], [-97.5033311, 35.4917864], [-97.5031842, 35.4917861], [-97.5031836, 35.4919974], [-97.503136, 35.4919973], [-97.503136, 35.4920082], [-97.5026498, 35.4920076], [-97.5026496, 35.4920908], [-97.5026165, 35.4920908], [-97.5026161, 35.4923201], [-97.5026465, 35.4923201], [-97.5026464, 35.4924027], [-97.5031391, 35.4924031], [-97.5031391, 35.4924144], [-97.5031848, 35.4924145], [-97.5031845, 35.4926255], [-97.5034688, 35.4926258], [-97.5034691, 35.4924194], [-97.5035226, 35.4924195], [-97.5035226, 35.4924075]]}]
OUTLINE_UV=[[-17.45, 23.8], [-61.95, 23.84], [-61.96, 15.12], [-65.23, 15.13], [-65.27, -11.59], [-61.76, -11.58], [-61.77, -20.18], [-17.24, -20.25], [-17.24, -22.15], [-13.53, -22.16], [-13.56, -44.82], [-0.02, -44.84], [13.29, -44.86], [13.32, -21.5], [17.64, -21.51], [17.64, -20.3], [61.7, -20.33], [61.71, -11.13], [64.71, -11.13], [64.72, 14.22], [61.97, 14.22], [61.97, 23.35], [17.31, 23.35], [17.31, 24.6], [13.17, 24.6], [13.17, 47.93], [-12.6, 47.94], [-12.6, 25.12], [-17.45, 25.13]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001e00000000f3dab6396058c00e677e3507bf41404f2f42c2416058c0b563343c07bf4140e4ee18c3416058c0feed57a604bf41405503835a426058c092ad2ea704bf4140dea1725d426058c05be1a7bbfcbe4140ded220bb416058c05be1a7bbfcbe41407392f7bb416058c009a7052ffabe4140c5364eaf396058c0392ba226fabe4140c5364eaf396058c039735996f9be4140602cc203396058c0a4b38295f9be41401e6b4606396058c0cb8dd8ddf2be4140d263a593366058c00d4f54dbf2be41404bb7802b346058c04e10d0d8f2be41408c78fc28346058c0c85b53c5f9be41402d5c5661336058c0339c7cc4f9be41402d5c5661336058c0922eec1ffabe4140d215116a2b6058c015b1e31afabe41403d563a692b6058c0cc54d2d4fcbe4140857b65de2a6058c0cc54d2d4fcbe41405bfcb7dc2a6058c0ec54545804bf4140babc395c2b6058c0ec54545804bf4140f05cce5b2b6058c0267b3a0d07bf4140b0f5566e336058c07979951007bf4140b0f5566e336058c02c0a606f07bf414009f6042e346058c0c1c9367007bf4140aad6c22c346058c07cd6355a0ebf41409ba333d5386058c03a15ba5c0ebf4140fbc275d6386058c03e75519907bf414000f3dab6396058c0d234289a07bf414000f3dab6396058c00e677e3507bf4140",-97.50333036,35.49219204)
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
    s.prism(OUTLINE_UV,0,EAVE,cap='roof')
    # STAGE2
    for lv in (3.0,8.0,13.0,17.5): bays(s,F,20,1.7,lv,lv+3.0); bays(s,Bk,20,1.7,lv,lv+3.0); bays(s,Lf,12,1.7,lv,lv+3.0); bays(s,Rt,12,1.7,lv,lv+3.0)
    bays(s,Bk,5,2.4,0.6,6.4,'arch')
    # STAGE3
    s.cyl(CU,CV,13.5,EAVE,24.6,mat='wall',seg=16); s.cyl(CU,CV,10.5,24.6,27.0,mat='trim',seg=16)  # low central tower/dome base as nominated
    for i in range(9): s.column(CU-12+i*3,V0-1.6,1.0,17.5,0.55); s.column(CU-12+i*3,V1+1.6,1.0,17.5,0.55)
    s.box(CU-15,CU+15,V0-3.2,V0,17.5,19.4,mat='trim'); s.box(CU-15,CU+15,V1,V1+3.2,17.5,19.4,mat='trim')
    s.band(U0,U1,V0,V1,6.6,7.4,mat='accent',off=0.1); s.band(U0,U1,V0,V1,19.8,21.0,mat='trim',off=0.13)
    s.steps(Bk,0.5,w=12,top=1.0,n=5)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
