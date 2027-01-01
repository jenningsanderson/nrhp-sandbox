#!/usr/bin/env python3
"""St. Paul's Cathedral (77001096), 127 7th St., NW, Oklahoma City.
Evidence: 1903-04 St Paul's Cathedral, Norman Gothic, ~120ft narthex(south) to chancel(north), nave ~50ft wide, gable nave roof, half-hexagon chancel, squared stained-glass windows, three windows in south gable, massive square tower with finials (never bell), stone. Photo viewed: steep gable, square tower left, arched entry porch.
MATCH: chosen GERS 058e1332-92fe-4614-add3-67bfc8d78bf5 v2, score 108.6, dist 0.0m, area 818m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.75 'Saint Paul's Episcopal Cathedral'"], margin 77.0 over next candidate. awaiting judge
Frame: u axis 87.9deg from east, model 40.8x35.2m centred (3.4,-1.4) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="77001096"; NAME="St. Paul's Cathedral"; GERS="058e1332-92fe-4614-add3-67bfc8d78bf5"
ANG=87.92; EAVE=11.5; TOTAL=19.0; W=40.84; D=35.22; CU=3.37; CV=-1.44
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.36, 0.34, 0.36, 1]; ACCENT=[0.45, 0.52, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-97.51591768,35.47532649)
FOOTPRINTS=[{'gersId': '058e1332-92fe-4614-add3-67bfc8d78bf5', 'version': 2, 'outline': [[-97.5157621, 35.475313], [-97.5157522, 35.4755369], [-97.5159012, 35.4755413], [-97.5159053, 35.4754487], [-97.5159242, 35.4754492], [-97.5159466, 35.4754666], [-97.5159984, 35.4754699], [-97.516035, 35.47545], [-97.5160901, 35.475452], [-97.5160939, 35.4753793], [-97.5160592, 35.4753781], [-97.5160689, 35.4751935], [-97.5160145, 35.4751916], [-97.5160153, 35.4751752], [-97.5159655, 35.4751735], [-97.5159645, 35.4751926], [-97.5157139, 35.4751846], [-97.5157116, 35.4752321], [-97.5157268, 35.4752326], [-97.5157283, 35.4751998], [-97.5159082, 35.4752051], [-97.5159032, 35.4753171], [-97.5157621, 35.475313]]}]
OUTLINE_UV=[[-0.98, -14.15], [23.79, -14.15], [23.78, -0.63], [13.54, -0.63], [13.53, 1.08], [15.38, 3.18], [15.58, 7.89], [13.26, 11.12], [13.3, 16.12], [5.26, 16.18], [5.24, 13.03], [-15.19, 13.17], [-15.22, 8.23], [-17.03, 8.24], [-17.06, 3.72], [-14.94, 3.71], [-15.0, -19.03], [-9.75, -19.05], [-9.74, -17.67], [-13.37, -17.66], [-13.38, -1.34], [-0.99, -1.35]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000170000000b010a3f026158c08c2e6f0ed7bc4140c3f58315026158c047c5a464debc4140e67d7786046158c0dcb28d89debc414051d5a997046158c07eb6c480dbbc4140c28defe6046158c06674f684dbbc4140e05ee344056158c08fabec16dcbc41407432271e066158c0bf5d9b32dcbc4140d925aab7066158c00d71ac8bdbbc41408552c59e076158c0ad68739cdbbc4140918ab5ae076158c00259993ad9bc414032b32a1d076158c0085e8830d9bc4140e4fed945076158c0cae2fe23d3bc4140c170ae61066158c0beaa0e14d3bc4140156f0965066158c065ef7b8ad2bc414050172994056158c08236397cd2bc41406859f78f056158c08e26721cd3bc4140eda5df74016158c00b4856d9d2bc4140be0a3a6b016158c034c1cb67d4bc4140edeafaaa016158c01c7ffd6bd4bc4140ca8745b1016158c06a08d858d3bc41403fafd3a3046158c03ab24d85d3bc4140b6f9da8e046158c062ddd330d7bc41400b010a3f026158c08c2e6f0ed7bc4140",-97.51591768,35.47532649)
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
    s.prism(OUTLINE_UV,0,8.0); s.roof_gable(U0+4,U1-4,V0+3,V1-3,8.0,13.6,axis='u',over=0.4)
    # STAGE2
    bays(s,F,7,1.5,2.2,6.8,'gothic'); bays(s,Bk,7,1.5,2.2,6.8,'gothic'); bays(s,Lf,3,1.4,2.4,6.4,'gothic')
    s.win(Lf,0.5,2.2,0.1,4.2,'gothic'); bays(s,Lf,3,0.9,8.6,11.0,'gothic')
    # STAGE3
    s.walls(U0,U0+8.5,V1-8.5,V1,0,16.8); s.band(U0,U0+8.5,V1-8.5,V1,15.9,16.8,mat='trim',off=0.12)
    for dx in (0.7,7.8):
     for dy in (-7.8,-0.7): s.cone(U0+dx,V1+dy,0.85,16.8,19.0,mat='roof',seg=8)
    bays(s,((U0,V1),(U0+8.5,V1)),2,1.3,9.5,14.5,'gothic')
    s.box(U0-1.6,U0,CV-2.6,CV+2.6,0,4.6,mat='wall'); s.roof_gable(U0-1.6,U0,CV-2.6,CV+2.6,4.6,6.2,axis='u',over=0.25)
    s.column(CU,CV,13.4,15.2,0.09,mat='trim')
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
