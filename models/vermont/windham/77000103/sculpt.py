#!/usr/bin/env python3
"""Canal Street Schoolhouse (77000103), Brattleboro, Windham County, VT.
Evidence: Canal Street Schoolhouse c.1893: 100x40ft 2-story local mountain stone, slate hipped roof bracketed cornice, two wings bisected by projecting stone bell tower with open domed cupola/clock/Palladian window, semicircular columned portico, grouped 6/6 windows stone voussoirs, water table/string course.
Match: Chosen 5732433a score 26.2, dist 13.8m, area 538m2; evidence ['dist 13.8m']. Rejected neighbours: 29e54b28 (30, 10m), b42ac932 (16, 24m).
Footprint problem: reassigned by size/form: top candidate is Brattleboro Food Co-Op (2109m2); chosen 538m2 stone-school footprint 14m south, merged rear mass in outline
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 14 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="77000103"; NAME='Canal Street Schoolhouse'; GERS="5732433a-3c1c-4aee-a441-9ab14b7eebbf"
ANG=14; EAVE=7.6; TOTAL=16.6; FRONT="N"
WALL=[0.7, 0.66, 0.6, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.82, 0.82, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-72.55761871666667, 42.85025251666667)
FOOTPRINTS=[{'gersId': '5732433a-3c1c-4aee-a441-9ab14b7eebbf', 'version': 1, 'outline': [[-72.5578054, 42.8502397], [-72.5577692, 42.8501385], [-72.5573522, 42.8502115], [-72.5574009, 42.8503597], [-72.5577022, 42.8503037], [-72.5576824, 42.850262], [-72.5578054, 42.8502397]]}]
U0,U1,V0,V1=(-15.13, 20.11, -9.66, 7.2)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000010a26b15b32352c064a18ca7d46c4540d42d967db22352c006499f56d16c4540a2d68fa8ab2352c07097fdbad36c4540b410d374ac2352c00eab2e96d86c4540107a9164b12352c07a956bc0d66c454082638511b12352c00a849d62d56c454010a26b15b32352c064a18ca7d46c4540",-72.55761871666667,42.85025251666667)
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

    blk(-15.0,15.5,-9.5,2.7,7.6,11.2,roof='hip')     # 30.5x12.2m = 100x40ft
    blk(-5.0,20.0,2.7,7.1,5.5,8.0,roof='hip')        # merged rear mass, lower
    for a,b in ((-15.0,-2.2),(2.2,15.5)):             # grouped windows flanking tower
        for h0,h1 in ((1.3,3.8),(5.0,7.2)):
            W(fN(a,b,2.7),4,h0,h1,1.15)
            for i in range(4):
                u=a+(i+0.5)/4*(b-a); s.box(u-0.75,u+0.75,2.7,2.84,h1,h1+0.28,mat='trim')
    for h0,h1 in ((1.3,3.8),(5.0,7.2)):
        W(fS(-15.0,15.5,-9.5),8,h0,h1,1.15); W(fW(-15.0,-9.5,2.7),3,h0,h1,1.15); W(fE(15.5,-9.5,2.7),3,h0,h1,1.15)
    W(fN(-5.0,20.0,7.1),7,1.3,3.6,1.1); W(fE(20.0,2.7,7.1),2,1.3,3.6,1.1)
    s.brackets(fN(-15.0,15.5,2.7),7.5,20); s.brackets(fS(-15.0,15.5,-9.5),7.5,20)
    s.walls(-2.0,2.0,0.7,4.7,0,12.0)                 # projecting bell tower
    s.band(-2.0,2.0,0.7,4.7,11.5,12.0,mat='trim',off=0.14)
    s.win(fN(-2.0,2.0,4.7),0.5,1.15,5.2,8.2,'arch')  # Palladian centre
    s.win(fN(-2.0,2.0,4.7),0.16,0.65,5.6,7.6,'rect'); s.win(fN(-2.0,2.0,4.7),0.84,0.65,5.6,7.6,'rect')
    s.win(fN(-2.0,2.0,4.7),0.5,1.35,9.3,10.9,'disc') # clock
    for du in (-1.7,1.7):
        for dv in (1.0,4.4): s.column(du,dv,12.0,14.0,r=0.17)   # open cupola
    s.cone(0.0,2.7,2.55,14.0,16.2,seg=12)             # dome
    s.cyl(0.0,2.7,0.09,16.2,16.6,mat='trim',seg=8)
    s.cyl(0.0,4.7,3.3,0,0.4,mat='trim',seg=18)        # semicircular portico deck
    for k in range(5):
        ang = -1.15+k*0.575
        s.column(3.0*math.sin(ang),4.7+3.0*math.cos(ang),0.4,3.7,r=0.15)
    s.cone(0.0,4.7,3.6,3.7,5.1,seg=18)
    s.win(fN(-2.0,2.0,4.7),0.5,1.6,0.4,3.4,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 11.2m from documented stories/roof form in Section 7; Overture height None corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
