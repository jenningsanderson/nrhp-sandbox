#!/usr/bin/env python3
"""Federal Building and United States Court House (100006876), 200 NW 4th St., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute GSA evidence: completed 1961, five-story Modern/Formalist federal courthouse in Indiana limestone and granite, central block slightly above flanking wings, facade colonnade from second story with thin rectangular engaged columns and recessed wall, recessed entrance with sawtooth limestone panels and side entrances/bas-reliefs. MATCH: corrected-coordinate match, dist 21.6 m, area 5099.4 m2; GERS b66087cb-9ef2-49e8-94a8-c79481526134 v2; NRHP point is far southeast and unusable; this is the large federal-complex block north of the older post office/courthouse at 200 NW 4th. Anchor=footprint ring vertex-mean; frame W=116.3 m D=42.1 m at 178.0 deg, footprint fill 1.00. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100006876'; NAME='Federal Building and United States Court House'; GERS='b66087cb-9ef2-49e8-94a8-c79481526134'
ANG=177.960; EAVE=19.5; TOTAL=21.5; W=116.287; D=42.124; CU=0.002; CV=0.000; PX=-19674.337; PY=20296.894; BAYS=17; FLOORS=5
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE='stone'
ANCHOR=(-97.51709813,35.47162780)
FOOTPRINTS=[{'gersId':'b66087cb-9ef2-49e8-94a8-c79481526134','version':2,'outline':[[-97.5164357, 35.471803], [-97.5177434, 35.4718412], [-97.5177606, 35.4714526], [-97.5164528, 35.4714144], [-97.5164357, 35.471803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000297f52480d6158c0cd936b0a64bc414012ae36b5226158c0e473dd4a65bc4140120a5bfd226158c09d4e0d8f58bc41405e7b0b900d6158c0866e9b4e57bc4140297f52480d6158c0cd936b0a64bc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE-1.8);s.box(X0,X1,Y0,Y1,EAVE-2.1,EAVE-1.8,mat='roof');s.walls(CU-W*.24,CU+W*.24,Y0-1,Y1+1,0,EAVE);s.box(CU-W*.24,CU+W*.24,Y0-1,Y1+1,EAVE-.35,EAVE,mat='roof')
    row(F,17,5.2,EAVE-2.4,1.35);row(Bk,15,2.0,EAVE-2.4,1.35);row(Lf,6,2.0,EAVE-2.4,1.3);row(Rt,6,2.0,EAVE-2.4,1.3);row(F,11,.5,4.2,1.7);door(F)
    [s.column(X0+W*i/16,Y1+.55,4.6,EAVE-1.8,.24,mat='trim') for i in range(17)];s.box(X0,X1,Y1+.35,Y1+.75,4.25,4.7,mat='trim');s.box(CU-5,CU+5,Y1+.7,Y1+1.15,.4,4.25,mat='accent');s.band(X0,X1,Y0,Y1,0,1.15,mat='accent',off=.08);s.steps(F,.5,w=6,top=.55,n=4)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 19.5 m/total 21.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
