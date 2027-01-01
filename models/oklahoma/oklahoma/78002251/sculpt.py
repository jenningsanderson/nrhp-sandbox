#!/usr/bin/env python3
"""Sinopoulo, John, House (78002251), 4000 N. Kelley, Oklahoma City.
Evidence: 1915-19 Sinopoulo House 'Sundial', Mediterranean villa 14 rooms/four levels, two-story 32x47ft core N-S, stone balustraded terrace south, soaring two-story arched stained-glass doorway south, west vestibule under carport+bedroom+1929 studio, east conservatory half-dome, stucco/finials/red tile/bracketed eaves/balconies.
MATCH: chosen GERS 46835f72-64a9-4164-a277-106934557215 v2, score 39.4, dist 30.6m, area 464m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['polygon-overlap 1.00 of footprint'], margin -15.1 over next candidate. identity_held: rejected 24m2 nearest; chose 464m2 footprint within NRHP polygon by size/form convergence. Awaiting judge.
Frame: u axis 80.8deg from east, model 33.9x28.3m centred (4.2,3.5) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002251"; NAME='Sinopoulo, John, House'; GERS="46835f72-64a9-4164-a277-106934557215"
ANG=80.84; EAVE=8.6; TOTAL=11.2; W=33.94; D=28.34; CU=4.17; CV=3.49
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.34, 0.26, 1]; ACCENT=[0.55, 0.42, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-97.49356002,35.51183567)
FOOTPRINTS=[{'gersId': '46835f72-64a9-4164-a277-106934557215', 'version': 2, 'outline': [[-97.4935931, 35.5120337], [-97.4936198, 35.511898], [-97.4935927, 35.5118945], [-97.4935949, 35.5118833], [-97.4937441, 35.5119028], [-97.4937579, 35.5118331], [-97.493673, 35.511822], [-97.493686, 35.5117558], [-97.4935664, 35.5117402], [-97.4935704, 35.5117198], [-97.4934835, 35.5117084], [-97.4934767, 35.5117429], [-97.4934574, 35.5117544], [-97.4934523, 35.511776], [-97.4934681, 35.5117947], [-97.4934916, 35.5117983], [-97.4934853, 35.5118258], [-97.4935008, 35.511844], [-97.4935339, 35.5118483], [-97.4935252, 35.5118922], [-97.4935364, 35.5118937], [-97.4935109, 35.5120229], [-97.4935931, 35.5120337]]}]
OUTLINE_UV=[[21.13, 6.45], [5.94, 6.45], [5.95, 3.96], [4.69, 3.96], [4.67, 17.65], [-3.14, 17.66], [-3.12, 9.87], [-10.53, 9.86], [-10.51, -1.11], [-12.79, -1.11], [-12.79, -9.09], [-8.92, -9.09], [-7.39, -10.61], [-4.96, -10.69], [-3.15, -8.94], [-3.09, -6.78], [0.0, -6.86], [1.76, -5.15], [1.75, -2.11], [6.67, -2.12], [6.67, -1.09], [21.14, -1.1]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001700000000828307975f58c096f9fd518ac141401e6a8077975f58c0a471a8df85c14140d602d605975f58c04a404cc285c141403c3e100f975f58c02d6f586485c14140f385da80995f58c08c5dec0786c141401129bcba995f58c051c13cbf83c14140c47aa356985f58c0c9af1f6283c141408e1f2a8d985f58c0e844cc3681c14140e3998697965f58c03586efb380c1414083914da8965f58c09bdbce0880c141406667d13b955f58c0548b2da97fc14140a2f54b1f955f58c0e8ba95ca80c1414007be58ce945f58c0c4ca0d2b81c14140b4a8f4b8945f58c058703fe081c14140a2c739fb945f58c011621d7d82c1414072b6ca5d955f58c0ff52509b82c14140a2235e43955f58c0e01f008283c1414031236184955f58c0b153ac1a84c14140e9fd350f965f58c0b081be3e84c141401e70b8ea955f58c0eb0901af85c14140ad58b219965f58c0a44396bb85c141400deebdae955f58c0cb2665f789c1414000828307975f58c096f9fd518ac14140",-97.49356002,35.51183567)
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
    s.prism(OUTLINE_UV,0,EAVE); s.roof_hip(U0+2,U1-2,V0+2,V1-2,EAVE,10.6,6.0,over=0.5)
    # STAGE2
    for lv in (1.3,4.9): bays(s,F,7,1.2,lv,lv+2.1,'arch'); bays(s,Bk,7,1.2,lv,lv+2.1,'arch'); bays(s,Lf,6,1.2,lv,lv+2.1,'arch'); bays(s,Rt,6,1.2,lv,lv+2.1,'arch')
    s.win(Lf,0.5,2.6,0.2,6.8,'gothic')
    # STAGE3
    s.box(U0-2.6,U0,CV-7,CV+7,0.5,1.1,mat='trim'); s.rail(((U0-2.6,CV-7),(U0-2.6,CV+7)),1.1,2.0,n=14)  # south terrace/balustrade (frame approx)
    s.cyl(U1-3,CV,3.4,0,5.2,mat='accent',seg=12); s.cone(U1-3,CV,3.7,5.2,7.4,mat='accent',seg=12)  # conservatory half-dome
    for dx,dy in ((-8,-6),(8,-6),(-8,6),(8,6)): s.cone(CU+dx,CV+dy,0.55,10.2,11.4,mat='trim',seg=8)  # finials
    s.chimney(CU-5,CV+4,9.6,11.6,0.85)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
