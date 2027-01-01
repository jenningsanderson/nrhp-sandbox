#!/usr/bin/env python3
"""Colcord Building (76001571), Robinson and Sheridan, Oklahoma City.
Evidence: 1910 Colcord Building, 12-story white Sullivanesque tower by William A. Wells, vertical continuity, organic ornament at entrances/lower parts, gleaming white masonry. Photo viewed: 12 floors, paired windows, ornate cornice, two-story base with large openings.
MATCH: chosen GERS 2aa4690a-8811-4f91-a995-013a9414bb3a v2, score 49.7, dist 5.8m, area 1107m2, sources ['OpenStreetMap'], evidence ['dist 5.8m', "name-sim 0.62 'Colcord Hotel'"], margin 26.5 over next candidate. identity_held: score 49.7 name-sim 'Colcord Hotel' 5.8m; footprint includes annex mass. Awaiting judge.
Frame: u axis 88.4deg from east, model 46.2x30.4m centred (-8.5,-0.2) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001571"; NAME='Colcord Building'; GERS="2aa4690a-8811-4f91-a995-013a9414bb3a"
ANG=88.41; EAVE=38.5; TOTAL=40.0; W=46.19; D=30.41; CU=-8.49; CV=-0.16
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.84, 0.82, 0.78, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51674657,35.46685192)
FOOTPRINTS=[{'gersId': '2aa4690a-8811-4f91-a995-013a9414bb3a', 'version': 2, 'outline': [[-97.5166882, 35.4669711], [-97.5168953, 35.4669757], [-97.5168984, 35.4668684], [-97.516912, 35.4668687], [-97.5169131, 35.4668299], [-97.5168071, 35.4668274], [-97.5168106, 35.4667253], [-97.516827, 35.4667256], [-97.5168317, 35.466568], [-97.5165867, 35.4665648], [-97.5165733, 35.4669609], [-97.5165894, 35.4669613], [-97.5165891, 35.4669687], [-97.5165889, 35.4669803], [-97.5166878, 35.4669827], [-97.5166882, 35.4669711]]}]
OUTLINE_UV=[[13.32, -4.92], [13.3, 13.86], [1.44, 13.81], [1.44, 15.04], [-2.85, 15.02], [-2.86, 5.41], [-14.15, 5.41], [-14.16, 6.9], [-31.59, 6.84], [-31.32, -15.37], [12.48, -15.37], [12.48, -13.91], [13.3, -13.91], [14.58, -13.9], [14.6, -4.93]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000aa4e626b116158c0ad5681b5c5bb4140313d06d0146158c06bc317dcc5bb4140b4d606dd146158c097c4fe57c2bb41403dba1116156158c05503835ac2bb4140efd7ae1a156158c0c1a50815c1bb4140cc35165e136158c038f00f00c1bb4140794ec46c136158c09fdb95a7bdbb414026ac8db1136158c05d1a1aaabdbb41404f4244c5136158c019ae0e80b8bb41401c83a9c10f6158c07ebb3665b8bb4140285f75890f6158c05f01f15fc5bb4140759dfccc0f6158c0b3ff4b63c5bb4140167ebacb0f6158c0b9605fa1c5bb414081bee3ca0f6158c02a30ae02c6bb414080cfb469116158c01e26d016c6bb4140aa4e626b116158c0ad5681b5c5bb4140",-97.51674657,35.46685192)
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
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    # STAGE2
    for f in range(10):
     lv=7.6+f*3.05; bays(s,F,10,1.4,lv,lv+1.9); bays(s,Bk,10,1.4,lv,lv+1.9); bays(s,Lf,6,1.4,lv,lv+1.9); bays(s,Rt,6,1.4,lv,lv+1.9)
    bays(s,F,8,2.2,0.7,6.2,'arch'); bays(s,Bk,8,2.2,0.7,6.2,'arch'); s.win(F,0.5,2.6,0.1,5.6,'door')
    # STAGE3
    s.band(U0,U1,V0,V1,6.7,7.5,mat='trim',off=0.13); s.band(U0,U1,V0,V1,37.2,38.5,mat='trim',off=0.16)
    for i in range(11): s.box(U0+1+i*(W-2)/10-0.32,U0+1+i*(W-2)/10+0.32,V1,V1+0.2,7.5,37.2,mat='trim')
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
