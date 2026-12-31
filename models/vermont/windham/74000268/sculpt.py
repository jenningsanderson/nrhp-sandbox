#!/usr/bin/env python3
"""Union Station (74000268), Brattleboro, Windham County, VT.
Evidence: 1915-16 Union Station: rough-cut random stone, slate hip roof, rectangular main block + south baggage room, terraced (1 story west, basement+2 east), gable entrance pavilion with canopy/arch transom/date stone, large double windows, trackside oriel.
Match: Chosen a7033e36 score 27.3, dist 12.7m, area 309m2; evidence ['dist 12.7m']. Rejected neighbours: 0cbc14af (15, 25m), dd380445 (14, 71m).
Footprint problem: assumptive nearest 13m; named modern station footprint rejected as later building
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 27 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="74000268"; NAME='Union Station'; GERS="a7033e36-79e6-4ace-bcf9-7045249c5604"
ANG=27; EAVE=6.4; TOTAL=9.8; FRONT="N"
WALL=[0.66, 0.62, 0.56, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.82, 0.82, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-72.55627784285714, 42.85163850714286)
FOOTPRINTS=[{'gersId': 'a7033e36-79e6-4ace-bcf9-7045249c5604', 'version': 2, 'outline': [[-72.5563778, 42.851714], [-72.5565019, 42.8516672], [-72.55646, 42.8516076], [-72.5563622, 42.8516445], [-72.5563278, 42.8515955], [-72.5562723, 42.8516164], [-72.5562449, 42.851595], [-72.5562015, 42.8516114], [-72.5561683, 42.851564], [-72.5560845, 42.8515956], [-72.5561231, 42.8516506], [-72.5561618, 42.851636], [-72.5562381, 42.8517447], [-72.5563656, 42.8516966], [-72.5563778, 42.851714]]}]
U0,U1,V0,V1=(-14.85, 11.91, -11.4, 11.14)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000001ccea1b19b2352c0cec5dff6046d45405c2a25ba9d2352c0b789496e036d45400f62670a9d2352c03583537a016d4540c26e33709b2352c0bda8ddaf026d4540c3b6eadf9a2352c0dcf5d214016d4540ed0a22f7992352c05e5e25c4016d454046843584992352c0f437a110016d45401d1f2dce982352c04df3339a016d45409ae4ec42982352c0b939950c006d4540005471e3962352c071b5a915016d454035c35785972352c0344f09e3026d45403592a927982352c0520c9068026d45408212b067992352c04a8567f8056d4540a527767e9b2352c0a48ee964046d45401ccea1b19b2352c0cec5dff6046d4540",-72.55627784285714,42.85163850714286)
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

    blk(-14.8,-4.0,3.8,11.0,4.2,6.4,roof='hip')      # 1-story west (terraced)
    blk(-4.0,8.2,-4.5,9.0,6.4,9.8,roof='hip')        # 2-story east main
    blk(4.2,11.8,-11.3,-4.5,4.6,6.8,roof='hip')      # south baggage room
    for seg,n in ((fN(-4.0,8.2,9.0),5),(fE(8.2,-4.5,9.0),5),(fS(-4.0,4.2,-4.5),4)):
        for i in range(n):                            # large double windows
            t=(i+0.5)/n
            for dt in (-0.028,0.028): s.win(seg,t+dt,0.72,1.2,3.8,'arch')
            s.win(seg,t,0.95,4.7,6.0,'rect')
    W(fN(-14.8,-4.0,11.0),4,1.2,3.5,1.15,'arch'); W(fW(-14.8,3.8,11.0),3,1.2,3.5,1.15,'arch')
    W(fS(4.2,11.8,-11.3),4,1.2,3.6,1.15,'arch'); W(fE(11.8,-11.3,-4.5),3,1.2,3.6,1.15,'arch')
    blk(0.5,4.5,9.0,11.2,5.0,7.5,roof='gv')          # gable entrance pavilion
    s.win(fN(0.5,4.5,11.2),0.5,1.7,0.15,3.4,'door')
    s.win(fN(0.5,4.5,11.2),0.5,1.7,3.55,4.7,'arch')  # arch transom
    s.box(1.7,3.3,11.2,11.34,4.85,5.35,mat='trim')   # date stone
    s.box(-0.2,5.2,11.2,12.7,3.55,3.8,mat='roof')    # canopy
    for u in (0.1,4.9): s.column(u,12.45,0,3.55,r=0.1)
    s.prism([(6.4,-11.3),(9.6,-11.3),(9.2,-12.5),(6.8,-12.5)],1.0,4.1,mat='wall',cap='roof')  # oriel
    s.win(fS(6.8,9.2,-12.5),0.5,1.5,1.7,3.7,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.8m from documented stories/roof form in Section 7; Overture height None corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
