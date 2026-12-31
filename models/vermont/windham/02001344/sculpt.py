#!/usr/bin/env python3
"""First Congregational Church and Meetinghouse (02001344), Townshend, Windham County, VT.
Evidence: 1790/c.1840 Federal-Gothic/Greek Revival church-meetinghouse, 60x40ft 2.5-story wood frame clapboard, slate front-gable roof, 3x6 bays, pedimented east front with 4 pilasters, interior front tower, modillion cornices, twin front doors.
Match: Chosen c48b3425 score 58.0, dist 1.0m, area 406m2, named 'First Congregational Church'; evidence ['dist 1.0m', "name-sim 0.76 'First Congregational Church'"]. Rejected neighbours: 91cd4269 (16, 24m), ad299fc9 (15, 25m).
Footprint problem: none; named footprint
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg
(long axis of footprint), front facade on E side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="02001344"; NAME='First Congregational Church and Meetinghouse'; GERS="c48b3425-a728-4896-871c-391a8e53d057"
ANG=2; EAVE=7.0; TOTAL=20.4; FRONT="E"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.66894846666666, 43.047033150000004)
FOOTPRINTS=[{'gersId': 'c48b3425-a728-4896-871c-391a8e53d057', 'version': 1, 'outline': [[-72.6687307, 43.0471094], [-72.6691411, 43.0471001], [-72.669137, 43.0470039], [-72.6689786, 43.0470075], [-72.6689777, 43.0469862], [-72.6687257, 43.0469918], [-72.6687307, 43.0471094]]}]
U0,U1,V0,V1=(-15.44, 18.0, -5.2, 7.94)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000003295d97bcc2a52c0c62a4aae07864540353a3135d32a52c0b591466007864540cae2fe23d32a52c069a44a3904864540542e9e8bd02a52c057957d570486454036d0d787d02a52c0812ed0a403864540a9dfe066cc2a52c01017cad3038645403295d97bcc2a52c0c62a4aae07864540",-72.66894846666666,43.047033150000004)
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

    blk(-15.3,-0.2,-2.6,7.8,4.2,6.2)                 # 1971 rear wing, lower
    blk(-0.2,17.9,-4.7,7.4,7.0,10.8)                 # nave 18.1x12.1m = 60x40ft
    W(fN(-0.2,17.9,7.4),6,1.2,3.4,1.0,'arch'); W(fN(-0.2,17.9,7.4),6,4.4,6.4,1.0,'arch')
    W(fS(-0.2,17.9,-4.7),6,1.2,3.4,1.0,'arch'); W(fS(-0.2,17.9,-4.7),6,4.4,6.4,1.0,'arch')
    W(fN(-15.3,-0.2,7.8),5,1.0,3.0,0.95); W(fS(-15.3,-0.2,-2.6),5,1.0,3.0,0.95)
    for t in (1/6,5/6): s.win(fE(17.9,-4.7,7.4),t,1.35,0.15,3.1,'door')   # twin doors
    W(fE(17.9,-4.7,7.4),3,4.4,6.4,1.0,'arch')
    s.win(fE(17.9,-4.7,7.4),0.5,0.95,7.7,9.3,'arch')                     # gable window
    for v in (-4.7,-0.67,3.37,7.4): s.box(17.9,18.12,v-0.24,v+0.24,0,7.0,mat='trim')  # 4 pilasters
    s.brackets(fE(17.9,-4.7,7.4),6.85,12); s.brackets(fN(-0.2,17.9,7.4),6.85,16); s.brackets(fS(-0.2,17.9,-4.7),6.85,16)
    s.steps(fE(17.9,-4.7,7.4),0.5,w=5.0,top=0.6,n=3)
    tu,tv = 15.9,1.35
    s.walls(tu-1.7,tu+1.7,tv-1.7,tv+1.7,0,11.0,mat='trim')               # steeple base
    s.band(tu-1.7,tu+1.7,tv-1.7,tv+1.7,10.5,11.0,mat='trim',off=0.14)
    s.cyl(tu,tv,1.55,11.0,14.2,mat='trim',seg=8)                         # octagonal belfry
    for seg in (fE(tu+1.55,tv-1.2,tv+1.2),fN(tu-1.2,tu+1.2,tv+1.55),fS(tu-1.2,tu+1.2,tv-1.55)):
        s.win(seg,0.5,0.85,11.5,13.8,'arch')
    s.cone(tu,tv,1.95,14.2,19.6,seg=8)                                   # needle spire
    s.cyl(tu,tv,0.09,19.6,20.4,mat='accent',seg=8)
    s.chimney(11.5,5.6,8.0,11.3,w=0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 10.8m from documented stories/roof form in Section 7; Overture height 12.6 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
