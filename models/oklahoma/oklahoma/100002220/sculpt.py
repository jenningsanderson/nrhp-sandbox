#!/usr/bin/env python3
"""First National Bank and Trust Company Building (100002220), 120 N. Robinson Ave. and 111 N. Broadway Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Thirty-three-story Art Deco tower in gray Indiana limestone with silver aluminum ornament, setbacks at floors 22/26/28/30/32, hipped aluminum-ribbed roof, tapered octagonal aluminum beacon and lightning rod, elaborate Robinson entrance and storefronts; wings/additions form part of the complex. MATCH: score 50.9, margin 26.6 over next coordinator candidate, dist 2.6 m, area 2493.0 m2; GERS f6b49d7c-b9ea-40e1-a1ba-9192fae29d0c v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=59.6 m D=42.4 m at -1.4 deg, footprint fill 0.95. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100002220'; NAME='First National Bank and Trust Company Building'; GERS='f6b49d7c-b9ea-40e1-a1ba-9192fae29d0c'
ANG=-1.379; EAVE=118; TOTAL=128; W=59.646; D=42.380; CU=5.173; CV=2.768; PX=-27.696; PY=-1.984; BAYS=13; FLOORS=33
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.62, 0.65, 0.68, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='stone'
ANCHOR=(-97.51607108,35.46845892)
FOOTPRINTS=[{'gersId':'f6b49d7c-b9ea-40e1-a1ba-9192fae29d0c','version':2,'outline':[[-97.5157935, 35.4682905], [-97.5157434, 35.4682902], [-97.5157362, 35.4684317], [-97.5156801, 35.4684307], [-97.5156755, 35.4685525], [-97.5156745, 35.4686718], [-97.5160528, 35.4686777], [-97.5162013, 35.4686822], [-97.5163362, 35.4686841], [-97.5163375, 35.4686597], [-97.5163389, 35.4686347], [-97.5163481, 35.4684686], [-97.5163523, 35.4683176], [-97.5163546, 35.4682939], [-97.5163364, 35.4682938], [-97.5163168, 35.4682937], [-97.5160652, 35.4682955], [-97.5159361, 35.4682916], [-97.5157935, 35.4682905]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000013000000527fbdc2026158c085436ff1f0bb41402f089bf0016158c0c604ebeef0bb4140411768d2016158c070f4e791f5bb4140ac2c1be7006158c0a0788489f5bb41404df6cfd3006158c0c2fa3f87f9bb414065389ecf006158c05bc70270fdbb414097c05202076158c0a8ee80a1fdbb4140c6692d71096158c0d29b40c7fdbb41406b2ffda60b6158c0ddd330d7fdbb4140b30c71ac0b6158c0023a820afdbb4140c44950b20b6158c0a922cb38fcbb414083b6e6d80b6158c0f91972c7f6bb4140b86d84ea0b6158c01312c4d4f1bb4140e8082af40b6158c049b5f40df1bb414000efd3a70b6158c0b4f51d0df1bb414006989e550b6158c01f36470cf1bb4140a3265536076158c097ae601bf1bb4140da14d918056158c0ea7ea9faf0bb4140527fbdc2026158c085436ff1f0bb4140',ANCHOR[0],ANCHOR[1])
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
    s.box(X0,X1,Y0,Y1,0,78,mat='wall');s.box(X0+W*.07,X1-W*.07,Y0+D*.07,Y1-D*.07,78,94,mat='wall');s.box(X0+W*.13,X1-W*.13,Y0+D*.13,Y1-D*.13,94,106,mat='wall');s.box(X0+W*.19,X1-W*.19,Y0+D*.19,Y1-D*.19,106,114,mat='wall');s.box(X0+W*.25,X1-W*.25,Y0+D*.25,Y1-D*.25,114,EAVE,mat='wall');s.roof_hip(X0+W*.25,X1-W*.25,Y0+D*.25,Y1-D*.25,EAVE,TOTAL-4,min(W,D)*.18,over=.2);s.cone(CU,CV,2.0,TOTAL-4,TOTAL,mat='accent',seg=8);s.column(CU,CV,TOTAL,TOTAL+3,.08,mat='accent')
    grid(F,BAYS,16,EAVE);grid(Bk,BAYS,16,EAVE);grid(Lf,9,16,EAVE);grid(Rt,9,16,EAVE);row(F,9,.4,6.5,2.2);door(F)
    [s.band(X0,X1,Y0,Y1,h-.5,h,mat='trim',off=.1) for h in (78,94,106,114,EAVE)];s.box(CU-4,CU+4,Y1,Y1+1.2,0,8.5,mat='trim');s.win(F,.5,2.6,.2,5.8,'arch')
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 118 m/total 128 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
