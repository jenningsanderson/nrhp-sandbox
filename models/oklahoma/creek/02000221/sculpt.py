#!/usr/bin/env python3
"""Frank, John, House (02000221), 1300 Luker Ln., Sapulpa.
Evidence: 1955 Bruce Goff one-story organic house: arc plan, outer street wall clad in barrel terra-cotta roof tile with recessed fixed windows, inner courtyard glazed brick/tile lace screen, paired curved planter/bathroom forms, bridge over reflecting pool, combination flat+shed roof, conical fireplace through skylight, light-green glazed brick. Photos 1-3 viewed (terraces, tile wall, carport wing).
MATCH: GERS 311f539c-cd17-463f-8580-729c986bdf6c v4 score 90.0 dist 0.0m area 919.1m2 sources ['Microsoft ML Buildings']; arc plan approximated in footprint rectangle; identity strong point-in-footprint. Anchor=footprint ring vertex-mean, never NRHP point [-96.10314285399994, 35.985753429000056].
Frame: ANG 0 (u=east width 19.6m, v=north depth 58.7m), front W. Bbox centre offset (-4.62,-2.27)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000221"; NAME="Frank, John, House"; GERS="311f539c-cd17-463f-8580-729c986bdf6c"
ANG=0.0; EAVE=3.6; TOTAL=4.6; W=19.6; D=58.7; CX=-4.616; CY=-2.267
WALL=[0.62, 0.38, 0.28, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.45, 0.62, 0.5, 1]; TEXTURE="tile"
ANCHOR=(-96.10306731,35.98584911)
FOOTPRINTS=[{'gersId': '311f539c-cd17-463f-8580-729c986bdf6c', 'version': 4, 'outline': [[-96.103056, 35.9860926], [-96.1032196, 35.9860942], [-96.1032275, 35.9855647], [-96.1030575, 35.985563], [-96.1030555, 35.9856954], [-96.103011, 35.985695], [-96.1030105, 35.9857264], [-96.1030534, 35.9857268], [-96.1030504, 35.9859308], [-96.1030101, 35.9859304], [-96.1030096, 35.985963], [-96.1030579, 35.9859635], [-96.103056, 35.9860926]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000056a3178980658c0efe9454838fe4140999361269b0658c03ce3b15538fe4140102384479b0658c0c84bedfb26fe4140e2067c7e980658c0e692aaed26fe4140118b1876980658c0a86851442bfe4140350873bb970658c0556af6402bfe414041295ab9970658c0e3665d482cfe414076af496d980658c03765b84b2cfe4140be75b460980658c03f0ffffa32fe414018aaacb7970658c0ec10a4f732fe414023cb93b5970658c074081c0934fe41400b862980980658c05cc64d0d34fe4140056a3178980658c0efe9454838fe4140",-96.10306731,35.98584911)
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
    s.roof_shed_v(-W2,W2,-D2,D2,EAVE,TOTAL,over=0.35)
    # Stage 2: openings/bay rhythm (7 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(7): s.win(F,(i+0.5)/7,1.15,0.55+fl*3.60,3.05+fl*3.60)
    for fl in range(1):
            for i in range(7): s.win(Bk,(i+0.5)/7,1.05,0.6+fl*3.60,3.00+fl*3.60)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.cyl(0,0,1.6,3.2,5.6,mat='accent')  # conical fireplace through skylight
    for u in (-W2+2,W2-2): s.box(u-1.4,u+1.4,-D2-0.5,-D2+1.2,0,2.6,mat='accent')  # curved planter pedestals (courtyard)
    s.box(-3,3,-D2-2.2,-D2-0.4,0.15,0.45,mat='trim')  # bridge over reflecting pool
    s.band(-W2,W2,-D2,D2,3.35,3.6,mat='trim',off=0.09)
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band; curved corner volumes at front ends (arc/curved plan)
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    _cc = _pt(0.08, 0.0)  # curved corner/plan emphasis
    s.cyl(_cc[0], _cc[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _cc2 = _pt(0.92, 0.0)
    s.cyl(_cc2[0], _cc2[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.6m from nomination form/story count + photo proportion; Overture height 5.5570387840271 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
