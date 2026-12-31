#!/usr/bin/env python3
"""Hellenic Orthodox Church of the Assumption (61 S. 2nd East, Price).
Evidence: Byzantine-plan yellow-brick church, cement foundation, central dome on square with round stained-glass windows in drum, 1940-41 entrance with two front towers and pedimented portico on columns, arched windows, cross finials. Photos pp.1-3 viewed (front portico/twin domed towers, long side elevation).
MATCH: REASSIGNED to named candidate 4b709c96 'Assumption Greek Orthodox Church' (412.5 m2, 24.4 m, score 15.6): name convergence outweighs nearer unnamed rectangles fc0628aa/f401285c (635 m2 merged). Identity held: NRHP point offset, verify trace.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73001861"; NAME='Hellenic Orthodox Church of the Assumption'; GERS="4b709c96-4eec-4871-b674-9616fa3fd99e"
ANG=0; EAVE=7.0; TOTAL=13.5
WALL=[0.85, 0.68, 0.38, 1]; ROOF=[0.4, 0.33, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.8069357, 39.5983291)
FOOTPRINTS=[
 {'gersId': '4b709c96-4eec-4871-b674-9616fa3fd99e', 'version': 2, 'outline': [[-110.8067857, 39.5982558], [-110.8067838, 39.5983999], [-110.8070857, 39.5984024], [-110.8070876, 39.5982583], [-110.8067857, 39.5982558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005a187d60a2b35bc037d263a593cc434054fc8458a2b35bc0ff36305e98cc43406fa4c74aa7b35bc088ec287398cc434075c0bf52a7b35bc0c0875cba93cc43405a187d60a2b35bc037d263a593cc4340",-110.8069357,39.5983291)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0+3,U1,V0,V1,0.6,7.0)  # nave block east of portico
    s.roof_gable(U0+3,U1,V0,V1,7.0,9.4,axis='u',over=0.4)
    s.cyl(CU+1,CV,3.4,8.2,10.6,seg=12)  # dome drum
    s.cone(CU+1,CV,3.7,10.6,13.2,seg=12)  # dome
    for v in (V0+1.8,V1-1.8):  # twin front towers
     s.box(U0,U0+3.4,v-1.7,v+1.7,0.6,9.6)
     s.cone(U0+1.7,v,2.3,9.6,12.0,seg=8)
    s.roof_gable(U0,U0+3.6,V0+1.5,V1-1.5,7.6,9.2,axis='v',over=0.35)  # pedimented portico roof
    for t in (0.2,0.45,0.7,0.92):
     W((U0+3,V0),(U1,V0),[t],1.1,2.0,5.6,'arch'); W((U0+3,V1),(U1,V1),[t],1.1,2.0,5.6,'arch')
    W((U0,V0),(U0,V1),[0.5],1.8,0.7,4.2,'door')
    W((U0,V0),(U0,V1),[0.18,0.82],1.0,3.2,6.2,'arch')
    for a in range(8):
     import math as _m; u=CU+1+3.45*_m.cos(a*_m.pi/4); v=CV+3.45*_m.sin(a*_m.pi/4)
     W((u-0.4,v),(u+0.4,v),[0.5],0.65,9.0,10.2,'disc')  # drum round windows
    for v in (V0+3.2,CV,V1-3.2): s.column(U0+0.5,v,0.6,7.6,0.28)
    s.steps(((U0,V0),(U0,V1)),0.5,w=4.0,top=0.6,n=4)
    s.band(U0+3,U1,V0,V1,6.6,7.0,mat='trim',off=0.1)
    s.band(U0,U0+3.4,V0,V0+3.6,8.9,9.6,mat='trim',off=0.08); s.band(U0,U0+3.4,V1-3.6,V1,8.9,9.6,mat='trim',off=0.08)
    s.box(CU+0.9,CU+1.1,CV-0.1,CV+0.1,13.2,14.1,mat='accent'); s.box(CU+0.65,CU+1.35,CV-0.08,CV+0.08,13.75,13.9,mat='roof')  # dome cross
    for v in (V0+1.8,V1-1.8): s.box(U0+1.6,U0+1.8,v-0.1,v+0.1,12.0,12.8,mat='accent')
    # stage-5 fix: tower drums/domes/crosses, pediment, triple arch, drum windows
    for v in (V0+1.8,V1-1.8):
     s.cyl(U0+1.7,v,1.85,9.6,11.0,seg=12)
     s.cone(U0+1.7,v,2.05,11.0,13.0,seg=12)
     s.box(U0+1.62,U0+1.78,v-0.08,v+0.08,13.0,13.85,mat='roof')
     s.box(U0+1.42,U0+1.98,v-0.06,v+0.06,13.5,13.62,mat='roof')
     W((U0,v-1.2),(U0,v+1.2),[0.5],1.0,6.4,8.9,'arch')
     W((U0,v-1.2),(U0,v+1.2),[0.5],0.9,2.2,5.2,'arch')
    s.B.g.triangle('trim',__import__('sculpt_lib').P(s.T(U0-0.15,V0+2.2),7.6),__import__('sculpt_lib').P(s.T(U0-0.15,V1-2.2),7.6),__import__('sculpt_lib').P(s.T(U0-0.15,CV),9.3))
    for v in (V0+2.6,V0+5.4,V1-5.4,V1-2.6): s.column(U0+0.35,v,0.6,7.6,0.3)
    W((U0+0.2,V0),(U0+0.2,V1),[0.5],2.0,0.7,4.6,'arch')
    W((U0+0.2,V0),(U0+0.2,V1),[0.3,0.7],1.25,1.4,5.4,'arch')
    for t in (0.12,0.32,0.52,0.72,0.9):
     W((U0+3,V0),(U1,V0),[t],1.2,1.9,5.8,'arch'); W((U0+3,V1),(U1,V1),[t],1.2,1.9,5.8,'arch')
    s.band(U0+3,U1,V0,V1,8.05,8.35,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/dome top 13.5 m from photo proportion (towers+dome over 2-story nave); Overture height 5.28 m is ML eave-ish, not dome.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
