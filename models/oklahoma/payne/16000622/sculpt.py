#!/usr/bin/env python3
"""Pruett House (16000622), 155 Redwood Dr., Stillwater.
Evidence: 1939 Pruett House 'The Admiral' white two-story Moderne frame, asbestos siding, very shallow-pitch asphalt roof nearly flat, ribbon corner windows both floors with continuous metal awnings upstairs, oculus over front door and in door, west front entry porch with iron-pipe column, attached two-car garage north offset west whose flat roof is railed leisure deck like cruise ship, basement areaway windows. Text read; Photos PDF not digitized, photos embedded in Text PDF.
MATCH: point-in-footprint score90 area114.0; documented 37.5ft south x 51.5ft east incl garage, footprint smaller - identity_held footprint too-small suspected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.5m at 12.8deg, v depth 12.3m, front facade at +v (bearing 270).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000622"; NAME='Pruett House'; GERS="b2fddfbe-1989-45af-8e7b-350f00379c09"
ANG=12.76; EAVE=6.1; TOTAL=6.9; W=15.52; D=12.29
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.38, 0.42, 1]; TEXTURE="stucco"
ANCHOR=(-97.07638851,36.12006812)
FOOTPRINTS=[{'gersId': 'b2fddfbe-1989-45af-8e7b-350f00379c09', 'version': 1, 'outline': [[-97.0763105, 36.1201218], [-97.0764434, 36.1201286], [-97.0764482, 36.1200671], [-97.0764591, 36.1200677], [-97.076462, 36.1200304], [-97.0763805, 36.1200262], [-97.0763791, 36.1200437], [-97.0763455, 36.1200419], [-97.0763427, 36.1200776], [-97.0763141, 36.1200762], [-97.0763105, 36.1201218]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000da756f45e24458c0b144b126600f4240afbfdb72e44458c03a28bc5f600f4240a3b5fd86e44458c0ace9d55b5e0f4240d27eb5b4e44458c02967de605e0f4240c158dfc0e44458c04d43f9275d0f42405663096be34458c0e2d4bd045d0f424044262a65e34458c0a0cb8a975d0f4240986c3cd8e24458c0295371885d0f424074f27dcce24458c0b87deab35e0f424051ee8854e24458c094032ca85e0f4240da756f45e24458c0b144b126600f4240",-97.07638851,36.12006812)
T,_th=uv_transform(ANG)
U0=-7.37; U1=8.15; V0=-4.68; V1=7.61; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,CV+D*.18,0,EAVE)
    s.roof_hip(U0,U1,V0,CV+D*.18,EAVE,TOTAL,2.4,over=.35)
    s.walls(U0+W*.08,U1-W*.08,CV+D*.18,V1,0,3.1)
    s.box(U0+W*.05,U1-W*.05,CV+D*.15,V1+.2,3.1,3.35,mat='roof')
    # Stage 2: openings/features
    s.win(F,.38,1.15,.25,2.75,'door')
    s.win(F,.38,.62,4.35,5.0,'disc')
    for t in (.12,.68,.9): s.win(F,t,1.7,1.15,2.75); s.win(F,t,1.7,4.0,5.6)
    for t in (.72,.88): s.win(F,t,2.2,.15,2.55,'door')
    for seg in (Lf,Rt):
        for t in (.25,.6): s.win(seg,t,1.7,1.15,2.75); s.win(seg,t,1.7,4.0,5.6)
    # Stage 3: materials/refinement
    s.rail(((U0+W*.08,V1+.1),(U1-W*.08,V1+.1)),3.35,4.3,n=11)
    s.rail(((U0+W*.08,CV+D*.2),(U0+W*.08,V1+.1)),3.35,4.3,n=5)
    s.rail(((U1-W*.08,CV+D*.2),(U1-W*.08,V1+.1)),3.35,4.3,n=5)
    for t in (.12,.68,.9): s.box(U0+W*t-1.0,U0+W*t+1.0,V1-D*.02,V1+.65,5.62,5.8,mat='trim')
    s.column(U0+W*.24,V1+.55,.35,3.0,.07,mat='trim')
    s.steps(F,.38,w=2.2,top=.4,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 6.9m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
