#!/usr/bin/env python3
"""Notre Dame de Lourdes Catholic Church (200 N. Carbon Ave., Price).
Evidence: Story-and-half painted-brick church on high basement, 3 bays front x 5 deep, medium gable roof gable-end to front (west), recessed full-width front porch on four square brick pillars, wide front steps, central door flanked by stained-glass triple windows, rose window + Gothic windows in gable, cross on small cupola at peak, Gothic side windows, rear chimney. Photos pp.1-4 viewed.
MATCH: Named top candidate 'Notre Dame de Lourdes Catholic Church', point-in, score 115, 412.8 m2. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002651"; NAME='Notre Dame de Lourdes Catholic Church'; GERS="ff47cd80-ddec-46a6-ae20-7fe21f8ea039"
ANG=0; EAVE=5.2; TOTAL=9.8
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.81089466666667, 39.60266276666667)
FOOTPRINTS=[
 {'gersId': 'ff47cd80-ddec-46a6-ae20-7fe21f8ea039', 'version': 3, 'outline': [[-110.8110465, 39.6027034], [-110.8110652, 39.6027032], [-110.811064, 39.6025756], [-110.8107596, 39.6025773], [-110.8107597, 39.6025904], [-110.8107123, 39.6025907], [-110.8107131, 39.6026806], [-110.8107606, 39.6026803], [-110.8107608, 39.6027049], [-110.8110237, 39.6027035], [-110.8110238, 39.6027217], [-110.8110467, 39.6027216], [-110.8110465, 39.6027034]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004242942fe8b35bc01118906225cd43401e3b037ee8b35bc0e798e26025cd4340a1bdfa78e8b35bc00daf7f3221cd4340c1ba3b7ce3b35bc0ef67c24021cd43408c1aa77ce3b35bc01871a6ae21cd4340c2bdd7b5e2b35bc0d7af2ab121cd434015bc32b9e2b35bc082774da324cd4340a9786d80e3b35bc0c438c9a024cd43403e384481e3b35bc0c951256f25cd4340fbf1f2cfe7b35bc0a5d7666325cd4340c5515ed0e7b35bc0750b13fc25cd4340d7016b30e8b35bc0e14b3cfb25cd43404242942fe8b35bc01118906225cd4340",-110.81089466666667,39.60266276666667)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.2,mat='trim')  # high basement
    s.walls(U0+2.5,U1,V0,V1,1.2,5.2)
    s.roof_gable(U0,U1,V0,V1,5.2,9.0,axis='u',over=0.55)  # gable to front, over porch
    for v in (V0+0.8,V0+Dp*0.36,V0+Dp*0.64,V1-0.8): s.box(U0+0.3,U0+1.1,v-0.4,v+0.4,1.2,5.2)  # 4 brick pillars
    W((U0+2.5,V0),(U0+2.5,V1),[0.5],1.5,1.3,4.1,'door')
    W((U0+2.5,V0),(U0+2.5,V1),[0.18,0.82],1.7,1.8,4.4,'gothic')
    W((U0,V0),(U0,V1),[0.5],1.5,6.2,7.7,'disc')  # rose window
    W((U0,V0),(U0,V1),[0.22,0.78],0.8,5.6,7.0,'gothic')
    for t in (0.15,0.35,0.55,0.75,0.92):
     W((U0+2.5,V0),(U1,V0),[t],1.0,2.0,4.6,'gothic'); W((U0+2.5,V1),(U1,V1),[t],1.0,2.0,4.6,'gothic')
    s.steps(((U0,V0),(U0,V1)),0.5,w=7.0,top=1.2,n=6)
    s.chimney(U1-1.5,CV+1,7.0,9.4,0.8,mat='wall')
    s.band(U0+2.5,U1,V0,V1,4.9,5.2,mat='trim',off=0.09)
    s.box(U0+0.2,U0+1.2,CV-0.5,CV+0.5,8.6,9.3,mat='trim')  # cupola base
    s.box(U0+0.62,U0+0.78,CV-0.08,CV+0.08,9.3,10.2,mat='accent'); s.box(U0+0.4,U0+1.0,CV-0.06,CV+0.06,9.85,9.98,mat='accent')  # cross
    s.brackets(((U0,V0),(U0,V1)),5.1,n=10)  # exposed rafter ends
    # stage-5 fix: gable rose/Gothic pair, triple windows, pillars, side bays
    W((U0-0.05,V0),(U0-0.05,V1),[0.5],2.3,5.9,8.2,'disc')
    W((U0-0.05,V0),(U0-0.05,V1),[0.24,0.76],1.0,5.4,7.3,'gothic')
    for t in (0.3,0.5,0.7): W((U0+2.45,V0),(U0+2.45,V1),[t],1.35,1.7,4.6,'gothic')
    W((U0+2.45,V0),(U0+2.45,V1),[0.5],1.7,1.25,4.3,'door')
    for v in (V0+0.8,V0+Dp*0.36,V0+Dp*0.64,V1-0.8):
     s.box(U0+0.2,U0+1.2,v-0.5,v+0.5,4.85,5.25,mat='trim')
     s.box(U0+0.2,U0+1.2,v-0.5,v+0.5,1.2,1.55,mat='trim')
    for t in (0.1,0.3,0.5,0.7,0.9):
     W((U0+2.5,V0),(U1,V0),[t],1.2,1.85,4.8,'gothic'); W((U0+2.5,V1),(U1,V1),[t],1.2,1.85,4.8,'gothic')
    s.box(U0+0.1,U0+1.3,CV-0.6,CV+0.6,9.0,9.7,mat='trim')
    s.cone(U0+0.7,CV,0.85,9.7,10.5,seg=8)
    s.steps(((U0,V0),(U0,V1)),0.5,w=8.5,top=1.2,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2/ridge 9.0, cupola cross 9.8 m from photo proportion; Overture height 5.77 m approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
