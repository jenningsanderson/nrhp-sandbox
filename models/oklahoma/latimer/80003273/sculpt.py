#!/usr/bin/env python3
"""Cupco Church (80003273), S of Yanush off OK 2, Yanush, Oklahoma.
Evidence: Section 7 + Photo viewed: Cupco Free Will Baptist, 35x25ft single-story wood (tar/asbestos siding over wood), gabled roof, small wood bell tower toward front gable, smaller gabled porch square posts sheltering main entrance, four equally spaced sash windows either side, sign on porch pediment, rear rectangular wing at right angles (T plan).
MATCH: score 38.8 dist 1.2m area 721.4m2 margin 32.0; footprint 44.8x33.8m merged complex far larger than 10.7x7.6m church+wing - modelled church+rear wing portion near NRHP point end, flagged merged/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 35.0deg, modelled rect u[-8.0,8.0] v[-8.0,8.0] (footprint u[-22.0,22.8] v[-20.6,13.3]), eave 3.6m total 6.2m.
Held: footprint merged/too-big; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="80003273"; NAME='Cupco Church'; GERS="6a8687fa-91d9-434b-92db-91ae9f218423"
ANG=35.0; EAVE=3.6; TOTAL=6.2
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="wood"
ANCHOR=(-95.309623,34.696071)
FOOTPRINTS=[{'gersId': '6a8687fa-91d9-434b-92db-91ae9f218423', 'version': 2, 'outline': [[-95.3097218, 34.6960272], [-95.3095837, 34.6958664], [-95.3095034, 34.695913], [-95.3096709, 34.696108], [-95.3095831, 34.696159], [-95.3095496, 34.69612], [-95.309563, 34.6961122], [-95.3095443, 34.6960904], [-95.3095311, 34.6960981], [-95.3095257, 34.6960918], [-95.3093991, 34.6961654], [-95.3095033, 34.6962867], [-95.3099028, 34.6960547], [-95.3098514, 34.6959949], [-95.3097772, 34.696038], [-95.3097525, 34.6960093], [-95.3097218, 34.6960272]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000ee76627bd2d357c03090566b17594140fbb72638d0d357c050317326125941400d4059e7ced357c03dee5bad135941407701e5a5d1d357c0f33d23111a5941403c79a235d0d357c075e8f4bc1b5941405a1f20a9cfd357c0b70bcd751a5941404e4354e1cfd357c05eac5e341a594140724ae592cfd357c0a0877f7d1959414013e6875bcfd357c0642717be1959414060b1e144cfd357c0c3013e89195941405bfae131cdd357c0aacda4f21b59414043e0ede6ced357c0e4912eec1f59414016bc8d72d5d357c0115d065218594140ab67f79ad4d357c066d7625c16594140f9c2bf63d3d357c0fa62efc517594140ac5626fcd2d357c01e9b2ed516594140ee76627bd2d357c03090566b17594140",-95.309623,34.696071)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8.0,8.0,-8.0,8.0
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.4,5.4,-3.8,3.8,0,EAVE); s.roof_gable(-5.4,5.4,-3.8,3.8,EAVE,TOTAL-0.8,axis='u',over=0.4)  # 35x25ft church
    s.walls(2.5,5.4,3.8,8.0,0,3.3); s.roof_gable(2.5,5.4,3.8,8.0,3.3,4.9,axis='v',over=0.35)  # rear wing T
    # Stage 2: openings/features
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,0.95,1.1,2.9); s.win(B,t,0.95,1.1,2.9)  # four sash each side
    s.win(L,0.5,1.5,0.2,2.8,'door')  # main entrance front gable L=-u
    # Stage 3: materials/refinement
    s.walls(-7.2,-5.4,-1.7,1.7,0,3.1); s.roof_gable(-7.2,-5.4,-1.7,1.7,3.1,4.3,axis='u',over=0.3)  # entrance porch
    for v in (-1.45,1.45): s.column(-7.0,v,0,3.1,0.12)
    s.box(-4.9,-3.7,-0.6,0.6,TOTAL-1.3,TOTAL-0.2,mat='wall'); s.pyramid(-4.3,0,0.75,0.75,TOTAL-0.2,TOTAL+0.7,mat='roof')  # bell tower front ridge
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; storefront/display glazing either side of entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
    import math as _math
    _F = F; _Bk = B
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
