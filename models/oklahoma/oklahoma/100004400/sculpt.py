#!/usr/bin/env python3
"""Oklahoma City Schools Administration Building (100004400), 400 N. Walnut Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Classical Revival red-brick administration building: 1919 one floor plus basement and 1928 east addition of two floors plus basement, west pediment with cast-stone cap/wreath, recessed portico with round Georgian and square end columns, cast-stone belt/parapet caps, quoins, basket-weave band and 6/6 windows. MATCH: score 90.0, margin 65.7 over next coordinator candidate, dist 0.0 m, area 1128.1 m2; GERS 74d63ec9-ccda-42fe-b380-79a02c79af5a v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=76.5 m D=17.2 m at 178.1 deg, footprint fill 0.49. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100004400'; NAME='Oklahoma City Schools Administration Building'; GERS='74d63ec9-ccda-42fe-b380-79a02c79af5a'
ANG=178.142; EAVE=10.5; TOTAL=12.0; W=76.487; D=17.203; CU=-15.364; CV=0.985; PX=19.243; PY=0.652; BAYS=15; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.50833962,35.47091525)
FOOTPRINTS=[{'gersId':'74d63ec9-ccda-42fe-b380-79a02c79af5a','version':1,'outline':[[-97.5085136, 35.4708084], [-97.5083404, 35.4708037], [-97.5083346, 35.4709482], [-97.507613, 35.470929], [-97.5076106, 35.4709896], [-97.5085088, 35.4710135], [-97.5085098, 35.4709885], [-97.5087234, 35.4709942], [-97.5087295, 35.4708416], [-97.5085125, 35.4708358], [-97.5085136, 35.4708084]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000008f64a07c8b6058c04f571c7343bc4140134f2ca6886058c0fb2aaf4b43bc4140379bd88d886058c0178ed60748bc414091813cbb7c6058c076dec66647bc414097862bb17c6058c0c960206349bc41409b6e7e688b6058c0bc3c9d2b4abc4140832cb06c8b6058c06325e65949bc41406f6d97ec8e6058c087cdb68949bc4140ab402d068f6058c054cc9c8944bc4140dc4603788b6058c09c64f55844bc41408f64a07c8b6058c04f571c7343bc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,CU,Y0,Y1,0,7.2);s.box(X0,CU,Y0,Y1,6.9,7.2,mat='roof');s.walls(CU,X1,Y0,Y1,0,EAVE);s.box(CU,X1,Y0,Y1,EAVE-.3,EAVE,mat='roof');s.box(X0-1.2,X0+7,Y1-2,Y1+1.6,0,8.6,mat='wall')
    grid(F,BAYS,2,EAVE);grid(Bk,BAYS-2,2,EAVE);grid(Lf,3,2,7.2);grid(Rt,3,2,EAVE);door(F)
    [s.column(X0+1+i*1.45,Y1+1.45,0,7.6,.24) for i in range(5)];s.pyramid(X0+3.2,Y1+.2,4.2,1.8,7.6,9.2,mat='trim');s.band(X0,X1,Y0,Y1,5.0,5.45,mat='accent',off=.09);s.band(X0,X1,Y0,Y1,EAVE-.6,EAVE-.2,mat='trim',off=.09)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5 m/total 12.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
