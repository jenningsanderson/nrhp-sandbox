#!/usr/bin/env python3
"""Capitol Hill General Hospital (100005082), 2400 South Harvey Ave., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: 1930 Art Deco Capitol Hill General Hospital, four stories plus basement, 50-patient capacity and originally 8/1 hung windows. Brick massing, stepped entry and window rhythm are inferred. MATCH: score 90.0, margin 79.3 over next coordinator candidate, dist 0.0 m, area 258.5 m2; GERS ae1c6519-ca5d-4928-914e-fe18b9366cf4 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=26.6 m D=11.3 m at 0.4 deg, footprint fill 0.78. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100005082'; NAME='Capitol Hill General Hospital'; GERS='ae1c6519-ca5d-4928-914e-fe18b9366cf4'
ANG=0.351; EAVE=14.5; TOTAL=16.0; W=26.618; D=11.327; CU=0.662; CV=-0.321; PX=1.213; PY=2.628; BAYS=7; FLOORS=4
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.51778519,35.44136416)
FOOTPRINTS=[{'gersId':'ae1c6519-ca5d-4928-914e-fe18b9366cf4','version':2,'outline':[[-97.5176481, 35.4414034], [-97.5178076, 35.4414026], [-97.5178077, 35.441415], [-97.5179072, 35.4414145], [-97.5179069, 35.4413736], [-97.5179322, 35.4413735], [-97.517932, 35.4413466], [-97.5179075, 35.4413467], [-97.5179072, 35.4413068], [-97.5178076, 35.4413073], [-97.5178077, 35.4413189], [-97.5176478, 35.4413197], [-97.5176481, 35.4413532], [-97.5176236, 35.4413533], [-97.5176239, 35.4413958], [-97.517648, 35.4413957], [-97.5176481, 35.4414034]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000110000008a157f25216158c0eeab17e87fb84140b2e77cc2236158c048af61e17fb841407d47e8c2236158c05f7b664980b841403a973d64256158c077bd344580b84140db77fb62256158c0ada81cee7eb84140e72219cd256158c018e945ed7eb84140526342cc256158c0b4999e0b7eb841409ab67f65256158c04859750c7eb841403a973d64256158c04fc0c0bd7cb84140b2e77cc2236158c0377ef2c17cb841407d47e8c2236158c0a84d41237db841402bf63c24216158c04f4af7297db841408a157f25216158c013fefb427eb84140d168bcbe206158c0a8bdd2437eb841403188febf206158c0bfcb56a87fb84140bfb51325216158c02a0c80a77fb841408a157f25216158c0eeab17e87fb84140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof');s.box(CU-3,CU+3,Y1-1.2,Y1+1.0,0,TOTAL,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.box(X0+W*i/7-.24,X0+W*i/7+.24,Y1,Y1+.18,0,EAVE,mat='trim') for i in range(8)];s.band(X0,X1,Y0,Y1,EAVE-.8,EAVE-.35,mat='trim',off=.1);s.win(F,.5,2.0,.2,3.7,'arch');s.steps(F,.5,w=3.4,top=.6,n=4)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.5 m/total 16.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
