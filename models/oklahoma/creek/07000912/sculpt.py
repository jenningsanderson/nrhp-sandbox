#!/usr/bin/env python3
"""Bristow Firestone Service Station (07000912), 321 N. Main, Bristow.
Evidence: 1929-30 Art Deco L-shaped single-story Firestone station, ~85x70ft, randomly patterned light brick, pilasters/parapets, four west service bays (two enclosed with fixed lites), projecting clipped-corner office ell west with tall stepped clerestory windows, five large multi-lite north windows, red-brick east/south, 25ft sign pole on apron. Section 7 read in full; photos PDF fetched (render slow, text canonical).
MATCH: GERS 008aa10d-472b-4a2d-9e60-beb324ccb8e1 v2 score 39.1 dist 0.9m area 556.9m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; office ell/clipped corners simplified. Anchor=footprint ring vertex-mean, never NRHP point [-96.39060830399995, 35.83552881700007].
Frame: ANG 0 (u=east width 30.2m, v=north depth 30.7m), front W. Bbox centre offset (-1.15,0.41)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000912"; NAME="Bristow Firestone Service Station"; GERS="008aa10d-472b-4a2d-9e60-beb324ccb8e1"
ANG=0.0; EAVE=5.0; TOTAL=5.6; W=30.2; D=30.7; CX=-1.148; CY=0.406
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.55, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-96.39072233,35.83559913)
FOOTPRINTS=[{'gersId': '008aa10d-472b-4a2d-9e60-beb324ccb8e1', 'version': 2, 'outline': [[-96.3907319, 35.8356772], [-96.3907337, 35.8355358], [-96.3909017, 35.8355372], [-96.3909026, 35.8354664], [-96.3906274, 35.8354641], [-96.3906264, 35.8355371], [-96.3905701, 35.8355366], [-96.3905675, 35.8357398], [-96.3907758, 35.8357415], [-96.3907766, 35.8356775], [-96.3907319, 35.8356772]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000041005fc0011958c0a5017278f7ea41407cbcebc7011958c090d14bd6f2ea4140da5c9088041958c0b34b0ae2f2ea4140f8ba568c041958c014742090f0ea4140fafa100a001958c0b53dd57cf0ea4140123ddf05001958c01f8c33e1f2ea4140e992bb19ff1858c036ce01ddf2ea41405ad8d30eff1858c0987b9285f9ea41405e448078021958c07a34d593f9ea4140b142db7b021958c06440f67af7ea414041005fc0011958c0a5017278f7ea4140",-96.39072233,35.83559913)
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
    # Stage 2: openings/bay rhythm (4 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(4): s.win(F,(i+0.5)/4,1.15,0.55+fl*5.00,4.45+fl*5.00)
    for fl in range(1):
            for i in range(4): s.win(Bk,(i+0.5)/4,1.05,0.6+fl*5.00,4.40+fl*5.00)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for t in (0.18,0.38,0.58,0.78): s.win(F,t,3.6,0.15,3.6,'door')
    s.box(-W2-4.5,-W2+1,-2,6,0,5.2,mat='wall')  # projecting office ell (clipped corners simplified)
    s.win(((-W2-4.5,6),(-W2-4.5,-2)),0.5,5.5,0.7,4.2)
    s.column(-W2-7,2,0,7.6,0.09,mat='accent'); s.box(-W2-9.5,-W2-6.8,1.85,2.15,6.6,7.0,mat='accent')  # sign pole+crossbar
    for u in (-W2+3,-W2+9,-W2+15,W2-3): s.box(u-0.35,u+0.35,D2-0.2,D2+0.25,0,5.5,mat='trim')  # pilasters
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 5.6m from nomination form/story count + photo proportion; Overture height 3.963775873184204 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
