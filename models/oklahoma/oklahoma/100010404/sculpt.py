#!/usr/bin/env python3
"""Clyde's Supermarket and T.G.&Y. (100010404), 1100 N. Walker Ave. and 429 NW 10th St., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: two Modern Commercial buildings built 1949/1950 with extensive glass storefronts, simple geometric forms and modular construction; Clyde's Supermarket had large windows and a barrel roof. Only the nearer matched supermarket footprint is modelled. MATCH: score 35.0, margin 7.9 over next coordinator candidate, dist 5.0 m, area 480.4 m2; GERS 31efd48a-51a7-464f-b1b1-b4e1842728b0 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=23.8 m D=19.9 m at 0.6 deg, footprint fill 0.98. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100010404'; NAME="Clyde's Supermarket and T.G.&Y."; GERS='31efd48a-51a7-464f-b1b1-b4e1842728b0'
ANG=0.579; EAVE=6.5; TOTAL=8.5; W=23.797; D=19.877; CU=-0.122; CV=0.062; PX=-15.295; PY=-14.062; BAYS=9; FLOORS=1
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='concrete'
ANCHOR=(-97.52052785,35.47886960)
FOOTPRINTS=[{'gersId':'31efd48a-51a7-464f-b1b1-b4e1842728b0','version':2,'outline':[[-97.5203964, 35.478963], [-97.5206566, 35.4789586], [-97.520662, 35.4787773], [-97.5203964, 35.4787795], [-97.5203964, 35.478963]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000031bdb32c4e6158c03d7fdaa84ebd4140945c0f70526158c0a891f1834ebd41404791b586526158c099c8169348bd414031bdb32c4e6158c0643f8ba548bd414031bdb32c4e6158c03d7fdaa84ebd4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.3)
    row(F,9,.45,4.9,2.0);row(Lf,6,.7,4.7,1.8);row(Rt,6,.7,4.7,1.8);row(Bk,7,1.4,5.2,1.5);door(F)
    s.box(X0+2,X1-2,Y1,Y1+.35,5.25,6.05,mat='accent');s.band(X0,X1,Y0,Y1,0,.55,mat='trim',off=.07);s.box(CU-3,CU+3,Y1,Y1+1.8,4.95,5.25,mat='trim')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5 m/total 8.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
