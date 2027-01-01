#!/usr/bin/env python3
"""Hightower Building (02000176), 105 N. Hudson, Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Ten-story Classical Revival skyscraper with two-story limestone base/storefronts, wide entablature, seven-story brick shaft in three bays with pilasters, tenth-floor attic/parapet with cast-stone belt and decoration, and attached three-story west building. MATCH: score 37.4, margin 18.4 over next coordinator candidate, dist 2.6 m, area 1281.4 m2; GERS f9112961-6f97-42b2-b976-6d597fe73508 v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=48.1 m D=29.7 m at -1.5 deg, footprint fill 0.86. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='02000176'; NAME='Hightower Building'; GERS='f9112961-6f97-42b2-b976-6d597fe73508'
ANG=-1.502; EAVE=38; TOTAL=42; W=48.119; D=29.695; CU=0.265; CV=4.966; PX=-3.118; PY=22.746; BAYS=9; FLOORS=10
WALL=[0.62, 0.38, 0.28, 1]; ROOF=[0.35, 0.34, 0.34, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.52011362,35.46963627)
FOOTPRINTS=[{'gersId':'f9112961-6f97-42b2-b976-6d597fe73508','version':1,'outline':[[-97.5198386, 35.4698124], [-97.5203734, 35.4698239], [-97.5203827, 35.4696013], [-97.5202356, 35.4695984], [-97.5201766, 35.4695973], [-97.5201106, 35.4695962], [-97.5201136, 35.4695441], [-97.5199502, 35.4695632], [-97.5198413, 35.4695896], [-97.5198386, 35.4698124]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a000000b38c1e09456158c0ada00ed022bc414055ad3bcc4d6158c089b0863023bc4140de793df34d6158c05dd438e51bbc4140c20d428a4b6158c08120e5cc1bbc41403f49cb924a6158c01be5aac31bbc41406353f87d496158c0b6a970ba1bbc41401c8d8d8a496158c0cfc364051abc41401d2334dd466158c0dbb39da51abc41400ca77114456158c0574513831bbc4140b38c1e09456158c0ada00ed022bc4140',ANCHOR[0],ANCHOR[1])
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
    s.box(X0,X1,Y0,Y1,0,7.5,mat='trim');s.walls(X0+1,X1-1,Y0+1,Y1-1,7.5,34);s.box(X0+.5,X1-.5,Y0+.5,Y1-.5,34,EAVE,mat='wall');s.box(X0,X1,Y0,Y1,EAVE-.4,EAVE,mat='roof')
    grid(F,BAYS,10,EAVE);grid(Bk,BAYS-1,10,EAVE);grid(Lf,5,10,EAVE);grid(Rt,5,10,EAVE);row(F,7,.4,6.8,2.2);door(F)
    s.band(X0,X1,Y0,Y1,7.1,7.9,mat='trim',off=.14);s.band(X0,X1,Y0,Y1,33.6,34.5,mat='trim',off=.12);[s.box(X0+W*i/3-.35,X0+W*i/3+.35,Y1-.15,Y1+.18,7.5,34,mat='trim') for i in range(4)]
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 38 m/total 42 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
