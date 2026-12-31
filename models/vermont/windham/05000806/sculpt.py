#!/usr/bin/env python3
"""Butterfield House (05000806), Grafton, Windham County, VT.
Evidence: Butterfield House c.1811-69, now Grafton Public Library: 2.5-story 5x5-bay main block + 1.5-story rear ell, clapboard, asphalt gable roofs, full-facade 2-story recessed portico under pedimented gable on paneled polygonal columns, modillion cornices, corner pilasters. Photos PDF not digitized.
Match: Chosen 17e3915c score 0.0, dist 0.0m, area 206m2, named 'Grafton Public Library'; evidence ["reassigned named footprint 'Grafton Public Library' (Butterfield House); NRHP point ~200m north"]. Rejected neighbours: d11e8892 (0, 300m), 9d1126bd (0, 265m), 3b63be9a (0, 265m).
Footprint problem: reassigned named footprint 'Grafton Public Library' (Butterfield House); NRHP point ~200m north
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 59 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; stage-5 fix of the independent judge largest discrepancy
(rounds/stage-5.gltf; awaiting independent re-judge, no score claimed)."""
import math, sys
from pathlib import Path
REF="05000806"; NAME='Butterfield House'; GERS="17e3915c-947d-46c1-bf78-4f890e8762da"
ANG=59; EAVE=6.8; TOTAL=10.75; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.60715371250001, 43.1716955)
FOOTPRINTS=[{'gersId': '17e3915c-947d-46c1-bf78-4f890e8762da', 'version': 2, 'outline': [[-72.6070162, 43.1717403], [-72.6071658, 43.1718046], [-72.6072292, 43.1717261], [-72.6071922, 43.1717102], [-72.607254, 43.1716337], [-72.6071801, 43.1716019], [-72.6071154, 43.1716819], [-72.6070768, 43.1716653], [-72.6070162, 43.1717403]]}]
U0,U1,V0,V1=(-10.05, 9.99, -7.07, 7.05)  # footprint bounds in frame (m)
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000001ac9795ad92652c0dff30d96fb954540fb8ff1cddb2652c0b42671b1fd95454048cbdcd7dc2652c050afef1efb954540b958ac3cdc2652c0dfb18e99fa9545405f97e13fdd2652c01c32d417f89545400c12ec09dc2652c03a37120df795454078f98cfada2652c057e828acf9954540438aa658da2652c0d4ade820f99545401ac9795ad92652c0dff30d96fb954540",-72.60715371250001,43.1716955)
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

    blk(-9.9,0.0,-3.4,3.4,4.2,6.4)                   # 1.5-story rear ell
    blk(0.0,9.9,-6.9,5.1,6.8,10.2,roof='gv')         # 5x5 main block, front recessed
    for h0,h1 in ((1.0,2.9),(4.1,6.0)):
        W(fN(0.0,9.9,5.1),5,h0,h1,1.0,skip=(2,) if h0<2 else ())
        W(fE(9.9,-6.9,5.1),5,h0,h1,1.0); W(fW(0.0,-6.9,5.1),5,h0,h1,1.0)
        W(fS(0.0,9.9,-6.9),5,h0,h1,1.0)
    s.win(fN(0.0,9.9,5.1),0.5,1.4,0.15,2.9,'door')
    W(fS(-9.9,0.0,-3.4),4,1.0,2.8,0.9); W(fN(-9.9,0.0,3.4),4,1.0,2.8,0.9); W(fW(-9.9,-3.4,3.4),3,1.0,2.8,0.9)
    s.box(0.0,9.9,5.1,7.0,0,0.35,mat='trim')         # portico deck
    s.box(0.0,9.9,5.1,7.0,3.35,3.6,mat='trim')       # 2nd-story balcony slab
    for i in range(6):                                # paneled polygonal columns
        u = 0.35+i*1.84
        s.cyl(u,6.65,0.24,0.35,6.8,mat='trim',seg=8)
        s.box(u-0.3,u+0.3,6.35,6.95,0.35,0.75,mat='trim')
    s.rail(((0.2,6.65),(9.7,6.65)),3.6,4.45,n=19)
    s.roof_gable(0.0,9.9,5.0,7.05,6.8,8.9,axis='v',gable='wall')  # pedimented gable
    s.brackets(fN(0.0,9.9,7.0),6.7,16); s.brackets(fE(9.9,-6.9,5.1),6.7,16)
    for u,v in ((0.0,-6.9),(9.9,-6.9),(0.0,5.1),(9.9,5.1)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.8,mat='trim')        # corner pilasters
    s.chimney(4.95,1.5,8.8,10.75,w=0.85,mat='accent'); s.chimney(4.95,-3.5,8.8,10.75,w=0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 10.2m from documented stories/roof form in Section 7; Overture height 4.520487308502197 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
