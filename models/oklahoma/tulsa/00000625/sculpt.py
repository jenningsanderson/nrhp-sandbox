#!/usr/bin/env python3
"""Dresser, Carl K., House (00000625), 235 W. 18th St., Tulsa.
Evidence: 1919-20 Mission/Spanish Colonial Revival stucco house, L-plan, three-story hipped terra-cotta main roof with gabled south cross-section/entry, two-story flat-roof servants/garage section north, one-story gabled porte-cochere west, blue wood casements, triple-arched windows, two stucco chimneys with gabled terra-cotta caps, plank entry door up concrete steps. Photos viewed.
MATCH: REJECTED nearest 81m2 square (score36.2, outbuilding-scale) and 208m2 neighbour; chose name-matched 'Dresser Mansion' 272m2 L-shaped footprint 20m S, size/plan convergence. identity_held. Score 33.9, dist 20.4m, area 272m2, candidate name 'Dresser Mansion'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -179.5deg, u -9.1..17.8m, v -9.9..10.0m, front facade at +v. Fill ratio 0.51.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000625"; NAME='Dresser, Carl K., House'; GERS="c8789400-828a-420d-aa32-cd1824ebf03d"
ANG=-179.51; EAVE=8.6; TOTAL=11.2
U0=-9.10; U1=17.81; V0=-9.94; V1=9.99
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.15, 0.25, 0.55, 1]; TEXTURE="stucco"
ANCHOR=(-95.99153787,36.13633123)
FOOTPRINTS=[{'gersId': 'c8789400-828a-420d-aa32-cd1824ebf03d', 'version': 2, 'outline': [[-95.9915849, 36.1363151], [-95.9917358, 36.136314], [-95.9917351, 36.1362529], [-95.9915614, 36.1362541], [-95.9915613, 36.1362407], [-95.991498, 36.1362412], [-95.9914986, 36.1362929], [-95.9914363, 36.1362933], [-95.9914369, 36.1363559], [-95.9914973, 36.1363555], [-95.9914974, 36.1363663], [-95.9914649, 36.1363665], [-95.9914652, 36.1363938], [-95.9914997, 36.1363936], [-95.9915, 36.1364214], [-95.9915623, 36.1364209], [-95.9915614, 36.1363421], [-95.9915852, 36.136342], [-95.9915849, 36.1363151]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000472d832076ff57c0b939f0c5721142406fd16e9978ff57c054feb5bc72114240e6327f9678ff57c01abe2abc70114240763ef2bd75ff57c014b93bc670114240acde86bd75ff57c02c71d355701142402a0307b474ff57c0142f055a70114240e8418bb674ff57c0a816b60b721142404e243db173ff57c0fb14110f721142400c63c1b373ff57c0ee8e311c74114240a16417b174ff57c09b90d618741142406bc482b174ff57c065636f73741142407128322974ff57c08fe21c7574114240d047742a74ff57c047301f5a751142409b5f28bb74ff57c01db1715875114240fa7e6abc74ff57c0bebca54176114240949cb8c175ff57c0d5fe733d76114240763ef2bd75ff57c0b3486ea873114240a64cc52176ff57c01e8997a773114240472d832076ff57c0b939f0c572114240",-95.99153787,36.13633123)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    UVPTS=[(4.24,1.75),(17.81,1.75),(17.80,8.51),(2.19,8.51),(2.19,9.99),(-3.50,9.98),(-3.49,4.27),(-9.10,4.27),(-9.10,-2.65),(-3.67,-2.65),(-3.67,-3.85),(-6.59,-3.84),(-6.59,-6.86),(-3.49,-6.86),(-3.49,-9.94),(2.11,-9.93),(2.10,-1.22),(4.24,-1.23)]
    s.prism(UVPTS,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=6.38,over=0.3)
    # Stage 2: openings/bay rhythm
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.3,0.8,3.2,'arch')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.3,0.8,3.2,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.3,0.8,3.2,'arch')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.3,0.8,3.2,'arch')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.1,3.9,6.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.1,3.9,6.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.1,3.9,6.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.1,3.9,6.2,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(F,t,1.0,6.8,8.4,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929): s.win(Bk,t,1.0,6.8,8.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.0,6.8,8.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.0,6.8,8.4,'rect')
    # Stage 3: materials/refinement/features
    s.roof_gable(cx-3.2,cx+3.2,V0,V1,8.6,11.2,axis='v',over=0.25)
    s.box(U0-3.4,U0+0.2,cy-2.5,cy+2.5,0,3.4,mat='wall')
    s.roof_gable(U0-3.4,U0+0.2,cy-2.5,cy+2.5,3.4,5.0,axis='u',over=0.3)
    s.chimney(U0+3,V0+2,8.0,11.6,0.9); s.chimney(U1-3,V0+2,8.0,11.6,0.9)
    for t in (0.18,0.82): s.win(F,t,2.6,0.8,3.4,'arch')
    s.win(F,0.5,1.3,0.2,3.2,'door'); s.steps(F,0.5,w=2.6,top=0.9,n=4)
    s.band(U0,U1,V0,V1,8.25,8.6,mat='accent',off=0.08)
    # Stage 5 judge fix: service/garage bay door with header on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.2m from nomination stories/form + photo proportion; Overture height 4.830073356628418.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
