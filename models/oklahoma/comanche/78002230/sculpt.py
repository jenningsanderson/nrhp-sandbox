#!/usr/bin/env python3
"""Meers Mining Camp (78002230), 20 mi. (32 km) NW of Lawton, Lawton.
Evidence: Meers Store: single frame false-fronted south section c.1902-03 former drugstore with later north additions, weathered wood siding, storefront door/windows, multiple painted signs (Meers/Royal Crown/Coca-Cola; lettering not modelled), stone steps, cafe/post office/gas station use. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, named 'Meers', 846.5m2 merged store+additions footprint; identity confident, complex flag. Chosen GERS f6fdbd2a-ba98-4e65-b9b0-384b339dd22e v2, score 90.0, dist 0.0m, area 846.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.57943296785713, 34.78259404285714), never NRHP point [-98.57955004299998, 34.782635811000034].
Frame: u width 32.47m at 8.3deg, v depth 50.56m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002230"; NAME='Meers Mining Camp'; GERS="f6fdbd2a-ba98-4e65-b9b0-384b339dd22e"
ANG=8.28; EAVE=4.0; TOTAL=5.4; W=32.47; D=50.56
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.75, 0.72, 0.65, 1]; TEXTURE="wood"
ANCHOR=(-98.57943296785713, 34.78259404285714)
FOOTPRINTS=[{'gersId': 'f6fdbd2a-ba98-4e65-b9b0-384b339dd22e', 'version': 2, 'outline': [[-98.5794324, 34.7828597], [-98.5795317, 34.7828407], [-98.5795197, 34.7827983], [-98.5795514, 34.7827924], [-98.5795447, 34.7827679], [-98.5795545, 34.7827662], [-98.5795376, 34.7826978], [-98.5795293, 34.782652], [-98.5796619, 34.782636], [-98.5796434, 34.7825322], [-98.5794332, 34.7825575], [-98.5794218, 34.7824933], [-98.5794419, 34.7824812], [-98.579468, 34.7824797], [-98.5794622, 34.7824129], [-98.5793839, 34.7824175], [-98.5793829, 34.7824051], [-98.5793577, 34.7824065], [-98.5793588, 34.7824195], [-98.5793226, 34.7824614], [-98.5793293, 34.7824834], [-98.5792958, 34.7825142], [-98.579281, 34.7825109], [-98.5792917, 34.7825594], [-98.5793038, 34.782555], [-98.5793199, 34.7826794], [-98.5793682, 34.782729], [-98.5793938, 34.7827241], [-98.5794324, 34.7828597]]}]
PRISM=[(8.09, 25.28), (-1.2, 24.51), (-0.79, 19.71), (-3.75, 19.48), (-3.53, 16.72), (-4.45, 16.66), (-4.01, 8.95), (-3.98, 3.83), (-16.24, 3.83), (-16.21, -7.77), (3.21, -7.77), (3.22, -14.94), (1.21, -16.0), (-1.18, -15.82), (-1.72, -23.2), (5.44, -23.73), (5.33, -25.1), (7.63, -25.28), (7.74, -23.84), (11.68, -19.74), (11.43, -17.24), (14.95, -14.31), (16.24, -14.87), (16.04, -9.42), (14.87, -9.74), (15.4, 4.08), (11.82, 10.14), (9.42, 9.94)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d0000008a0fa26b15a558c09e6d24bf34644140b39f200c17a558c0273dc21f34644140d1b8cbd916a558c0a5ee14bc326441407756c15e17a558c057c7968a326441407d44a74217a558c0e76d11bd31644140faefc16b17a558c004b5ceae3164414059b3df2417a558c059d306712f644140b9a40f0217a558c01213d4f02d6441402fcf392e19a558c00c569c6a2d644140e795a1e018a558c09188df032a644140dd0dfd6e15a558c0a9de1ad82a644140ba652c3f15a558c0686b8ebd28644140a89b7a9315a558c00fde0d58286441400745f30016a558c057a4784b286441402a919fe815a558c0f8bb1c1b266441400d9535a014a558c0b728b3412664414025d7039c14a558c09f5caed925644140e48b513214a558c0c3d66ce52564414096a9ee3614a558c058207a52266441405b35199f13a558c0f2b0f5b127644140554733bb13a558c0d954826a2864414073edb02e13a558c0ebd3e06c296441406d8c9df012a558c0bb2132512964414008967e1d13a558c0b4160be82a644140b5dc3e5013a558c0202922c32a644140021bc69313a558c05f20add62e644140ead55b5e14a558c0be50c0763064414055a0bbc914a558c041a5a54d306441408a0fa26b15a558c09e6d24bf34644140",-98.57943296785713,34.78259404285714)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-3.810,3.773
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(5): s.win(F,(i+1)/(5+1),1.4,1.0,3.0,'rect')
    for i in range(4):
        s.win(Lf,(i+1)/(4+1),1.4,1.0,3.0,'rect'); s.win(Rt,(i+1)/(4+1),1.4,1.0,3.0,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W2,W2,D2-0.25,D2+0.25,3.6,5.6,mat='wall')
    for t,w_ in ((0.22,4.5),(0.52,4.0),(0.80,3.5)): s.box((t-0.5)*W-w_/2,(t-0.5)*W+w_/2,D2+0.28,D2+0.42,4.35,5.25,mat='accent')
    s.win(F,0.42,1.3,0.35,3.1,'door'); s.steps(F,0.42,w=3.2,top=0.55,n=3)
    s.box(-W*0.3,W*0.3,D2,D2+1.8,3.25,3.45,mat='roof')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 5.4m from nomination form, story count and photo proportion; Overture height 3.218644380569458 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
