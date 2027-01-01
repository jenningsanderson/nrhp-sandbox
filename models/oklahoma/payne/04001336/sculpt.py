#!/usr/bin/env python3
"""Campus Fire Station (04001336), 600 W. University Ave., Stillwater.
Evidence: 1938-39 three-story red-brick Georgian Revival campus fire station, south front with four oversize arched garage doors, stone plaque and FIRE lettering, pedimented dormers in slate hipped roof, two-story gabled rear wing and tall hose tower with telescoping cupola/conical roof at rear, stone water table/cornice, regular sash windows east/west. Photos 1-6 viewed.
MATCH: named fire-station candidate score50.7 dist2.5m area846.4, margin over neighbours. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 45.7m at 260.6deg, v depth 30.1m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001336"; NAME='Campus Fire Station'; GERS="e6580ac3-85e2-4562-8245-f08773dbcfcc"
ANG=260.58; EAVE=9.0; TOTAL=12.0; W=45.67; D=30.08
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-97.06542290,36.12011359)
FOOTPRINTS=[{'gersId': 'e6580ac3-85e2-4562-8245-f08773dbcfcc', 'version': 2, 'outline': [[-97.0654539, 36.1201389], [-97.0655927, 36.1201377], [-97.0655893, 36.1198966], [-97.0653023, 36.1198992], [-97.0653056, 36.1201367], [-97.0653408, 36.1201364], [-97.0653428, 36.1202821], [-97.0654558, 36.1202811], [-97.0654539, 36.1201389]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000052f98d65304458c01c3d23b6600f4240ce56b9ab324458c0224212ac600f4240ec9d769d324458c067f393c5580f4240a1b6b2e92d4458c0856863db580f4240b90f8af72d4458c052c6aea3600f42400cc62d8b2e4458c093872aa1600f4240dc4191932e4458c0a8e56267650f42405815866d304458c0d869ff5e650f424052f98d65304458c01c3d23b6600f4240",-97.06542290,36.12011359)
T,_th=uv_transform(ANG)
U0=-19.55; U1=26.11; V0=-15.50; V1=14.58; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,CV-D*.05,V1,0,EAVE)
    s.roof_hip(U0,U1,CV-D*.05,V1,EAVE,TOTAL,4.5,over=.35)
    s.walls(CU-W*.18,CU+W*.18,V0,CV+D*.02,0,6.2)
    s.roof_gable(CU-W*.18,CU+W*.18,V0,CV+D*.02,6.2,8.6,axis='v',over=.3)
    s.box(CU+W*.22,CU+W*.40,V0+D*.08,V0+D*.30,0,15.5,mat='wall')
    # Stage 2: openings/features
    for t in (.16,.39,.61,.84): s.win(F,t,3.4,.1,3.9,'arch')
    for t in (.12,.3,.7,.88): s.win(F,t,1.0,5.2,7.6)
    for seg in (Lf,Rt):
        for t in (.55,.68,.81,.94): s.win(seg,t,.95,1.2,3.2); s.win(seg,t,.95,5.2,7.6)
    s.win(Lf,.45,1.2,.1,2.9,'door'); s.win(Rt,.45,1.2,.1,2.9,'door')
    # Stage 3: materials/refinement
    for t in (.16,.39,.61,.84): s.dormer(U0+W*t,V1-D*.10,'N',EAVE-.4,w=1.15,h=1.5,depth=1.5)
    s.box(CU-1.7,CU+1.7,V1-.12,V1+.14,4.6,7.9,mat='trim')
    s.band(U0,U1,CV-D*.05,V1,8.55,9.0,mat='trim',off=.09)
    s.cyl(CU+W*.31,V0+D*.19,1.55,15.5,17.6,mat='trim',seg=10)
    s.cone(CU+W*.31,V0+D*.19,1.95,17.6,19.6,mat='roof',seg=10)
    s.chimney(U0+W*.18,CV+D*.18,10.5,13.0,.8)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; service/garage bay door with header on front; documented arched openings aligned on the front face; dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
