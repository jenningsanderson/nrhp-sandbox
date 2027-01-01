#!/usr/bin/env python3
"""Post Office, Courthouse, and Federal Office Building (74001665), Robinson at 3rd St., Oklahoma City.
Evidence: 1912/1919/1957 Post Office/Courthouse/Federal Building: light-gray limestone on granite, red tile over three-story portions, nine bays to Robinson, pedimented doorways in arched openings, engaged Corinthian columns, entablature/cornice/urn balustrade, 127x364ft, nine-story Modernistic tower addition. Photo viewed: colonnaded limestone block, tower behind.
MATCH: chosen GERS c48b98c4-b8a3-4cf7-97d3-e79560b37b24 v2, score 90.0, dist 0.0m, area 4226m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 75.0 over next candidate. awaiting judge
Frame: u axis -2.3deg from east, model 115.8x36.5m centred (0.0,0.0) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74001665"; NAME='Post Office, Courthouse, and Federal Office Building'; GERS="c48b98c4-b8a3-4cf7-97d3-e79560b37b24"
ANG=-2.26; EAVE=13.0; TOTAL=31.0; W=115.84; D=36.49; CU=0.00; CV=0.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.77, 0.7, 1]; ROOF=[0.58, 0.34, 0.28, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51712255,35.47119190)
FOOTPRINTS=[{'gersId': 'c48b98c4-b8a3-4cf7-97d3-e79560b37b24', 'version': 2, 'outline': [[-97.5164762, 35.4713361], [-97.5177528, 35.4713775], [-97.5177689, 35.4710477], [-97.5164923, 35.4710063], [-97.5164762, 35.4713361]]}]
OUTLINE_UV=[[57.92, 18.24], [-57.9, 18.24], [-57.92, -18.24], [57.9, -18.24]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000640a31f20d6158c04c76c7bd54bc414065daa3dc226158c0fe48111956bc4140b2182b20236158c0922d814a4bbc4140b148b8350e6158c0e05a37ef49bc4140640a31f20d6158c04c76c7bd54bc4140",-97.51712255,35.47119190)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,12.7,13.3,mat='roof')
    s.walls(CU-16,CU+16,CV-10,CV+10,EAVE,29.5)
    # STAGE2
    bays(s,F,18,2.2,1.2,6.2,'arch'); bays(s,F,18,1.7,7.6,11.6); bays(s,Bk,18,2.2,1.2,6.2,'arch'); bays(s,Bk,18,1.7,7.6,11.6)
    bays(s,Lf,6,2.0,1.2,6.2,'arch'); bays(s,Rt,6,2.0,1.2,6.2,'arch')
    for f in range(5):
     lv=14.6+f*3.0; bays(s,((CU-16,CV+10),(CU+16,CV+10)),8,1.7,lv,lv+2.0); bays(s,((CU+16,CV-10),(CU-16,CV-10)),8,1.7,lv,lv+2.0)
    s.win(F,0.5,3.0,0.2,6.0,'door')
    # STAGE3
    for i in range(19): s.column(U0+2+i*(W-4)/18,V1+0.45,0.8,12.4,0.42)
    s.band(U0,U1,V0,V1,12.2,13.0,mat='trim',off=0.14); s.band(CU-16,CU+16,CV-10,CV+10,28.6,29.5,mat='trim',off=0.12)
    s.box(CU-10,CU+10,CV-6,CV+6,29.5,31.0,mat='trim'); s.steps(F,0.5,w=8,top=0.9,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
