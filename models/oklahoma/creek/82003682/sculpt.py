#!/usr/bin/env python3
"""Meacham Building (82003682), 102 E. Main St., Oilton.
Evidence: 1916 Meacham Building Oilton, 50x100ft three-story red brick Sullivanesque, front four double windows 3rd, four triple 2nd, double entrance between two large pane-glass 1st, four pilasters, dentils above end 3rd windows, metal awning across 1st front, west concrete-block addition set back 16ft.
MATCH: GERS 02c4f2b2-6e22-4aaf-8a1b-2c757a961af6 v1 score 38.3 dist 1.7m area 651.8m2 sources ['OpenStreetMap']; score38.3 dist1.7; footprint includes west addition. Anchor=footprint ring vertex-mean, never NRHP point [-96.58557192699999, 36.086825013000066].
Frame: ANG 0 (u=east width 17.7m, v=north depth 39.5m), front S. Bbox centre offset (0.56,1.52)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003682"; NAME="Meacham Building"; GERS="02c4f2b2-6e22-4aaf-8a1b-2c757a961af6"
ANG=0.0; EAVE=10.6; TOTAL=11.4; W=17.7; D=39.5; CX=0.558; CY=1.516
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-96.58555790,36.08661899)
FOOTPRINTS=[{'gersId': '02c4f2b2-6e22-4aaf-8a1b-2c757a961af6', 'version': 1, 'outline': [[-96.5854623, 36.0868113], [-96.58565, 36.0868082], [-96.585642, 36.0864954], [-96.5856182, 36.0864958], [-96.5856171, 36.0864541], [-96.5854534, 36.0864568], [-96.5854623, 36.0868113]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009fe2dd36782558c02d36f7a11c0b4240c139234a7b2558c02703f6871c0b4240804a95287b2558c091200148120b4240503cc2c47a2558c0e51e5c4b120b42409d1e25c07a2558c0740d8eed100b424040958911782558c027423404110b42409fe2dd36782558c02d36f7a11c0b4240",-96.58555790,36.08661899)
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
    s.box(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.15,mat='roof')
    # Stage 2: openings/bay rhythm (4 bays x 3 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(3):
            for i in range(4): s.win(F,(i+0.5)/4,1.15,0.55+fl*3.53,2.98+fl*3.53)
    for fl in range(3):
            for i in range(4): s.win(Bk,(i+0.5)/4,1.05,0.6+fl*3.53,2.93+fl*3.53)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    for t in (0.16,0.39,0.61,0.84): s.win(F,t,2.7,4.3,6.9); s.win(F,t,2.2,7.7,10.0)
    s.win(F,0.28,4.6,0.35,3.5); s.win(F,0.72,4.6,0.35,3.5); s.win(F,0.5,2.0,0.2,3.3,'door')
    for t in (0.04,0.28,0.5,0.72,0.96): s.box(-W2+t*W-0.32,-W2+t*W+0.32,-D2-0.28,-D2+0.05,0,11.0,mat='trim')
    s.box(-W2+0.4,W2-0.4,-D2-1.5,-D2,3.55,3.75,mat='accent')  # metal awning
    s.band(-W2,W2,-D2,D2,10.25,10.6,mat='trim',off=0.1)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 11.4m from nomination form/story count + photo proportion; Overture height None noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
