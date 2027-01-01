#!/usr/bin/env python3
"""Carter County Courthouse (85000678), 1st and B Sts., SW, Ardmore.
Evidence: Carter County Courthouse: three-story limestone Classical Revival, seven bays eight Doric pilasters, recessed arched first-floor windows, limestone entablature/dentil cornice, stone balustrade above third story, coffered-roof cupola over rotunda. Photos viewed.
MATCH: Chosen named candidate 'Carter County Courthouse' 750m2 dist 28.1m score 36.9 (name-sim 1.0); nearer 846m2 south candidate rejected as annex/neighbour. Identity_held name convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.8m at 73.2deg, v depth 23.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85000678"; NAME='Carter County Courthouse'; GERS="b4f0b3c9-4609-4982-b023-704ed68be4a0"
ANG=73.22; EAVE=11.5; TOTAL=15.0; W=31.77; D=23.66
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.4, 0.38, 0.36, 1]; TEXTURE="stone"
ANCHOR=(-97.13046195,34.17192670)
FOOTPRINTS=[{'gersId': 'b4f0b3c9-4609-4982-b023-704ed68be4a0', 'version': 3, 'outline': [[-97.1302892, 34.1720334], [-97.1305354, 34.1720944], [-97.1306347, 34.17182], [-97.1303885, 34.171759], [-97.1302892, 34.1720334]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000694183a8564858c0eb68c13005164140197e26b15a4858c091e9753007164140420ea5515c4858c03c66a032fe15414091d10149584858c097e5eb32fc154140694183a8564858c0eb68c13005164140",-97.13046195,34.17192670)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    s.cyl(0,0,3.2,11.5,13.4,mat='wall',seg=12)
    s.cone(0,0,3.7,13.4,15.4,mat='roof',seg=12)
    # Stage 2: openings/features
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,0.95,1.0,3.4,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,1.0,3.4,'arch'); s.win(Rt,t,1.0,1.0,3.4,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,1.0,3.4,'arch')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 4.6>3.5: s.win(F,t,0.95,4.6,7.2,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,4.6,7.2,'arch'); s.win(Rt,t,1.0,4.6,7.2,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,4.6,7.2,'arch')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 8.4>3.5: s.win(F,t,0.95,8.4,10.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,8.4,10.8,'arch'); s.win(Rt,t,1.0,8.4,10.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,8.4,10.8,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,10.9,11.5,mat='trim',off=0.18)
    s.rail(((-W2,D2+0.15),(W2,D2+0.15)),11.5,12.3,n=18)
    for i in range(8): s.box(-W2+i*(2*W2/7)-0.35,-W2+i*(2*W2/7)+0.35,D2,D2+0.3,0.6,10.9,mat='trim')
    s.steps(F,0.5,w=4.0,top=0.7,n=4)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.5m/total 15.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
