#!/usr/bin/env python3
"""Buffalo Lodge (81000457), NW of Cache, Cache.
Evidence: Buffalo Lodge 42x25ft8, structural cobblestone masonry, wood roof composition shingles, screened porches at south end of each unit, recessed main entrance double doors with 'Buffalo Lodge' concrete lintel (lettering not modelled), dormer over entrance for 1.5-story bedroom, tall concrete chimneys each apartment + tall brick kitchen flue stack. Section 7 read; Photos viewed.
MATCH: nearest 224.7m2 at 17.4m score 22.6, margin 16.3; assumptive <=25m, size fits lodge+porches. identity_held. Chosen GERS c1ac4063-8d50-4172-abb0-ffe375db8e18 v4, score 22.6, dist 17.4m, area 224.7m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.71053685, 34.73350921666667), never NRHP point [-98.71077318899995, 34.73332956200005].
Frame: u width 17.31m at -7.1deg, v depth 15.0m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000457"; NAME='Buffalo Lodge'; GERS="c1ac4063-8d50-4172-abb0-ffe375db8e18"
ANG=-7.09; EAVE=3.8; TOTAL=6.4; W=17.31; D=15.0
WALL=[0.52, 0.46, 0.4, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-98.71053685, 34.73350921666667)
FOOTPRINTS=[{'gersId': 'c1ac4063-8d50-4172-abb0-ffe375db8e18', 'version': 4, 'outline': [[-98.7106139, 34.7335723], [-98.7106345, 34.7334377], [-98.710447, 34.7334184], [-98.7104308, 34.7335247], [-98.7105496, 34.733537], [-98.7105453, 34.7335652], [-98.7106139, 34.7335723]]}]
PRISM=[(-8.62, 7.5), (-8.65, -7.5), (8.63, -7.5), (8.65, 4.34), (-2.3, 4.35), (-2.29, 7.49)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005025b9b27aad58c031e076b2e55d4140323a20097bad58c0a5935b49e15d4140a5a2b1f677ad58c06f2475a7e05d41408d04bfb277ad58c073a72a23e45d4140e58b07a579ad58c0f6b3588ae45d4140e674fe9279ad58c0eabde776e55d41405025b9b27aad58c031e076b2e55d4140",-98.71053685,34.73350921666667)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.764,-1.449
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.20,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(4): s.win(F,(i+1)/(4+1),1.1,1.0,2.7,'rect')
    for i in range(3):
        s.win(Lf,(i+1)/(3+1),1.1,1.0,2.7,'rect'); s.win(Rt,(i+1)/(3+1),1.1,1.0,2.7,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W2,W2,D2,D2+2.2,2.9,3.15,mat='roof')
    for i in range(7): s.column(-W2+0.5+i*(W-1)/6,D2+2.0,0,2.9,0.11,mat='trim')
    s.win(F,0.5,1.9,0.15,2.8,'door'); s.box(-2.2,2.2,D2,D2+0.18,2.85,3.25,mat='trim')
    s.dormer(0,D2-2.2,'S',4.3,w=1.8,h=1.5,depth=1.8)
    s.chimney(-W*0.32,-1,4.8,7.4,0.85); s.chimney(W*0.3,-1,4.8,7.4,0.85); s.chimney(0,-D*0.28,4.6,7.8,1.05)
    # Stage 5 judge fix: entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination form, story count and photo proportion; Overture height 4.502501010894775 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
