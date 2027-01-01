#!/usr/bin/env python3
"""Isom, Samuel and Elizabeth, House (188 S. 100 West, Hurricane).
Evidence: One-and-half-story Victorian Eclectic central block projecting bays, entry in tower base, black stone foundation, medium brown brick dog-tooth/water-table courses, curved brick arches corbelled hoods, south bay 45-degree corners narrow sash, square brick tower SE porch inside corner blind arches dog-tooth, paired brackets, steep pyramidal tower roof weather vane, steep gable/hip roofs fishscale pediments, ridge cresting, two frame hipped porches E turned columns. Photo p.1 viewed (tower left, porches). Granary not in matched footprint - flagged.
MATCH: Reassigned: nearest ac42e85b (181 m2, E) rejected; 4773efe9 (152 m2, h5.47) pairs with 32ae5e2f granary-scale footprint (30.7 m2) immediately north - documented granary 16x17 ft 12 ft north of NW corner; corner 100W/200S, main floor 1160 sf. Identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.28999278099997, 37.173843645000034]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="93000063"; NAME='Isom, Samuel and Elizabeth, House'; GERS="4773efe9-9c86-4de3-88c6-d0c9e5b99635"
ANG=89.76; EAVE=4.0; TOTAL=10.1
WALL=[0.58, 0.4, 0.3, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="brick"
ANCHOR=(-113.29034249, 37.17391195)
FOOTPRINTS=[
 {'gersId': '4773efe9-9c86-4de3-88c6-d0c9e5b99635', 'version': 3, 'outline': [[-113.2903832, 37.1738893], [-113.2903833, 37.1738456], [-113.2903128, 37.1738454], [-113.2903127, 37.1738514], [-113.2902771, 37.1738513], [-113.2902765, 37.1739644], [-113.2902976, 37.1739644], [-113.2902975, 37.173991], [-113.2903828, 37.1739913], [-113.290383, 37.17393], [-113.2904016, 37.17393], [-113.2904018, 37.1738893], [-113.2903832, 37.1738893]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b3d36aa395525cc0ea4f2c01429642407e33d6a395525cc0d9469792409642400d67237c94525cc0afc7e990409642404307b87b94525cc091ae3ec340964240c6d166e693525cc0fdee67c2409642400893e2e393525cc08a55287744964240de86623c94525cc08a552877449642401327f73b94525cc030664b56459642408a54bda195525cc0eea4cf58459642401f1494a295525cc08ae596564396424030ad97f095525cc08ae5965643964240c56c6ef195525cc0ea4f2c0142964240b3d36aa395525cc0ea4f2c0142964240",-113.29034249,37.17391195)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.2; A1=U0+Wd*0.85; B0=V0+Dp*0.05; B1=V0+Dp*0.95
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Identity still held; form kept, second porch + tower arches added, chimney to scale.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')   # black stone foundation course
    s.walls(U0+Wd*0.2,U0+Wd*0.85,V0+Dp*0.05,V0+Dp*0.95,0.45,4.0)
    s.roof_gable(U0+Wd*0.2,U0+Wd*0.85,V0+Dp*0.05,V0+Dp*0.95,4.0,7.5,axis='v',over=0.45)
    s.walls(U0+Wd*0.02,U0+Wd*0.98,V0+Dp*0.28,V0+Dp*0.72,0.45,4.0)
    s.roof_gable(U0+Wd*0.02,U0+Wd*0.98,V0+Dp*0.28,V0+Dp*0.72,4.0,7.1,axis='u',over=0.45)
    s.brackets(((A0,B0),(A1,B0)),4.0,n=9)                       # paired-bracket eave row
    # Regular windows all elevations, door clear of windows.
    W(((A0,B0),(A1,B0)),[0.15,0.85],0.9,1.0,2.9)
    W(((A0,B0),(A1,B0)),[0.5],1.05,0.45,2.45,'door')
    W(((A1,B1),(A0,B1)),[0.18,0.5,0.82],0.9,1.0,2.9)
    W(((A1,B0),(A1,B1)),[0.55,0.82],0.9,1.0,2.9)
    W(((A0,B1),(A0,B0)),[0.2,0.5,0.8],0.9,1.0,2.9)
    W(((A0,B1),(A0,B0)),[0.5],0.75,3.15,3.85)                  # upper gable window
    # Two frame hipped porches on turned columns (open, never solid).
    _pu0,_pu1=A0+(A1-A0)*0.28,A0+(A1-A0)*0.72
    s.box(_pu0,_pu1,B0-1.9,B0,0,0.45,mat='trim')
    for _f in (0.05,0.38,0.7,0.95): s.column(_pu0+(_pu1-_pu0)*_f,B0-1.65,0.45,2.85,r=0.11)
    s.roof_hip(_pu0,_pu1,B0-1.9,B0,2.85,3.7,inset=0.7,over=0.3)
    _pv0,_pv1=V0+Dp*0.44,V0+Dp*0.74
    s.box(A1,A1+1.7,_pv0,_pv1,0,0.45,mat='trim')
    for _f in (0.08,0.5,0.92): s.column(A1+1.45,_pv0+(_pv1-_pv0)*_f,0.45,2.85,r=0.11)
    s.roof_hip(A1,A1+1.7,_pv0,_pv1,2.85,3.7,inset=0.65,over=0.3)
    # Square entry tower, blind arches, dog-tooth band, pyramidal roof + vane.
    _tu0,_tu1,_tv0,_tv1=U0+Wd*0.72,U0+Wd*0.98,V0+Dp*0.06,V0+Dp*0.34
    s.walls(_tu0,_tu1,_tv0,_tv1,0,6.2)
    s.band(_tu0,_tu1,_tv0,_tv1,5.7,6.2,mat='trim',off=0.12)
    s.band(_tu0,_tu1,_tv0,_tv1,3.35,3.6,mat='trim',off=0.1)    # dog-tooth / water-table course
    s.pyramid((_tu0+_tu1)/2,(_tv0+_tv1)/2,(_tu1-_tu0)/2+0.18,(_tv1-_tv0)/2+0.18,6.2,9.35)
    s.cyl((_tu0+_tu1)/2,(_tv0+_tv1)/2,0.045,9.35,10.05,mat='trim',seg=6)
    W(((_tu1,_tv0),(_tu1,_tv1)),[0.5],0.85,3.8,5.45,'arch')
    W(((_tu0,_tv0),(_tu1,_tv0)),[0.5],0.85,3.8,5.45,'arch')
    W(((_tu0,_tv0),(_tu1,_tv0)),[0.5],0.95,0.45,2.45,'door')   # entry in tower base
    s.chimney(U0+Wd*0.4,CV,4.4,7.95,w=0.5)
    s.band(A0,A1,B0,B1,3.7,4.0,mat='trim',off=0.09)
    s.band(A0,A1,B0,B1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((A0,B0),(A1,B0)),0.5,w=1.8,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m ridge 7.6 m from documented stories/photo proportions; Overture height 5.4666666984558105.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
