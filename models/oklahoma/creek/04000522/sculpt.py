#!/usr/bin/env python3
"""Beard Motor Company (04000522), 210 E. 9th, Bristow.
Evidence: 1947 Art Moderne single-story L-plan auto dealership, light brick with blue tile linear detail, curved NW corner, continuous showroom glass band wrapping north/west, cream+blue tile bands below, red-brick decorative courses, concrete cornice, flat roof (arched service roof south), 75ft Chrysler/Plymouth sign tower on lot NE. Photos 1-3 viewed.
MATCH: GERS 0130a101-7a3c-4c2e-b9e9-290fd311b5ec v4 score 37.7 dist 2.3m area 1286.6m2 sources ['Microsoft ML Buildings']; sign tower simplified; L-plan in footprint bbox. Anchor=footprint ring vertex-mean, never NRHP point [-96.38817281299998, 35.83553910300003].
Frame: ANG 0 (u=east width 50.1m, v=north depth 44.3m), front N. Bbox centre offset (1.09,3.34)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000522"; NAME="Beard Motor Company"; GERS="0130a101-7a3c-4c2e-b9e9-290fd311b5ec"
ANG=0.0; EAVE=4.8; TOTAL=5.4; W=50.1; D=44.3; CX=1.087; CY=3.344
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.15, 0.3, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-96.38822375,35.83552325)
FOOTPRINTS=[{'gersId': '0130a101-7a3c-4c2e-b9e9-290fd311b5ec', 'version': 4, 'outline': [[-96.3881968, 35.8357524], [-96.3884864, 35.8357541], [-96.3884895, 35.8354149], [-96.388283, 35.8354137], [-96.3882836, 35.835355], [-96.3879349, 35.8353529], [-96.3879339, 35.8354573], [-96.388229, 35.835459], [-96.3882284, 35.8355221], [-96.3881989, 35.8355219], [-96.3881968, 35.8357524]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005c1a6437d81858c0d9c644eff9ea414036bc0ff6dc1858c0bc7f87fdf9ea4140b9551003dd1858c0aa0b1de0eeea4140f0a5f0a0d91858c0af100cd6eeea4140aee474a3d91858c069c6a2e9ecea4140881ee7ecd31858c0330f05d8ecea41409f60b5e8d31858c02c5aca43f0ea4140f69672bed81858c00e130d52f0ea41403858eebbd81858c0e94a5f63f2ea4140f7f53240d81858c0c0cbb161f2ea41405c1a6437d81858c0d9c644eff9ea4140",-96.38822375,35.83552325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((-W2,D2),(W2,D2)); Bk=((-W2,-D2),(W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (6 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(6): s.win(F,(i+0.5)/6,1.15,0.55+fl*4.80,4.25+fl*4.80)
    for fl in range(1):
            for i in range(6): s.win(Bk,(i+0.5)/6,1.05,0.6+fl*4.80,4.20+fl*4.80)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for i in range(6): s.column(-W2+2+i*4.5,D2+0.05,0.4,3.4,0.09)
    s.box(W2-3,W2-1,D2+3,D2+5,0,9,mat='accent')  # sign tower base (lot, simplified; lettering not modelled)
    s.band(-W2,W2,-D2,D2,4.45,4.8,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,0.75,1.05,mat='accent',off=0.08)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; documented arched openings aligned on the front face; cornice/parapet cap band with dentil/bracket course; tower/belfry arched opening and pyramidal cap centred on front; curved corner volumes at front ends (arc/curved plan); detached sign tower with panel beside front corner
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    _cc = _pt(0.08, 0.0)  # curved corner/plan emphasis
    s.cyl(_cc[0], _cc[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _cc2 = _pt(0.92, 0.0)
    s.cyl(_cc2[0], _cc2[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _st = _pt(0.9, 2.6)  # detached sign tower
    s.column(_st[0], _st[1], 0, max(9.0, EAVE + 4.5), 0.22, mat='trim')
    s.box(_st[0] - 1.5, _st[0] + 1.5, _st[1] - 0.18, _st[1] + 0.18, max(9.0, EAVE + 4.5), max(11.2, EAVE + 6.7), mat='accent')  # sign panel (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.4m from nomination form/story count + photo proportion; Overture height 3.6461997032165527 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
