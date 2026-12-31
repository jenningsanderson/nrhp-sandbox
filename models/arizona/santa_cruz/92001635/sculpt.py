#!/usr/bin/env python3
"""Cady Hall (92001635), 346 Duquesne St., Patagonia.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. Cady Hall 1-story L-shaped plastered adobe, main hall truncated pyramidal roof, hotel wing gabled, connecting shed, sheet/tin + wood shingle, stone foundation, deep-set doors/windows, front porch restored simple unadorned; historic photo pyramidal hall + full porch + chimney. Footprint 856m2 L/extents 31x41; modelled hall + gabled wing, openings on modelled walls.
MATCH: GERS 15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5 v1 score 54.7 dist 10.3m area 855.6m2 margin 19.6; ['dist 10.3m', "name-sim 1.00 'Cady Hall'"]. Anchor=footprint ring vertex-mean, never NRHP point [-110.75413647299996, 31.53873645300007].
Frame: u front width 22m at 32.6deg, v depth 15m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="92001635"; NAME='Cady Hall'; GERS="15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5"
ANG=32.6; EAVE=4.2; TOTAL=7.6; W=22; D=15; CU=0; CV=0
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE="adobe"
ANCHOR=(-110.75397269,31.53893259)
FOOTPRINTS=[{'gersId': '15aeec1b-6275-4abd-9fe0-8d0df3fbd4c5', 'version': 1, 'outline': [[-110.7540499, 31.5391221], [-110.7541616, 31.5390608], [-110.7540179, 31.5388705], [-110.7540819, 31.5388354], [-110.753992, 31.5387163], [-110.7537152, 31.5388681], [-110.753831, 31.5390215], [-110.753932, 31.538966], [-110.7540499, 31.5391221]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005503835a42b05bc0040dece7038a3f408af9032f44b05bc03c8e7ae3ff893f404f464bd441b05bc07847c66af3893f405bc0bae042b05bc055ede41df1893f40855ca96741b05bc07752ba4fe9893f40e19fadde3cb05bc08f5b8242f3893f4081ed60c43eb05bc043572250fd893f401bda006c40b05bc0eba7ffacf9893f405503835a42b05bc0040dece7038a3f40",-110.75397269,31.53893259)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # stage-5: truncated pyramidal roof - four trapezoid slopes to a flat rectangular cap
    _o=0.45; _tu,_tv=4.6,3.1
    _c=[(U0-_o,V0-_o),(U1+_o,V0-_o),(U1+_o,V1+_o),(U0-_o,V1+_o)]
    _t=[(-_tu,-_tv),(_tu,-_tv),(_tu,_tv),(-_tu,_tv)]
    for i in range(4):
        a,b=_c[i],_c[(i+1)%4]; c2,d2=_t[(i+1)%4],_t[i]
        s.B.roof_quad('roof',(s.T(*a),EAVE),(s.T(*b),EAVE),(s.T(*c2),TOTAL),(s.T(*d2),TOTAL))
    s.box(-_tu,_tu,-_tv,_tv,TOTAL-0.12,TOTAL+0.06,mat='roof')
    s.rail(((-_tu,_tv),(_tu,_tv)),TOTAL+0.06,TOTAL+0.5,n=9)
    s.band(U0,U1,V0,V1,0,0.45,mat='accent',off=0.12)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.5,1.2,0.2,2.8,'door')
    for t in (.2,.35,.65,.8): s.win(F,t,1.1,1.0,2.9)
    for t in (.3,.65): s.win(Lf,t,1.0,1.0,2.8); s.win(Bk,t,1.0,1.0,2.8)
    # features/materials refinement
    # porch roof held well below hall eave with its own fascia, not merging into eave line
    s.box(U0+1,U1-1,V1,V1+2.0,2.78,2.95,mat='roof')
    s.box(U0+0.9,U1-0.9,V1+1.92,V1+2.08,2.62,2.95,mat='trim')
    for u in (U0+1.4,-4,0,4,U1-1.4): s.column(u,V1+1.8,0,2.78,0.11)
    s.walls(U1-9,U1,V0-16,V0,0,3.9); s.roof_gable(U1-9,U1,V0-16,V0,3.9,6.2,axis='v',over=0.4)
    for t in (.2,.45,.7,.9): s.win(((U1,V0-16),(U1,V0)),t,1.0,1.0,2.8)
    s.win(((U1-9,V0-16),(U1,V0-16)),.5,1.1,0.2,2.7,'door')
    s.chimney(U1-3,V0-4,5.2,7.0,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.6m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
