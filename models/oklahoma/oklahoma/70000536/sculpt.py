#!/usr/bin/env python3
"""Overholser House (70000536), 405 Northwest 15th St., Oklahoma City.
Evidence: 1903 Overholser Mansion, three-story+basement Chateauesque, buff brick quoins, stone foundation, hipped clay-tile roof with gabled dormers each elevation (pediment/dentils/Ionic columns), eight-sided SE tower on east facade with stained-glass transoms, belt courses. Photos viewed: turret, wraparound porch, steep hip.
MATCH: chosen GERS 64202e86-b05a-4155-ae88-56f8a4f52b2c v2, score 90.0, dist 0.0m, area 406m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 73.7 over next candidate. awaiting judge
Frame: u axis -89.1deg from east, model 23.9x25.4m centred (0.6,-4.4) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="70000536"; NAME='Overholser House'; GERS="64202e86-b05a-4155-ae88-56f8a4f52b2c"
ANG=-89.15; EAVE=9.6; TOTAL=13.2; W=23.86; D=25.42; CU=0.63; CV=-4.35
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.55, 0.32, 0.26, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-97.51931182,35.48520079)
FOOTPRINTS=[{'gersId': '64202e86-b05a-4155-ae88-56f8a4f52b2c', 'version': 2, 'outline': [[-97.5193138, 35.4852885], [-97.5193137, 35.485303], [-97.5193451, 35.4853026], [-97.5193962, 35.485302], [-97.5193953, 35.485254], [-97.519501, 35.4852527], [-97.5194988, 35.4851317], [-97.5194665, 35.4851321], [-97.5194665, 35.4851164], [-97.5194395, 35.4851163], [-97.5194397, 35.4850868], [-97.5193668, 35.4850865], [-97.5193665, 35.4851283], [-97.5193249, 35.4851285], [-97.5193294, 35.4851497], [-97.5193257, 35.4851497], [-97.5193257, 35.4851649], [-97.5192969, 35.4851648], [-97.5192969, 35.4851587], [-97.5192858, 35.4851538], [-97.5192645, 35.4851537], [-97.5192547, 35.4851631], [-97.5192551, 35.4851802], [-97.5192611, 35.4851864], [-97.519261, 35.4851909], [-97.5192305, 35.4851908], [-97.5192303, 35.4852116], [-97.5192204, 35.4852116], [-97.5192203, 35.4852381], [-97.5192293, 35.4852382], [-97.5192277, 35.4852465], [-97.5192267, 35.4852549], [-97.5192265, 35.4852634], [-97.5192269, 35.4852718], [-97.519228, 35.4852802], [-97.5192298, 35.4852885], [-97.5192498, 35.4852883], [-97.5193138, 35.4852885]]}]
OUTLINE_UV=[[-9.7, -0.04], [-11.3, -0.0], [-11.3, -2.85], [-11.3, -7.48], [-5.99, -7.48], [-5.99, -17.06], [7.38, -17.06], [7.38, -14.13], [9.12, -14.16], [9.17, -11.71], [12.43, -11.78], [12.56, -5.17], [7.94, -5.08], [7.97, -1.3], [5.62, -1.68], [5.63, -1.34], [3.95, -1.32], [4.0, 1.29], [4.67, 1.28], [5.23, 2.28], [5.27, 4.21], [4.24, 5.11], [2.35, 5.11], [1.66, 4.57], [1.16, 4.59], [1.21, 7.35], [-1.08, 7.41], [-1.07, 8.3], [-4.0, 8.36], [-4.02, 7.54], [-4.94, 7.7], [-5.87, 7.8], [-6.8, 7.84], [-7.73, 7.81], [-8.66, 7.73], [-9.58, 7.58], [-9.59, 5.77]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002600000023d7f26f3c6158c0fd4ffeee1dbe41405877876f3c6158c04ad3a0681ebe41409ff53af33c6158c0f6d445651ebe4140ab2a8fc93d6158c079573d601ebe41408dccc8c53d6158c0682096cd1cbe4140514f1f813f6158c0d965aec21cbe4140eb13e5773f6158c05ee0a8cb18be414086376bf03e6158c0b2de03cf18be414086376bf03e6158c06b60504b18be41400a302c7f3e6158c0d6a0794a18be41409fef02803e6158c053dc025317be414034283f4e3d6158c0959d7e5017be4140d508fd4c3d6158c09a6e23af18be4140e75f819e3c6158c0c4edd0b018be41407c3661b13c6158c00595a76219be41403a5edca13c6158c00595a76219be41403a5edca13c6158c0645529e219be4140829a10293c6158c0cf9552e119be4140829a10293c6158c058ef26ae19be4140be1182fa3b6158c0db430c8519be4140535e2ba13b6158c04684358419be4140d6b210783b6158c0eddc0fd319be4140ff31be793b6158c058d581621abe414070a5e8923b6158c0643b84961abe4140a6457d923b6158c08de843bc1abe41407d2590123b6158c0f8286dbb1abe4140e865b9113b6158c0e6d1e8691bbe4140a05a33e83a6158c0e6d1e8691bbe4140d6fac7e73a6158c0f72235481cbe414000a8870d3b6158c08ce20b491cbe414059abd1063b6158c0ceffab8e1cbe414071ed9f023b6158c0a4dc22d51cbe4140dc2dc9013b6158c00f79701c1dbe414006ad76033b6158c0e555e7621dbe4140b8ca13083b6158c0bb325ea91dbe4140f486a00f3b6158c0fd4ffeee1dbe4140175d83633b6158c0d3d050ed1dbe414023d7f26f3c6158c0fd4ffeee1dbe4140",-97.51931182,35.48520079)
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
    s.prism(OUTLINE_UV,0,EAVE); s.roof_hip(U0+1,U1-1,V0+1,V1-1,EAVE,12.4,6.0)
    # STAGE2
    for lv in (1.4,4.8,8.0): bays(s,Bk,5,1.1,lv,lv+2.0); bays(s,F,5,1.1,lv,lv+2.0); bays(s,Lf,5,1.1,lv,lv+2.0); bays(s,Rt,5,1.1,lv,lv+2.0)
    s.win(Bk,0.55,1.9,0.4,3.4,'door')
    # STAGE3
    s.cyl(U1-2.6,V0+2.6,3.0,0,10.6,mat='wall',seg=8); s.cone(U1-2.6,V0+2.6,3.5,10.6,13.2,mat='roof',seg=8)
    for t in (0.25,0.5,0.75): s.dormer(U0+t*W,V0+2.2,'S',9.2,w=1.5,h=1.9,depth=1.6)
    s.band(U0,U1,V0,V1,4.3,4.65,mat='trim',off=0.08); s.chimney(CU-5,CV,11.0,13.4,0.9); s.chimney(CU+4,CV+3,11.0,13.4,0.9)
    s.box(U1-1,U1+2.2,V0+5,V1-4,3.2,3.5,mat='roof')
    for v in (V0+6,CV,V1-5): s.column(U1+2.0,v,0,3.2,0.13)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; pilaster/buttress strips at front corners and centre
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
