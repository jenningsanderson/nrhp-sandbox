#!/usr/bin/env python3
"""Oklahoma A&M College Dairy Barn (14001030), 2624 W. McElroy Rd., Stillwater.
Evidence: 1948 Dairy Barn/Dairy Palace brick+steel, central transverse gambrel structure 170x42ft two stories ridge 30ft, four connected gambrel wings 118x35ft ridge 30ft in cardinal directions, 50ft gambrel grain-elevator section, two large cement silos north wing east, numerous rolling doors and 4/2 hopper windows, eductor fans on crowns, rounded dormers south wing. Text read, photos embedded in Text PDF.
MATCH: point-in-footprint score90 area1448.2 cross-shaped footprint 67x48m matches central+four wings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 71.0m at 164.7deg, v depth 46.5m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="14001030"; NAME='Oklahoma A&M College Dairy Barn'; GERS="b5857d7a-df65-4285-9232-a511bec91a78"
ANG=164.70; EAVE=6.0; TOTAL=9.15; W=71.03; D=46.48
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-97.09223491,36.13169955)
FOOTPRINTS=[{'gersId': 'b5857d7a-df65-4285-9232-a511bec91a78', 'version': 4, 'outline': [[-97.0924258, 36.1317204], [-97.0924258, 36.1316793], [-97.0921764, 36.1316793], [-97.0921764, 36.1315623], [-97.092222, 36.1315623], [-97.092222, 36.1314821], [-97.0920423, 36.1314821], [-97.0920423, 36.1315861], [-97.0920771, 36.1315861], [-97.0920771, 36.1316814], [-97.0918438, 36.1316814], [-97.0918438, 36.1317941], [-97.0920932, 36.1317941], [-97.0920932, 36.1318894], [-97.0921898, 36.1318894], [-97.0921898, 36.1317984], [-97.0924634, 36.1317984], [-97.0924634, 36.1319154], [-97.0925841, 36.1319154], [-97.0925841, 36.1315861], [-97.0924661, 36.1315861], [-97.0924661, 36.1317204], [-97.0924258, 36.1317204]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000a013e74dea4558c0a71bcd36dc104240a013e74dea4558c0b48707deda104240a2ddd737e64558c0b48707deda104240a2ddd737e64558c07af18f08d7104240317e1af7e64558c07af18f08d7104240317e1af7e64558c034c1cb67d410424050166305e44558c034c1cb67d410424050166305e44558c0d90d36d0d7104240794d5997e44558c0d90d36d0d7104240794d5997e44558c0e93ea5efda104240c955d1c4e04558c0e93ea5efda104240c955d1c4e04558c023a70aa1de104240c68be0dae44558c023a70aa1de104240c68be0dae44558c033d879c0e110424096010c70e64558c033d879c0e110424096010c70e64558c023d51cc5de104240edc49bebea4558c023d51cc5de104240edc49bebea4558c05c6b949ae21042404b68dce5ec4558c05c6b949ae21042404b68dce5ec4558c0d90d36d0d710424046dfeef6ea4558c0d90d36d0d710424046dfeef6ea4558c0a71bcd36dc104240a013e74dea4558c0a71bcd36dc104240",-97.09223491,36.13169955)
T,_th=uv_transform(ANG)
U0=-34.45; U1=36.58; V0=-23.61; V1=22.88; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.18,U1-W*.18,CV-D*.16,CV+D*.16,0,EAVE)
    s.roof_gable(U0+W*.18,U1-W*.18,CV-D*.16,CV+D*.16,EAVE,8.0,axis='u',over=.3)
    s.roof_gable(U0+W*.18,U1-W*.18,CV-D*.09,CV+D*.09,7.8,TOTAL,axis='u',over=.2)
    s.walls(CU-W*.11,CU+W*.11,V0,CV-D*.14,0,EAVE)
    s.roof_gable(CU-W*.11,CU+W*.11,V0,CV-D*.14,EAVE,TOTAL,axis='v',over=.3)
    s.walls(CU-W*.11,CU+W*.11,CV+D*.14,V1,0,EAVE)
    s.roof_gable(CU-W*.11,CU+W*.11,CV+D*.14,V1,EAVE,TOTAL,axis='v',over=.3)
    s.walls(U0,U0+W*.20,CV-D*.13,CV+D*.13,0,EAVE)
    s.roof_gable(U0,U0+W*.20,CV-D*.13,CV+D*.13,EAVE,TOTAL,axis='u',over=.3)
    s.walls(U1-W*.20,U1,CV-D*.13,CV+D*.13,0,EAVE)
    s.roof_gable(U1-W*.20,U1,CV-D*.13,CV+D*.13,EAVE,TOTAL,axis='u',over=.3)
    # Stage 2: openings/features
    for seg in (F,Bk):
        s.win(seg,.5,3.2,0,3.6,'door')
        for t in (.38,.62): s.win(seg,t,1.0,1.4,3.2); s.win(seg,t,1.0,4.2,5.6)
    for seg in (Lf,Rt):
        s.win(seg,.5,3.0,0,3.6,'door')
        for t in (.3,.7): s.win(seg,t,1.0,1.4,3.2)
    # Stage 3: materials/refinement
    s.cyl(CU+W*.17,CV+D*.30,2.45,0,11.5,mat='trim',seg=14)
    s.cyl(CU+W*.17,CV+D*.42,2.45,0,11.5,mat='trim',seg=14)
    s.cone(CU+W*.17,CV+D*.30,2.7,11.5,13.0,mat='roof',seg=14)
    s.cone(CU+W*.17,CV+D*.42,2.7,11.5,13.0,mat='roof',seg=14)
    s.walls(U1-W*.20,U1-W*.04,CV-D*.13,CV+D*.13,EAVE,10.5)
    s.roof_gable(U1-W*.20,U1-W*.04,CV-D*.13,CV+D*.13,10.5,15.2,axis='u',over=.25)
    for u,v in ((CU,CV),(CU,V0+D*.14),(CU,V1-D*.14)): s.cyl(u,v,.3,TOTAL-.2,TOTAL+.8,mat='trim',seg=8)
    # Stage 5 judge fix: hayloft door in front gable and entry cover; dormer/gable window on front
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
    s.win(_F, 0.5, 1.5, max(2.6, EAVE - 0.7), max(4.4, EAVE + 1.15), 'door')  # hayloft door in front gable
    _hc = _pt(0.5, 1.05)
    s.box(_hc[0] - 1.45, _hc[0] + 1.45, _hc[1] - 0.55, _hc[1] + 0.55, min(3.55, EAVE - 0.35), min(3.8, EAVE - 0.1), mat='roof')  # entry cover/hood
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.15m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
