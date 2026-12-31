#!/usr/bin/env python3
"""Estey Organ Company Factory (80000344), Brattleboro, Windham County, VT.
Evidence: Estey Organ Factory complex: 11 principal buildings; Birge St front row 3.5-story wood-frame slate-shingle walls/roofs, c.30x100ft 4x10 bays gable roofs perpendicular to street, tin corner boards/cornices, canopied entrances.
Match: Chosen be7bf0d7 score 35.3, dist 4.7m, area 546m2; evidence ['dist 4.7m']. Rejected neighbours: a92b29b9 (31, 9m), cf9d8102 (27, 13m).
Footprint problem: complex footprint: modelled front-row factory block mass only; other 14 contributing buildings separate footprints, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 130 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="80000344"; NAME='Estey Organ Company Factory'; GERS="be7bf0d7-ef80-477b-9867-74a7f03e40d8"
ANG=130; EAVE=10.8; TOTAL=14.6; FRONT="E"
WALL=[0.32, 0.34, 0.38, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.82, 0.82, 0.8, 1]; TEXTURE="shingle"
ANCHOR=(-72.5671305, 42.8472723)
FOOTPRINTS=[{'gersId': 'be7bf0d7-ef80-477b-9867-74a7f03e40d8', 'version': 1, 'outline': [[-72.5670257, 42.8470883], [-72.5669045, 42.8471621], [-72.5672353, 42.8474563], [-72.5673565, 42.8473825], [-72.5670257, 42.8470883]]}]
U0,U1,V0,V1=(-21.19, 21.19, -6.52, 6.52)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000755f29264a2452c081a9b0636d6c454023ddcf29482452c091f4c4ce6f6c4540c0a849954d2452c003a5b272796c4540132ba3914f2452c0f3599e07776c4540755f29264a2452c081a9b0636d6c4540",-72.5671305,42.8472723)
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
    def cren(a,b,c,d,h):
        s.band(a,b,c,d,h-0.28,h,mat='trim',off=0.13)
        for x in [a+0.45+i*0.95 for i in range(max(1,int((b-a-0.4)//0.95)))]:
            s.box(x-0.24,x+0.24,c-0.14,c+0.14,h,h+0.55,mat='trim')
            s.box(x-0.24,x+0.24,d-0.14,d+0.14,h,h+0.55,mat='trim')
        for y in [c+0.45+i*0.95 for i in range(max(1,int((d-c-0.4)//0.95)))]:
            s.box(a-0.14,a+0.14,y-0.24,y+0.24,h,h+0.55,mat='trim')
            s.box(b-0.14,b+0.14,y-0.24,y+0.24,h,h+0.55,mat='trim')
    def pinn(a,b,c,d,h0,h1):
        for u,v in ((a,c),(a,d),(b,c),(b,d)):
            s.cyl(u,v,0.23,h0,h1-0.75,mat='trim',seg=8)
            s.cone(u,v,0.36,h1-0.75,h1,seg=8)
    def shut(seg,n,h0,h1,w=0.95):
        (a1,b1),(a2,b2) = seg; L = math.hypot(a2-a1,b2-b1)
        du,dv = (a2-a1)/L,(b2-b1)/L
        for i in range(n):
            t = (i+0.5)/n; cu,cv = a1+(a2-a1)*t,b1+(b2-b1)*t
            for sg in (-1,1):
                x,y = cu+du*sg*(w/2+0.26),cv+dv*sg*(w/2+0.26)
                s.box(x-0.17,x+0.17,y-0.17,y+0.17,h0,h1,mat='roof')

    blk(-21.0,-10.5,-5.2,5.2,7.2,9.6)               # interior-yard block, lower
    blk(-9.3,21.0,-6.4,6.4,10.8,14.6)               # front-row unit 30.3x12.8m
    for h0,h1 in ((1.2,3.8),(5.0,7.6),(8.8,10.4)):
        W(fN(-9.3,21.0,6.4),10,h0,h1,1.05,'arch',mat='roof')
        W(fS(-9.3,21.0,-6.4),10,h0,h1,1.05,'arch',mat='roof')
        W(fE(21.0,-6.4,6.4),4,h0,h1,1.05,'arch',mat='roof',skip=(2,) if h0<2 else ())
        W(fW(-9.3,-6.4,6.4),4,h0,h1,1.05,'arch',mat='roof')
    s.win(fE(21.0,-6.4,6.4),0.625,1.5,0.15,3.2,'door')   # center-right entrance
    s.box(21.0,22.35,0.1,3.1,3.35,3.55,mat='accent')     # entrance canopy (tin)
    for v in (0.35,2.85): s.column(22.15,v,0,3.35,r=0.09,mat='accent')
    s.steps(fE(21.0,-6.4,6.4),0.625,w=2.6,top=0.6,n=3)
    for u,v in ((-9.3,-6.4),(-9.3,6.4),(21.0,-6.4),(21.0,6.4)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,10.8,mat='accent')   # tin corner boards
    s.band(-9.3,21.0,-6.4,6.4,10.35,10.8,mat='accent',off=0.13)  # tin cornice
    for h0,h1 in ((1.2,3.4),(4.6,6.8)):
        W(fN(-21.0,-10.5,5.2),4,h0,h1,1.0,'arch',mat='roof')
        W(fS(-21.0,-10.5,-5.2),4,h0,h1,1.0,'arch',mat='roof')
        W(fW(-21.0,-5.2,5.2),3,h0,h1,1.0,'arch',mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m/total 14.6m from documented stories/roof form in Section 7; Overture height 14.1 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
