#!/usr/bin/env python3
"""Tulsa Fire Alarm Building (03000879), 1010 E 8th St., Tulsa.
Evidence: One-story Art Deco fire alarm building, buff brick, terra-cotta Mayan/fire-themed frieze, limestone base, square base inset octagonal plan, flat roof, five-bay north facade, original garage west in same materials, flagpole base centered before entry. Text read.
MATCH: score46.1 name Fire Alarm Building 15.5m, 353m2; margin over 97m2 neighbour. Score 46.1, dist 15.5m, area 353m2, candidate name 'Fire Alarm Building'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.2deg, u -11.9..11.1m, v -9.5..10.1m, front facade at +v. Fill ratio 0.78.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000879"; NAME='Tulsa Fire Alarm Building'; GERS="c3527a40-7d0b-473e-a72d-9dce51f3ddb3"
ANG=0.21; EAVE=5.2; TOTAL=5.9
U0=-11.94; U1=11.10; V0=-9.46; V1=10.06
WALL=[0.82, 0.72, 0.52, 1]; ROOF=[0.35, 0.32, 0.28, 1]; ACCENT=[0.55, 0.42, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-95.97912806,36.14980649)
FOOTPRINTS=[{'gersId': 'c3527a40-7d0b-473e-a72d-9dce51f3ddb3', 'version': 2, 'outline': [[-95.9790454, 36.1498977], [-95.9792159, 36.1498972], [-95.9792157, 36.1498535], [-95.9792611, 36.1498533], [-95.9792607, 36.1497747], [-95.9792083, 36.1497748], [-95.9792082, 36.1497576], [-95.9791679, 36.1497208], [-95.9790821, 36.1497218], [-95.9790365, 36.1497608], [-95.9790366, 36.1497771], [-95.9790045, 36.1497772], [-95.9790048, 36.1498622], [-95.9790452, 36.1498621], [-95.9790454, 36.1498977]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000279309aea8fe57c0709f0bd92f134240498e2a79abfe57c088e1d9d42f134240b4ce5378abfe57c077d844662e134240aeafbf36acfe57c04d5997642e13424084301235acfe57c055223fd12b134240311e4a59abfe57c0eae115d22b13424067bede58abfe57c0ea29cd412b134240c0f2d6afaafe57c0f6c3190d2a13424056e6f747a9fe57c0c73f7d152a134240c845b588a8fe57c0851ca55c2b13424092a52089a8fe57c0491861e52b134240c2887d02a8fe57c0ded737e62b13424021a8bf03a8fe57c00cf43faf2e13424092d332ada8fe57c0773469ae2e134240279309aea8fe57c0709f0bd92f134240",-95.97912806,36.14980649)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.5,1.1,4.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.5,1.1,4.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,1.5,1.1,4.2,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Rt,t,1.5,1.1,4.2,'rect')
    # Stage 3: materials/refinement/features
    s.band(U0,U1,V0,V1,4.55,5.2,mat='accent',off=0.12)
    s.band(U0,U1,V0,V1,0.0,0.85,mat='trim',off=0.1)
    s.win(F,0.5,1.7,0.2,3.6,'door'); s.steps(F,0.5,w=3,top=0.6,n=3)
    s.column(cx,V1+3.2,0,7.5,0.07,mat='trim')
    for u,v in ((U0+1.6,V1-1.6),(U1-1.6,V1-1.6)):
     s.box(u-1.1,u+1.1,v-1.1,v+1.1,5.2,5.75,mat='accent')
    # Stage 5 judge fix: service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 5.9m from nomination stories/form + photo proportion; Overture height 4.6512579917907715.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
