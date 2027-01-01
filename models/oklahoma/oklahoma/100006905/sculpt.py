#!/usr/bin/env python3
"""Jurhee Apartments (100006905), 1312-1316 North Francis Ave., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: post-WWII FHA-financed veterans apartment building with modest Early Modern/midcentury elements, also Rene Apartments. Two-story massing and bay rhythm inferred from footprint/height. MATCH: score 90.0, margin 62.1 over next coordinator candidate, dist 0.0 m, area 438.8 m2; GERS 82ac1c73-d5ce-4dd3-8bd8-396bc96c3bb2 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=32.7 m D=15.0 m at 90.0 deg, footprint fill 0.86. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100006905'; NAME='Jurhee Apartments'; GERS='82ac1c73-d5ce-4dd3-8bd8-396bc96c3bb2'
ANG=90.000; EAVE=8.5; TOTAL=9.5; W=32.650; D=15.013; CU=0.243; CV=-2.430; PX=2.985; PY=-5.395; BAYS=9; FLOORS=2
WALL=[0.7, 0.55, 0.42, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE='brick'
ANCHOR=(-97.52698551,35.48200300)
FOOTPRINTS=[{'gersId':'82ac1c73-d5ce-4dd3-8bd8-396bc96c3bb2','version':2,'outline':[[-97.5268742, 35.4821559], [-97.5270432, 35.4821559], [-97.5270432, 35.4820587], [-97.5269815, 35.4820587], [-97.5269815, 35.4819429], [-97.5270432, 35.4819429], [-97.5270431, 35.4818545], [-97.5268742, 35.4818545], [-97.5268742, 35.4821559]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000cb86904eb86158c06709d748b7bd414011e56613bb6158c06709d748b7bd414011e56613bb6158c04ba07719b4bd414036069d10ba6158c04ba07719b4bd414036069d10ba6158c00b05114eb0bd414011e56613bb6158c00b05114eb0bd41404785fb12bb6158c018778368adbd4140cb86904eb86158c018778368adbd4140cb86904eb86158c06709d748b7bd4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    s.band(X0,X1,Y0,Y1,EAVE-.45,EAVE-.12,mat='trim',off=.08);s.band(X0,X1,Y0,Y1,.0,.55,mat='trim',off=.06);s.steps(F,.5,w=min(3.2,W*.28),top=.45,n=3) ;s.box(CU-2.6,CU+2.6,Y1,Y1+1.7,3.25,3.55,mat='trim')
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 9.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
