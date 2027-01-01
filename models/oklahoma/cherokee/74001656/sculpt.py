#!/usr/bin/env python3
"""Cherokee National Jail (74001656), Choctaw St. and Water Ave., Tahlequah.
Evidence: Cherokee National Jail, hand-cut sandstone originally 2-story+basement 60x50ft, third floor gone flat roof in nomination, 9x12ft porches north/south, small windows. Photo p1 viewed (1-story stone mass + porch).
Match: REJECT nearest 72m2 fragment; choose 296m2 candidate score14.3 dist25.7m by 60x50ft size convergence, identity_held. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.88m at 53.9deg, v depth 19.66m, front facade at +v, centre offset (1.85,0.28).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74001656"; NAME='Cherokee National Jail'; GERS="77c01aa3-ff82-4e4d-8a69-a2cb47133fe9"
ANG=53.9; EAVE=4.8; TOTAL=5.6; W=21.88; D=19.66; CU=1.85; CV=0.28
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-94.96724252,35.91228890)
FOOTPRINTS=[{"gersId": "77c01aa3-ff82-4e4d-8a69-a2cb47133fe9", "version": 2, "outline": [[-94.9672503, 35.9122183], [-94.9671948, 35.9121926], [-94.9670885, 35.912343], [-94.9671634, 35.9123777], [-94.9671903, 35.9123396], [-94.9672953, 35.9123882], [-94.9673529, 35.9123066], [-94.967299, 35.9122816], [-94.9673306, 35.912237], [-94.9672601, 35.9122044], [-94.9672503, 35.9122183]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f562cd6de7bd57c007a8ba91c3f441401fb70485e6bd57c09c5324bac2f441409df529c7e4bd57c005dec9a7c7f44140d8385101e6bd57c0c38cdfcac8f441408ae02472e6bd57c0416c448bc7f44140c5c48b2ae8bd57c0cf20f422c9f44140354c231ce9bd57c065767176c6f44140069d103ae8bd57c00c5fbaa4c5f44140e2da9abee8bd57c0bf99982ec4f44140720ee896e7bd57c037a2201dc3f44140f562cd6de7bd57c007a8ba91c3f44140",-94.96724252,35.91228890)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat="roof")  # flat roof/parapet cap
    # Stage 2: openings/features (bay rhythm from evidence)
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 1
        if abs(t-0.5)>0.6/4: s.win(F,t,1.05,0.95,1.85)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,0.95,1.85); s.win(Rt,t,0.95,0.95,1.85)  # sides floor 1
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,0.95,1.85)  # rear floor 1
    for t in [0.125, 0.375, 0.625, 0.875]:  # front floor 2
        s.win(F,t,1.05,3.35,4.25)
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,0.95,3.35,4.25); s.win(Rt,t,0.95,3.35,4.25)  # sides floor 2
    for t in [0.167, 0.5, 0.833]: s.win(Bk,t,0.95,3.35,4.25)  # rear floor 2
    s.win(F,0.5,1.25,0.12,2.7,'door')  # main entry
    # Stage 3: materials/refinement + documented features
    s.band(U0,U1,V0,V1,5.449999999999999,5.949999999999999,mat="trim",off=0.1)  # parapet coping
    s.box(CU-10.06,CU+10.06,V1,V1+1.9,0,0.22,mat="trim")  # porch deck
    s.box(CU-10.06,CU+10.06,V1,V1+2.0,2.92,3.1,mat="roof")  # porch roof tier 1
    for i in range(7): s.column(CU-10.06+20.13*(i+0.5)/7,V1+1.75,0.0,2.92,0.11,mat="trim")
    s.steps(F,0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 5.6m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
