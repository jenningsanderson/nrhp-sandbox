#!/usr/bin/env python3
"""Main Public Library (10001009), 131 Dean McGee Ave, Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Four-story plus basement Modern Movement library, cast-stone/Harter panels, black granite/dark-brown brick foundation, flat roof with penthouses, south first-floor display windows, blank second-floor south wall, recessed third/fourth-floor window block with vertical concrete bands and striated panels. MATCH: corrected-coordinate match, dist 0.0 m, area 1099.8 m2; GERS da53987f-1fc3-4e47-8fd6-d58c1ba6981d v1; NRHP point falls in a 94 m2 strip north of the site; corrected Carnegie Centre coordinate falls inside the named four-floor former Main Public Library footprint. Anchor=footprint ring vertex-mean; frame W=41.2 m D=25.9 m at 88.9 deg, footprint fill 0.99. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='10001009'; NAME='Main Public Library'; GERS='da53987f-1fc3-4e47-8fd6-d58c1ba6981d'
ANG=88.920; EAVE=16.5; TOTAL=18.0; W=41.235; D=25.868; CU=0.014; CV=0.059; PX=206.673; PY=33.562; BAYS=13; FLOORS=4
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE='stone'
ANCHOR=(-97.51611862,35.47116800)
FOOTPRINTS=[{'gersId':'da53987f-1fc3-4e47-8fd6-d58c1ba6981d','version':1,'outline':[[-97.5159707, 35.4713562], [-97.5162565, 35.4713601], [-97.5162692, 35.4709801], [-97.5159781, 35.4709756], [-97.5159707, 35.4713562]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006e8cf8a9056158c028e2636655bc41403cf6b3580a6158c0d4111b8755bc4140a77bf88d0a6158c08d486f1349bc4140f13c02c9056158c0649bafed48bc41406e8cf8a9056158c028e2636655bc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof');s.box(X0+W*.08,X1-W*.08,Y1-1.0,Y1+.45,8.2,EAVE,mat='trim')
    row(F,14,.55,4.1,1.65);row(Bk,11,1.2,14.8,1.45);row(Lf,6,1.2,14.8,1.35);row(Rt,6,1.2,14.8,1.35);row(F,12,9.0,15.4,1.55);door(F)
    [s.box(X0+W*i/12-.24,X0+W*i/12+.24,Y1+.42,Y1+.68,8.2,EAVE,mat='accent') for i in range(13)];s.band(X0,X1,Y0,Y1,0,1.25,mat='accent',off=.1);s.box(CU-W*.22,CU-W*.05,CV-4,CV+4,EAVE,TOTAL,mat='trim');s.box(CU+W*.08,CU+W*.24,CV-3,CV+3,EAVE,TOTAL-.6,mat='trim')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16.5 m/total 18.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
