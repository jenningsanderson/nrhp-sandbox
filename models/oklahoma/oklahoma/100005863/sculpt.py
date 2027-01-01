#!/usr/bin/env python3
"""McClean House (100005863), 141 NE 26th St., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: 1911 Prairie School adaptation, one-story wrap-around porch across south facade and half the east side, flat porch roof on brick columns, brick piers with cast-stone caps, blond-brick upper stories with corner quoins and red-brick above-grade basement. MATCH: score 90.0, margin 67.7 over next coordinator candidate, dist 0.0 m, area 178.0 m2; GERS e43df2be-a265-4472-9eab-00f50b29520e v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=14.2 m D=12.7 m at 89.7 deg, footprint fill 0.95. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100005863'; NAME='McClean House'; GERS='e43df2be-a265-4472-9eab-00f50b29520e'
ANG=89.731; EAVE=8.5; TOTAL=10.5; W=14.192; D=12.729; CU=-0.041; CV=-0.013; PX=-0.648; PY=1.159; BAYS=5; FLOORS=2
WALL=[0.76, 0.64, 0.46, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.50797818,35.49707582)
FOOTPRINTS=[{'gersId':'e43df2be-a265-4472-9eab-00f50b29520e','version':2,'outline':[[-97.5079062, 35.4971089], [-97.5079129, 35.4971089], [-97.5079127, 35.4971407], [-97.5080426, 35.4971412], [-97.5080429, 35.4970974], [-97.5080495, 35.4970975], [-97.5080499, 35.497042], [-97.5080441, 35.497042], [-97.5080442, 35.4970102], [-97.5079135, 35.4970097], [-97.5079132, 35.4970557], [-97.5079065, 35.4970556], [-97.5079062, 35.4971089]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000e19b0189816058c07806b243a1bf4140dbad1ba5816058c07806b243a1bf414047ee44a4816058c05a01744ea2bf414063fe1bc5836058c042bfa552a2bf4140c31d5ec6836058c09cf639e3a0bf4140f2cf0ce2836058c031b610e4a0bf41401c4fbae3836058c0855e7f129fbf4140409b66cb836058c0855e7f129fbf41400afbd1cb836058c0a363bd079ebf41409aec9fa7816058c0bba58b039ebf41403bcd5da6816058c02be56b859fbf414041bb438a816058c0972595849fbf4140e19b0189816058c07806b243a1bf4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_hip(X0,X1,Y0,Y1,EAVE,TOTAL,min(W,D)*.32,over=.35);s.box(X0,X1,Y1,Y1+2.5,3.55,3.85,mat='roof');s.box(X1,X1+2.3,CV,Y1+2.5,3.55,3.85,mat='roof')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.box(X0+W*i/5-.3,X0+W*i/5+.3,Y1+2.15,Y1+2.55,0,3.55,mat='wall') for i in range(6)];[s.box(x-.35,x+.35,y-.35,y+.35,0,EAVE,mat='trim') for x,y in ((X0,Y0),(X0,Y1),(X1,Y0),(X1,Y1))];s.band(X0,X1,Y0,Y1,.0,1.15,mat='accent',off=.07);s.steps(F,.5,w=2.6,top=.55,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 10.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
