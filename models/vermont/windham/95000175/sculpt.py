#!/usr/bin/env python3
"""Crawford, Theophilus, House (95000175), Putney, Windham County, VT.
Evidence: Theophilus Crawford House: 2-story Federal brick main block 45x35ft 5x4 bays Flemish/American bond, asphalt hip roof five brick chimneys, central entrance pilasters/sidelights/fanlight Palladian window, blind arches, wood rear ell gable roof, related cottage separate.
Match: Chosen 389b5551 score 30.0, dist 101.6m, area 192m2; evidence ['polygon-overlap 1.00']. Rejected neighbours: bed1d1eb (30, 175m), 19b9c6f8 (30, 122m).
Footprint problem: polygon candidate chosen by main+ell size; cottage/barn candidates rejected, NRHP point offset in polygon
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 158 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="95000175"; NAME='Crawford, Theophilus, House'; GERS="389b5551-9057-4040-82f7-72bcd6705978"
ANG=158; EAVE=6.8; TOTAL=10.6; FRONT="N"
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.27, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-72.53599630000001, 42.99943674166667)
FOOTPRINTS=[{'gersId': '389b5551-9057-4040-82f7-72bcd6705978', 'version': 1, 'outline': [[-72.5358541, 42.9993737], [-72.5358201, 42.9994347], [-72.5360067, 42.9994897], [-72.5360147, 42.9994921], [-72.536025, 42.9994951], [-72.5360294, 42.9994964], [-72.5360441, 42.9995007], [-72.5360801, 42.9994357], [-72.5360341, 42.9994217], [-72.5360701, 42.9993557], [-72.5360081, 42.9993377], [-72.5359691, 42.9994077], [-72.5358541, 42.9993737]]}]
U0,U1,V0,V1=(-13.39, 6.28, -5.16, 10.56)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000005cbbfe6e4b2252c0c3fd367aeb7f4540868263e04a2252c0697eeb79ed7f4540f6bb0bef4d2252c02c184b47ef7f454037ab99104e2252c0200e6d5bef7f4540a835cd3b4e2252c091819774ef7f454073ac414e4e2252c0203c7f7fef7f4540aeade98b4e2252c0206a91a3ef7f45405562e8224f2252c039fa4e82ed7f45409c42f8614e2252c0d434de0ced7f454043f7f6f84e2252c01d4938e3ea7f454008f9eaf44d2252c07694394cea7f4540a90a57514d2252c06f6f6d97ec7f45405cbbfe6e4b2252c0c3fd367aeb7f4540",-72.53599630000001,42.99943674166667)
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

    blk(-13.2,0.5,-5.1,2.6,6.8,10.0,roof='hip')     # brick main block 13.7m
    blk(-3.2,2.1,2.6,10.5,6.0,8.8,roof='gv',mat='trim')    # wood rear ell
    for h0,h1 in ((1.0,2.9),(4.1,6.0)):
        W(fS(-13.2,0.5,-5.1),5,h0,h1,1.0,skip=(2,))
        W(fN(-13.2,0.5,2.6),5,h0,h1,1.0,skip=(3,4) if h0<2 else ())
        W(fW(-13.2,-5.1,2.6),4,h0,h1,0.95); W(fE(0.5,-5.1,2.6),4,h0,h1,0.95)
    for u in (-11.83,-9.09,-3.61,-0.87):            # blind semielliptical arches
        s.win(fS(-13.2,0.5,-5.1),(u+13.2)/13.7,1.25,3.02,3.6,'arch',mat='trim')
    s.win(fS(-13.2,0.5,-5.1),0.5,1.35,0.15,2.9,'door')    # central entrance
    for t in (0.5-0.075,0.5+0.075):                 # sidelights
        s.win(fS(-13.2,0.5,-5.1),t,0.42,0.5,2.75,'rect')
    s.win(fS(-13.2,0.5,-5.1),0.5,1.5,2.95,3.6,'arch',mat='trim')  # fanlight
    for u in (-7.55,-5.15):                         # entrance pilasters
        s.box(u-0.17,u+0.17,-5.34,-5.08,0,3.65,mat='trim')
    s.win(fS(-13.2,0.5,-5.1),0.5,1.15,4.1,6.15,'arch')    # Palladian window
    for t in (0.5-0.082,0.5+0.082):
        s.win(fS(-13.2,0.5,-5.1),t,0.5,4.1,5.7,'rect')
    s.steps(fS(-13.2,0.5,-5.1),0.5,w=2.6,top=0.65,n=3)
    for u,v in ((-12.0,-4.0),(-12.0,1.5),(-0.7,-4.0),(-0.7,1.5),(-6.35,-1.25)):
        s.chimney(u,v,8.8,10.6,w=0.8,mat='wall')    # five brick chimneys
    for h0,h1 in ((1.0,2.8),(3.9,5.7)):
        W(fE(2.1,2.6,10.5),4,h0,h1,0.9); W(fW(-3.2,2.6,10.5),4,h0,h1,0.9)
    W(fN(-3.2,2.1,10.5),2,1.0,2.8,0.9)
    s.box(2.1,3.9,4.0,9.5,0,0.35,mat='trim')        # recessed ell porch
    s.box(2.1,4.0,3.9,9.6,3.15,3.4,mat='roof')
    for v in (4.3,6.1,7.9,9.3): s.column(3.7,v,0.35,3.15,r=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.0m from documented stories/roof form in Section 7; Overture height 5.9 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
