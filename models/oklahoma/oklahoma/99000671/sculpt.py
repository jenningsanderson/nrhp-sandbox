#!/usr/bin/env python3
"""Smith and Kernke Funeral Directors (99000671), 1401 NW 23rd St., Oklahoma City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF first photo viewed (cache-ok7-6). Mission/Spanish Colonial Revival stucco funeral home 1939, T plan: chapel wing plus two-story east-west work area, half-hexagon at junction, heavy sand stucco, red Spanish tile single gable over chapel and tile mansards on work area, flat remainder, steel casements/cast-stone sills, art-glass principal window.
MATCH: chosen GERS 6bfd98c6-50ce-42a4-8692-f00a90065180 v2 score 29.8 dist 10.2 m area 700.5 m2 name=None. Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held.
Frame: u at 0 deg, front facade at +v (90 deg math), modelled 26.7 x 34.1 m within footprint extents, centre offset (-3.0,0.9) m from anchor. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99000671"; NAME="Smith and Kernke Funeral Directors"; GERS="6bfd98c6-50ce-42a4-8692-f00a90065180"
ANG=0; EAVE=7; TOTAL=9.2; W=26.71; D=34.11; UC=-2.97; VC=0.85
U0=UC-W/2; U1=UC+W/2; V0=VC-D/2; V1=VC+D/2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.55, 0.25, 0.16, 1]; ACCENT=[0.38, 0.16, 0.13, 1]; TEXTURE="stucco"
ANCHOR=(-97.53463481,35.49355950)
FOOTPRINTS=[
 {'gersId': '6bfd98c6-50ce-42a4-8692-f00a90065180', 'version': 2, 'outline': [[-97.5345202, 35.4937215], [-97.5348149, 35.4937215], [-97.5347822, 35.4934422], [-97.5347395, 35.493444], [-97.5347395, 35.4934129], [-97.5346113, 35.4934129], [-97.5346113, 35.4935622], [-97.5345618, 35.4935622], [-97.5345618, 35.4935768], [-97.5345202, 35.4935768], [-97.5345202, 35.4937215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000004a833694356258c081ea1f4432bf4140773a46683a6258c081ea1f4432bf4140e8de1edf396258c0afbb2f1d29bf41404818062c396258c02634492c29bf41404818062c396258c05776662728bf41409c645012376258c05776662728bf41409c645012376258c05ac5d10b2dbf4140382cb242366258c05ac5d10b2dbf4140382cb242366258c03c084b862dbf41404a833694356258c03c084b862dbf41404a833694356258c081ea1f4432bf4140",-97.53463481,35.49355950)
T,_th=uv_transform(ANG)
_thd=math.radians(ANG); UVPTS=[(x*math.cos(_thd)+y*math.sin(_thd),-x*math.sin(_thd)+y*math.cos(_thd)) for x,y in PTS]
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint-rooted massing 26.7 x 34.1 m, eave 7 m
    s.walls(U0,U1,V0,V0+D*0.62,0,EAVE); s.walls(U0+W*0.08,U0+W*0.42,V0+D*0.62,V1,0,EAVE*0.82)
    s.roof_gable(U0,U1,V0,V0+D*0.62,EAVE,TOTAL,axis='u',over=0.35); s.roof_gable(U0+W*0.08,U0+W*0.42,V0+D*0.62,V1,EAVE*0.82,TOTAL*0.92,axis='v',over=0.3)
    # Stage 2: openings / bay rhythm from nomination + photo
    for i in range(8):
        t=(i+0.5)/8
        if abs(t-0.5)>0.01 or 2>2: s.win(F,t,1.5,0.35,3.15,'arch')
        for fl in range(1,2): s.win(F,t,1.23,fl*3.50+0.55,fl*3.50+3.05,'arch')
    for i in range(5):
        t=(i+0.5)/5
        for fl in range(2): s.win(Lf,t,1.20,fl*3.50+0.55,fl*3.50+3.05,'arch'); s.win(Rt,t,1.20,fl*3.50+0.55,fl*3.50+3.05,'arch')
    for i in range(4): s.win(Bk,(i+0.5)/4,1.20,3.50+0.55,3.50+3.05,'arch')
    s.win(F,0.5,1.9,0.05,2.9,'door')
    # Stage 3: materials/refinement - documented identity features
    s.box(U0+W*0.12,U1-W*0.12,V1,V1+0.18,7.2,8.3,mat='accent')  # documented sign band, lettering not modelled
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7 m/total 9.2 m from 2 documented floor(s)/photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
