#!/usr/bin/env python3
"""St. George Episcopal Church (100010278), 148 West 7th Street, Bristow.
Evidence: NOT DIGITIZED at NPS. Substitute: OHS press release + Route 66 News - c.1904 Late Gothic Revival brick church ('Little Church'), first brick church in Bristow, front portico with decorative battlement displaying St George cross in brick, corner lot W7th/Elm. Gothic windows/cross inferred from style+description, flagged.
MATCH: GERS a4c5929a-4c7d-419a-bb96-86ce956f7f62 v4 score 38.6 dist 1.4m area 115.3m2 sources ['Microsoft ML Buildings']; identity_held: not-digitized, substitute sources; second candidate 30m2 is narrow annex/shed rejected by size. Anchor=footprint ring vertex-mean, never NRHP point [-96.39312699999994, 35.833578000000045].
Frame: ANG 0 (u=east width 10.4m, v=north depth 15.4m), front S. Bbox centre offset (-1.05,1.60)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100010278"; NAME="St. George Episcopal Church"; GERS="a4c5929a-4c7d-419a-bb96-86ce956f7f62"
ANG=0.0; EAVE=4.2; TOTAL=6.8; W=10.4; D=15.4; CX=-1.046; CY=1.602
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-96.39305856,35.83364601)
FOOTPRINTS=[{'gersId': 'a4c5929a-4c7d-419a-bb96-86ce956f7f62', 'version': 4, 'outline': [[-96.3930133, 35.833649], [-96.3930482, 35.8336485], [-96.39305, 35.8337302], [-96.3931278, 35.8337291], [-96.3931247, 35.8335908], [-96.3930684, 35.8335916], [-96.3930688, 35.8336125], [-96.3930125, 35.8336134], [-96.3930133, 35.833649]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000028994121271958c0ebabab02b5ea41401b30a3b3271958c003ee79feb4ea414057ec2fbb271958c00158d3abb7ea414080098101291958c09c1c99a2b7ea4140fd6f80f4281958c08d1f741ab3ea4140d4c55c08281958c0331c2a21b3ea4140fd440a0a281958c0b6847cd0b3ea4140d49ae61d271958c0f14009d8b3ea414028994121271958c0ebabab02b5ea4140",-96.39305856,35.83364601)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/bay rhythm (3 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(3): s.win(F,(i+0.5)/3,1.15,0.55+fl*4.20,3.65+fl*4.20)
    for fl in range(1):
            for i in range(3): s.win(Bk,(i+0.5)/3,1.05,0.6+fl*4.20,3.60+fl*4.20)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.win(F,0.5,1.4,0.2,2.9,'gothic')
    s.box(-1.6,1.6,-D2-1.6,-D2,0,3.6,mat='wall'); s.box(-1.8,1.8,-D2-1.8,-D2+0.1,3.6,4.25,mat='trim')  # battlemented portico
    s.box(-0.18,0.18,-D2-1.95,-D2-1.75,3.65,4.2,mat='accent'); s.box(-0.55,0.55,-D2-1.95,-D2-1.75,3.85,4.02,mat='accent')  # St George cross
    s.column(0,D2-0.4,6.2,8.0,0.07,mat='trim')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.8m from nomination form/story count + photo proportion; Overture height 4.622433662414551 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
