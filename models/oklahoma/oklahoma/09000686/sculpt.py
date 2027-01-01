#!/usr/bin/env python3
"""Jewel Theater (09000686), 904 NE 4th St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Two-story brick Art Deco theatre at least 28 ft wide by 115 ft long, barrel-arch metal roof concealed by full-width arched parapet, central entrance, decorative tile, stone name plaque, keystone, brick header rows and Deco stone corner details; vertical sign documented in substitute location evidence. MATCH: corrected-coordinate match, dist 3.8 m, area 297.7 m2; GERS 0a0cc9f6-c2a7-47a1-912b-1873870ac8c8 v2; NRHP point is about 211 m north; named Jewel Theatre footprint matches the corrected 904 NE 4th location and 28x115 ft theatre plan. Anchor=footprint ring vertex-mean; frame W=34.4 m D=8.3 m at 90.0 deg, footprint fill 1.00. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='09000686'; NAME='Jewel Theater'; GERS='0a0cc9f6-c2a7-47a1-912b-1873870ac8c8'
ANG=90.015; EAVE=8.5; TOTAL=10.0; W=34.384; D=8.316; CU=0.002; CV=0.000; PX=225.501; PY=42.375; BAYS=3; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.49702785,35.47123777)
FOOTPRINTS=[{'gersId':'0a0cc9f6-c2a7-47a1-912b-1873870ac8c8','version':2,'outline':[[-97.496981, 35.4710791], [-97.4969811, 35.4713965], [-97.4970747, 35.4713964], [-97.4970746, 35.4710791], [-97.496981, 35.4710791]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000f06e6589ce5f58c0202ae8514cbc4140baced089ce5f58c0747973b856bc4140d10a6712d05f58c0e0b99cb756bc414007abfb11d05f58c0202ae8514cbc4140f06e6589ce5f58c0202ae8514cbc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.25);s.box(X1-.35,X1+.35,Y0,Y1,EAVE-1.2,TOTAL+.35,mat='wall')
    row(Lf,8,2.2,6.8,1.15);row(Rt,3,2.4,6.9,1.2,'arch');s.win(Rt,.5,1.7,.2,3.3,'door')
    s.win(Rt,.5,1.25,TOTAL-1.55,TOTAL-.25,'disc');s.box(X1+.35,X1+.75,CV-.45,CV+.45,3.4,10.8,mat='accent');s.band(X0,X1,Y0,Y1,EAVE-1.15,EAVE-.75,mat='trim',off=.08);s.steps(Rt,.5,w=2.6,top=.4,n=2)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5 m/total 10.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
