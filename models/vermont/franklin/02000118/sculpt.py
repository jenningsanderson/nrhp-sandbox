#!/usr/bin/env python3
"""Swanton School (02000118), Swanton, Franklin County, VT.
Evidence: Colonial Revival 2.5-story symmetrical brick school, hipped slate roof, elevated basement, projecting central pavilions on all facades (Section 7).
Evidence: Marble belt course/quoins/name panels, bracketed eaves, hipped dormers, five brick chimneys.
Evidence: Dense 2/2 window banks, 15 bays E/W and 13 N/S; north shed porch; photos confirm large hip-roof school.
Match: confident: point-in footprint. Chosen 036f1dd4-2128-4db4-baed-f36f87b3c80a score 90.0 dist 0.0m.
Footprint problem: simplified rectangle: pavilions modelled as projections; separate boiler plant not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -30.9 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (independent judge stage 3, mean 2.40 HELD): shallower hipped slate roof, windowed projecting pavilions, marble belt/quoins, bracketed eaves, dormers, five chimneys, dense banks."""
import sys
from pathlib import Path
REF="02000118"; NAME='Swanton School'; GERS="036f1dd4-2128-4db4-baed-f36f87b3c80a"
ANG=-30.9; EAVE=9.2; TOTAL=14.0
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.32, 0.36, 0.42, 1]; ACCENT=[0.13, 0.17, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-73.123463075, 44.916296975)
FOOTPRINTS=[
 {'gersId': '036f1dd4-2128-4db4-baed-f36f87b3c80a', 'version': 3, 'outline': [[-73.1237293, 44.9162703], [-73.1233717, 44.9161179], [-73.1231968, 44.9163236], [-73.1235545, 44.9164761], [-73.1237293, 44.9162703]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a5434c2eeb4752c0e7655e584875464020306a52e54752c0dee3f1594375464033bed474e24752c0c8467b174a75464083312251e84752c06688be164f754640a5434c2eeb4752c0e7655e5848754640",-73.123463075,44.916296975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(-16.5,16.5,-13.3,13.3,0,9.2)
    s.roof_hip(-16.5,16.5,-13.3,13.3,9.2,12.5,5.2)  # hipped slate roof, not oversize slab
    W(((-16.5,-13.3),(16.5,-13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,1.0,3.2,'rect')
    W(((16.5,13.3),(-16.5,13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,1.0,3.2,'rect')
    W(((-16.5,13.3),(-16.5,-13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,1.0,3.2,'rect')
    W(((16.5,-13.3),(16.5,13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,1.0,3.2,'rect')
    W(((-16.5,-13.3),(16.5,-13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,4.4,6.6,'rect')
    W(((16.5,13.3),(-16.5,13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,4.4,6.6,'rect')
    W(((-16.5,13.3),(-16.5,-13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,4.4,6.6,'rect')
    W(((16.5,-13.3),(16.5,13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,4.4,6.6,'rect')
    W(((-16.5,-13.3),(16.5,-13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,7.6,9.0,'rect')
    W(((16.5,13.3),(-16.5,13.3)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.0,7.6,9.0,'rect')
    W(((-16.5,13.3),(-16.5,-13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,7.6,9.0,'rect')
    W(((16.5,-13.3),(16.5,13.3)),[0.045, 0.136, 0.227, 0.318, 0.409, 0.5, 0.591, 0.682, 0.773, 0.864, 0.955],1.0,7.6,9.0,'rect')
    s.win(((-16.5,-13.3),(16.5,-13.3)),0.5,1.25,0.25,2.85,'door')
    # projecting central pavilions, windowed on their own faces
    s.box(-3.4,3.4,-14.3,-12.6,0,10.2,mat='wall'); s.roof_hip(-3.4,3.4,-14.3,-12.6,10.2,11.9,1.3)
    s.box(-3.4,3.4,12.6,14.3,0,10.2,mat='wall'); s.roof_hip(-3.4,3.4,12.6,14.3,10.2,11.9,1.3)
    s.box(16.2,17.6,-3.2,3.2,0,10.2,mat='wall'); s.roof_hip(16.2,17.6,-3.2,3.2,10.2,11.9,0.7)
    s.box(-17.6,-16.2,-3.2,3.2,0,10.2,mat='wall'); s.roof_hip(-17.6,-16.2,-3.2,3.2,10.2,11.9,0.7)
    for seg in (((-3.4,-14.3),(3.4,-14.3)),((3.4,14.3),(-3.4,14.3))):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.05,1.0,3.2); s.win(seg,t,1.05,4.4,6.6); s.win(seg,t,1.05,7.6,9.2)
    for seg in (((17.6,-3.2),(17.6,3.2)),((-17.6,3.2),(-17.6,-3.2))):
        for t in (0.3,0.7):
            s.win(seg,t,1.05,1.0,3.2); s.win(seg,t,1.05,4.4,6.6); s.win(seg,t,1.05,7.6,9.2)
    s.box(-3.6,3.6,-15.6,-14.3,3.25,3.6,mat='roof')  # north shed porch roof
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,-15.35,0,3.25,r=0.11)
    s.box(-3.6,3.6,-15.6,-14.3,0,0.35,mat='trim')  # porch deck
    for u in (-12,-6,0,6,12): s.chimney(u,0,11.6,14.0,w=0.9,mat='wall')  # five brick chimneys
    for u in (-11,-5.5,5.5,11):
        s.dormer(u,-11.2,'S',9.9,w=1.5,h=1.35,depth=1.6); s.dormer(u,11.2,'N',9.9,w=1.5,h=1.35,depth=1.6)
    s.band(-16.5,16.5,-13.3,13.3,3.5,3.85,mat='trim',off=0.09)  # marble belt course
    s.band(-16.5,16.5,-13.3,13.3,6.85,7.15,mat='trim',off=0.09)
    s.brackets(((-16.5,-13.3),(16.5,-13.3)),9.15,n=16); s.brackets(((16.5,13.3),(-16.5,13.3)),9.15,n=16)  # bracketed eaves
    for u,v in ((-16.5,-13.3),(16.5,-13.3),(-16.5,13.3),(16.5,13.3)):  # marble quoins
        for k in range(7): s.box(u-0.34,u+0.34,v-0.34,v+0.34,0.4+k*1.25,0.95+k*1.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m/ridge 13.2m from 2.5 stories + basement; Overture height 7.8m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
