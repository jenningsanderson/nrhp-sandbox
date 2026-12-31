#!/usr/bin/env python3
"""Rockingham Meetinghouse (79000232), Rockingham, Windham County, VT.
Evidence: Rockingham Meetinghouse: 2.5-story wood frame clapboard, slate gable roof, 7-bay south/north facades, central pedimented Doric doorway, 20/20 sash 6x3ft, modillion cornice, 5-bay gable ends with 2-story enclosed stair porches.
Match: Chosen 32897b51 score 78.1, dist 16.4m, area 286m2, named 'Rockingham Meeting-House'; evidence ['dist 16.4m', 'polygon-overlap 1.00', "name-sim 0.98 'Rockingham Meeting-House'"]. Rejected neighbours: 45d59ba2 (30, 64m), 41b3e6da (0, 281m).
Footprint problem: named footprint; stair porches inside outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="79000232"; NAME='Rockingham Meetinghouse'; GERS="32897b51-4a3d-4cf4-a6a2-1f209763169d"
ANG=5; EAVE=6.8; TOTAL=10.6; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.48619413333334, 43.1877331)
FOOTPRINTS=[{'gersId': '32897b51-4a3d-4cf4-a6a2-1f209763169d', 'version': 2, 'outline': [[-72.486094, 43.1878063], [-72.4863123, 43.1877915], [-72.4863061, 43.1877422], [-72.4863406, 43.1877399], [-72.486336, 43.1877038], [-72.4863015, 43.1877062], [-72.4862956, 43.1876599], [-72.4860773, 43.1876746], [-72.4860836, 43.187724], [-72.486045, 43.1877266], [-72.4860495, 43.1877624], [-72.4860881, 43.1877598], [-72.486094, 43.1878063]]}]
U0,U1,V0,V1=(-11.78, 12.0, -7.34, 7.35)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000000932022a1c1f52c0cb3d6e090a9845401f09a0bd1f1f52c0c07b478d0998454019d69ea31f1f52c0208ab8ef07984540e4ed5234201f52c0c0536ddc0798454084b70721201f52c0df2a99ad06984540ba9f53901f1f52c0d320bbc106984540148c94771f1f52c0a4a2563d05984540feb4f6e31b1f52c01ba5a6b805984540ce4763fe1b1f52c050560c570798454099d87c5c1b1f52c06dcbdb6c079845402daf5c6f1b1f52c090b52b9908984540631e43111c1f52c073405c83089845400932022a1c1f52c0cb3d6e090a984540",-72.48619413333334,43.1877331)
T,_th=uv_transform(ANG)
def build():
    s = UVSculptor(PTS, T, _th)
    def blk(a,b,c,d,e,r,roof='gu',mat='wall'):
        s.walls(a,b,c,d,0,e,mat=mat)
        if roof=='gu': s.roof_gable(a,b,c,d,e,r,axis='u',gable=mat)
        elif roof=='gv': s.roof_gable(a,b,c,d,e,r,axis='v',gable=mat)
        elif roof=='hip': s.roof_hip(a,b,c,d,e,r,inset=min(b-a,d-c)*0.32)
        elif roof=='flat': s.box(a,b,c,d,e-0.18,e,mat='roof')
        elif roof=='shedv': s.roof_shed_v(a,b,c,d,e,r)
        s.band(a,b,c,d,0,0.55,mat='accent',off=0.06)
        s.band(a,b,c,d,e-0.32,e,mat='trim',off=0.09)
    def W(seg,n,h0,h1,w=0.95,kind='rect',mat='accent',skip=()):
        for i in range(n):
            if i not in skip: s.win(seg,(i+0.5)/n,w,h0,h1,kind,mat=mat)
    def fN(a,b,v): return ((a,v),(b,v))
    def fS(a,b,v): return ((b,v),(a,v))
    def fE(u,c,d): return ((u,c),(u,d))
    def fW(u,c,d): return ((u,d),(u,c))

    blk(-11.7,-8.9,-2.1,1.7,5.6,7.4)                 # west stair porch, 2-story enclosed
    blk(8.8,12.0,-1.7,2.1,5.6,7.4)                   # east stair porch
    blk(-8.9,8.8,-7.3,7.3,6.8,10.6)                  # meetinghouse
    for h0,h1 in ((1.0,3.4),(4.4,6.4)):
        W(fN(-8.9,8.8,7.3),7,h0,h1,0.95,skip=(3,) if h0<2 else ())
        W(fS(-8.9,8.8,-7.3),7,h0,h1,0.95)
    s.win(fN(-8.9,8.8,7.3),0.5,1.5,0.15,3.2,'door')  # central Doric doorway
    for u in (-1.25,1.15): s.column(u,7.95,0,3.45,r=0.15)
    s.roof_gable(-1.6,1.5,7.25,8.35,3.45,4.5,axis='v',gable='trim')  # pediment
    s.brackets(fN(-8.9,8.8,7.3),6.7,20); s.brackets(fS(-8.9,8.8,-7.3),6.7,20)
    for u,v in ((-8.9,-7.3),(8.8,-7.3),(-8.9,7.3),(8.8,7.3)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.8,mat='trim')
    for seg in (fW(-11.7,-2.1,1.7),fE(12.0,-1.7,2.1)):
        W(seg,2,1.0,3.0,0.9); W(seg,2,3.9,5.3,0.9)
    W(fN(-11.7,-8.9,1.7),1,1.0,3.0,0.9); W(fS(8.8,12.0,-1.7),1,1.0,3.0,0.9)
    for v in (-5.6,-3.6,3.6,5.6):
        s.win(fE(8.8,-7.3,7.3),(v+7.3)/14.6,0.95,1.0,3.4,'rect')
        s.win(fW(-8.9,-7.3,7.3),(v+7.3)/14.6,0.95,1.0,3.4,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.6m from documented stories/roof form in Section 7; Overture height 6.471822738647461 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
