#!/usr/bin/env python3
"""State Highway Department Testing Laboratory (100004740), 2311 North Central Ave., Oklahoma City. Evidence: substitute web/OHS evidence; NPS Text PDF oversized/not retrieved and Photos placeholder. Substitute evidence only: 1934 Art Deco State Highway Department Testing Laboratory, later Oklahoma Veterans Memorial Building, with 1949/1950 additions. Stepped parapet and vertical institutional bays are inferred from style/footprint, not read from the nomination. MATCH: score 90.0, margin 86.1 over next coordinator candidate, dist 0.0 m, area 1031.9 m2; GERS bdc4df4b-5b55-426c-95e8-1a8f1e5eddc2 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=43.7 m D=27.5 m at 179.6 deg, footprint fill 0.57. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100004740'; NAME='State Highway Department Testing Laboratory'; GERS='bdc4df4b-5b55-426c-95e8-1a8f1e5eddc2'
ANG=179.633; EAVE=10.5; TOTAL=12.0; W=43.694; D=27.546; CU=6.316; CV=0.110; PX=-6.515; PY=0.040; BAYS=11; FLOORS=3
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE='stone'
ANCHOR=(-97.50771787,35.49289574)
FOOTPRINTS=[{'gersId':'bdc4df4b-5b55-426c-95e8-1a8f1e5eddc2','version':2,'outline':[[-97.5076511, 35.4929591], [-97.5080839, 35.4929613], [-97.5080849, 35.492836], [-97.5076453, 35.4928337], [-97.507646, 35.4927409], [-97.5074919, 35.4927401], [-97.5074895, 35.493047], [-97.5076504, 35.4930478], [-97.5076511, 35.4929591]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000d2110a5b7d6058c0ff61a64819bf4140f2875572846058c0c9d81a5b19bf4140da458776846058c04e25034015bf4140f55db6427d6058c0efeeb72c15bf41407efca5457d6058c06873412212bf4140095f4ebf7a6058c0c1768b1b12bf41400f643db57a6058c00932022a1cbf414049731a587d6058c0b02eb8301cbf4140d2110a5b7d6058c0ff61a64819bf4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof');s.box(CU-W*.18,CU+W*.18,Y1-1.5,Y1+1.2,0,TOTAL,mat='wall');s.box(X0,X0+W*.16,Y0,Y1,0,EAVE-1.5,mat='wall');s.box(X1-W*.16,X1,Y0,Y1,0,EAVE-1.5,mat='wall')
    grid(F,BAYS,FLOORS,EAVE);grid(Bk,max(3,BAYS-2),FLOORS,EAVE);grid(Lf,max(2,round(BAYS*D/W)),FLOORS,EAVE);grid(Rt,max(2,round(BAYS*D/W)),FLOORS,EAVE);door(F)
    [s.box(X0+W*i/10-.22,X0+W*i/10+.22,Y1,Y1+.2,0,EAVE,mat='trim') for i in range(11)];s.band(X0,X1,Y0,Y1,EAVE-.8,EAVE-.35,mat='trim',off=.1);s.win(F,.5,2.2,.2,3.8,'arch');s.steps(F,.5,w=3.6,top=.55,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5 m/total 12.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS evidence; NPS Text PDF oversized/not retrieved and Photos placeholder')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
