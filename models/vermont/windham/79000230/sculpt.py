#!/usr/bin/env python3
"""Grafton Congregational Church and Chapel (79000230), Grafton, Windham County, VT.
Evidence: Grafton Congregational Brick Church: 2-story brick common-bond 42x61.5ft, 5-bay long sides, slate gable roof, 24ft 2-story portico with colossal columns/pediment, white clapboard bell tower/spire with pinnacles, twin entrances, 12/12 sash; chapel downhill separate.
Match: Chosen 55a5b0b5 score 27.2, dist 12.8m, area 245m2; evidence ['dist 12.8m']. Rejected neighbours: ab7fe9ca (32, 8m), 45a5fde1 (4, 36m).
Footprint problem: reassigned by exact dimensions: 245m2/18.5x13.2m footprint = 42x61.5ft church; larger neighbour is chapel/other mass, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 146 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="79000230"; NAME='Grafton Congregational Church and Chapel'; GERS="55a5b0b5-a90f-44f3-bda7-a4295473a15f"
ANG=146; EAVE=7.2; TOTAL=18.5; FRONT="E"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.93, 0.92, 0.88, 1]; TEXTURE="brick"
ANCHOR=(-72.61101199999999, 43.17326545)
FOOTPRINTS=[{'gersId': '55a5b0b5-a90f-44f3-bda7-a4295473a15f', 'version': 3, 'outline': [[-72.6109628, 43.1731694], [-72.6108714, 43.1732667], [-72.6110612, 43.1733615], [-72.6111526, 43.1732642], [-72.6109628, 43.1731694]]}]
U0,U1,V0,V1=(-9.39, 9.39, -6.57, 6.57)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000a544b7031a2752c07fd5366a2a964540f3435b84182752c030fe6c9a2d964540b0766fa01b2752c05871aab5309645406277cb1f1d2752c0a74874852d964540a544b7031a2752c07fd5366a2a964540",-72.61101199999999,43.17326545)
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

    blk(-9.3,5.5,-6.5,6.5,7.2,11.0)                  # brick nave, front recessed
    for h0,h1 in ((1.2,3.8),(4.8,6.8)):
        W(fN(-9.3,5.5,6.5),5,h0,h1,1.1); W(fS(-9.3,5.5,-6.5),5,h0,h1,1.1)
    for t in (0.3,0.7): s.win(fE(5.5,-6.5,6.5),t,1.35,0.15,3.2,'door')   # twin entrances
    W(fE(5.5,-6.5,6.5),3,4.8,6.8,1.1)
    s.box(5.5,9.3,-6.5,6.5,0,0.4,mat='trim')         # portico deck
    for v in (-5.5,-3.3,-1.1,1.1,3.3,5.5):
        s.column(8.95,v,0.4,7.2,r=0.33)              # colossal columns
    s.band(5.5,9.3,-6.5,6.5,6.75,7.2,mat='trim',off=0.1)   # entablature
    s.roof_gable(5.5,9.35,-6.6,6.6,7.2,10.6,axis='u',gable='trim')  # pediment
    tu,tv = 4.3,0.0
    s.walls(tu-1.7,tu+1.7,tv-1.7,tv+1.7,0,12.6,mat='trim')  # white bell tower
    s.band(tu-1.7,tu+1.7,tv-1.7,tv+1.7,12.1,12.6,mat='trim',off=0.14)
    for seg in (fE(tu+1.7,tv-1.7,tv+1.7),fN(tu-1.7,tu+1.7,tv+1.7),fS(tu-1.7,tu+1.7,tv-1.7)):
        s.win(seg,0.5,0.95,10.0,12.0,'arch')
    s.cone(tu,tv,2.15,12.6,18.5,seg=8)               # tall spire
    for du in (-1.6,1.6):
        for dv in (-1.6,1.6): s.cone(tu+du,tv+dv,0.34,12.6,14.2,seg=8)  # pinnacles
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 11.0m from documented stories/roof form in Section 7; Overture height 11.2 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
