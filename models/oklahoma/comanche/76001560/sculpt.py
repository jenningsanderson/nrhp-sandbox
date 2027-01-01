#!/usr/bin/env python3
"""Carnegie Library (76001560), B Ave. and 5th St., Lawton.
Evidence: Carnegie Library 1922 modified Federal, originally 52-ft square basement+main floor raised 9 ft, buff-tan brick, white limestone trim, southwest corner entrance guarded by two large columns supporting flat entry canopy, plain tall fenestration, galvanized dentil cornice, 40-ft north addition. Section 7 read; Photos viewed.
MATCH: score 36.4 at 3.6m, 553.5m2; margin only 3.6 over 2520.5m2 neighbour rejected by size (52ft square+addition vs oversize block). identity_held on margin. Chosen GERS f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298 v2, score 36.4, dist 3.6m, area 553.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39496923749999, 34.60666615), never NRHP point [-98.39480428399997, 34.60678101900004].
Frame: u width 22.14m at 180.0deg, v depth 28.98m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001560"; NAME='Carnegie Library'; GERS="f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298"
ANG=180.00; EAVE=6.2; TOTAL=7.0; W=22.14; D=28.98
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-98.39496923749999, 34.60666615)
FOOTPRINTS=[{'gersId': 'f3f27dc7-9ecb-45a4-8bfd-8b040c6ab298', 'version': 2, 'outline': [[-98.3950851, 34.6066852], [-98.3950312, 34.6066858], [-98.3950303, 34.6065768], [-98.3949917, 34.6065439], [-98.3948435, 34.6065418], [-98.3948435, 34.6066877], [-98.3948435, 34.606804], [-98.3950851, 34.606804], [-98.3950851, 34.6066852]]}]
PRISM=[(11.07, -1.36), (6.13, -1.43), (6.05, 10.62), (2.51, 14.26), (-11.07, 14.49), (-11.07, -1.64), (-11.07, -14.49), (11.07, -14.49)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c3e80313499958c0ce7b52dca74d41409439f130489958c04bf95ae1a74d414076db2a2d489958c09441ff4ea44d4140416c448b479958c04d0b033ba34d414071e2ab1d459958c018546529a34d414071e2ab1d459958c057314bf1a74d414071e2ab1d459958c07e8ae3c0ab4d4140c3e80313499958c07e8ae3c0ab4d4140c3e80313499958c0ce7b52dca74d4140",-98.39496923749999,34.60666615)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-0.452,-0.746
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.prism(PRISM,EAVE,EAVE+0.35,mat='roof',cap='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(5): s.win(F,(i+1)/(5+1),1.2,2.2,5.2,'rect')
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.2,2.2,5.2,'rect'); s.win(Rt,(i+1)/(5+1),1.2,2.2,5.2,'rect')
    for i in range(4): s.win(F,(i+1)/(4+1),1.0,0.5,1.7,'rect')
    for i in range(4):
        s.win(Lf,(i+1)/(4+1),1.0,0.5,1.7,'rect'); s.win(Rt,(i+1)/(4+1),1.0,0.5,1.7,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-2.6,2.6,D2,D2+2.0,4.6,5.0,mat='trim')
    for u in (-2.2,2.2): s.column(u,D2+1.7,0.8,4.6,0.34,mat='trim')
    s.win(F,0.5,1.8,0.9,4.4,'door'); s.steps(F,0.5,w=3.4,top=0.9,n=4)
    s.band(-W2,W2,-D2,D2,5.75,6.2,mat='trim',off=0.12)
    s.box(-1.8,1.8,D2,D2+0.14,5.15,5.65,mat='trim')
    # Stage 5 judge fix: cornice/parapet cap band with dentil/bracket course
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.0m from nomination form, story count and photo proportion; Overture height 7.263298511505127 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
