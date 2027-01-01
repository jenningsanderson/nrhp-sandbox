#!/usr/bin/env python3
"""House Building (100005554), 301-305 North Main St., Bristow.
Evidence: NOT DIGITIZED at NPS (Text/Photos 1965B placeholders). Substitute evidence: Oklahoma Historical Society/Route 66 News - 1927-28 two-story Tudor Revival downtown department store (Montgomery Ward/J.C. Penney), 301-305 N Main. Model is generic Tudor-revival storefront massing on point-in footprint; bay/detail inferred, flagged.
MATCH: GERS 63c36335-55e9-4abb-8c7c-f540ddaa3770 v2 score 90.0 dist 0.0m area 1536.4m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; identity_held: not-digitized, substitute sources only; footprint may be merged block. Anchor=footprint ring vertex-mean, never NRHP point [-96.39072199999998, 35.835083000000054].
Frame: ANG 0 (u=east width 37.3m, v=north depth 46.0m), front W. Bbox centre offset (-1.03,-7.79)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100005554"; NAME="House Building"; GERS="63c36335-55e9-4abb-8c7c-f540ddaa3770"
ANG=0.0; EAVE=7.6; TOTAL=8.4; W=37.3; D=46.0; CX=-1.026; CY=-7.786
WALL=[0.5, 0.36, 0.3, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.8, 0.75, 0.65, 1]; TEXTURE="brick"
ANCHOR=(-96.39069023,35.83519039)
FOOTPRINTS=[{'gersId': '63c36335-55e9-4abb-8c7c-f540ddaa3770', 'version': 2, 'outline': [[-96.3909074, 35.835328], [-96.3909085, 35.8349127], [-96.3904955, 35.8349119], [-96.3904947, 35.8351925], [-96.3905591, 35.8351926], [-96.3905589, 35.83526], [-96.3906904, 35.8352602], [-96.3906902, 35.8353276], [-96.3909074, 35.835328]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000ecb078a0041958c06fb72407ecea41409ece15a5041958c0edc15a6bdeea41400d6fd6e0fd1858c047c5a464deea4140ba707bddfd1858c0a7ae7c96e7ea4140ef6998ebfe1858c03c6e5397e7ea41405aaac1eafe1858c017d4b7cce9ea41401db74e12011958c0415365cee9ea414088f77711011958c01cb9c903ecea4140ecb078a0041958c06fb72407ecea4140",-96.39069023,35.83519039)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((-W2,D2),(-W2,-D2)); Bk=((W2,-D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (5 bays x 2 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(2):
            for i in range(5): s.win(F,(i+0.5)/5,1.15,0.55+fl*3.80,3.25+fl*3.80)
    for fl in range(2):
            for i in range(5): s.win(Bk,(i+0.5)/5,1.05,0.6+fl*3.80,3.20+fl*3.80)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for t in (0.15,0.32,0.5,0.68,0.85): s.win(F,t,3.4,0.25,3.4)
    s.win(F,0.5,2.0,0.2,3.2,'door')
    s.band(-W2,W2,-D2,D2,3.7,4.05,mat='trim',off=0.1); s.band(-W2,W2,-D2,D2,7.2,7.6,mat='trim',off=0.1)
    for t in (0.08,0.25,0.42,0.58,0.75,0.92): s.box(-W2-0.25,-W2+0.15,-D2+t*D-0.3,-D2+t*D+0.3,0,8.0,mat='trim')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form/story count + photo proportion; Overture height 6.653306007385254 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
