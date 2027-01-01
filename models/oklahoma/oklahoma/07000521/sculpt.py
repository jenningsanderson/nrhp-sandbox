#!/usr/bin/env python3
"""Oklahoma City Municipal Building (07000521), 200 N. Walker Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Four stories on partial basement in buff Bedford limestone, hipped roof, bilateral symmetry, fluted pilasters, ornamental cornice/high parapet, projecting central entry bay with stepped parapet, three entry doors and secondary entrances. MATCH: score 90.0, margin 75.6 over next coordinator candidate, dist 0.0 m, area 1714.8 m2; GERS e4be058c-40f1-464e-a48a-572bf03e40c6 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=65.9 m D=27.2 m at 88.3 deg, footprint fill 0.92. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='07000521'; NAME='Oklahoma City Municipal Building'; GERS='e4be058c-40f1-464e-a48a-572bf03e40c6'
ANG=88.263; EAVE=17.0; TOTAL=20.0; W=65.871; D=27.168; CU=-0.021; CV=-1.690; PX=0.180; PY=-13.886; BAYS=11; FLOORS=4
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='stone'
ANCHOR=(-97.52075182,35.46894891)
FOOTPRINTS=[{'gersId':'e4be058c-40f1-464e-a48a-572bf03e40c6','version':2,'outline':[[-97.5207151, 35.4692519], [-97.5208525, 35.4692554], [-97.5208525, 35.4691287], [-97.5208793, 35.4691309], [-97.5208806, 35.4690968], [-97.5208858, 35.4689576], [-97.5208909, 35.4688182], [-97.5208928, 35.4687683], [-97.5208693, 35.468767], [-97.5208745, 35.4686476], [-97.5207387, 35.4686458], [-97.5206286, 35.4686443], [-97.520629, 35.4687623], [-97.5205871, 35.4687625], [-97.5205804, 35.4689504], [-97.5205742, 35.4691224], [-97.5206032, 35.4691213], [-97.5205982, 35.469249], [-97.5207151, 35.4692519]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001300000023426d65536158c0fe0a3e7210bc41408d62b9a5556158c0573c9a8f10bc41408d62b9a5556158c0b80ec4680cbc414075aa2116566158c08385387b0cbc4140bc87951b566158c042542b5d0bbc4140dafc6431566158c0f79a79cd06bc41402d12c946566158c082621a3c02bc4140332ec14e566158c065f3829900bc4140633f30ec556158c0d6389b8e00bc414081b4ff01566158c0a8ac01a5fcbb4140bd9069c8536158c03134e895fcbb41402f979efa516158c079fa5289fcbb414059164cfc516158c0830c2e6700bc41400c4e8e4c516158c0ac8bdb6800bc4140123c7430516158c01ab9139106bc41400c097316516158c018e9ea330cbc4140598c1590516158c0b2adb02a0cbc4140d0d61c7b516158c02157ea5910bc414023426d65536158c0fe0a3e7210bc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_hip(X0,X1,Y0,Y1,EAVE,TOTAL,min(W,D)*.32,over=.35);s.box(CU-W*.14,CU+W*.14,Y1-1.5,Y1+1.8,0,EAVE+1.2,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.column(CU+dx,Y1+1.65,0,EAVE,.28) for dx in (-W*.11,-W*.055,0,W*.055,W*.11)];s.box(CU-W*.16,CU+W*.16,Y1+1.55,Y1+1.9,EAVE-.2,EAVE+.55,mat='trim');s.band(X0,X1,Y0,Y1,EAVE-1.1,EAVE-.55,mat='trim',off=.1);door(F);s.steps(F,.5,w=5,top=.7,n=4)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0 m/total 20.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
