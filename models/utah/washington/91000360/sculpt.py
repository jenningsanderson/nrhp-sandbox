#!/usr/bin/env python3
"""St. George Social Hall (212 N. Main St., St. George).
Evidence: T-shaped, stone foundation, gable roofs, adobe/stucco walls; basement wine cellar exposed S with central door flanked by windows, sandstone/basalt; upper story pair windows S, central door between two windows N; large western wing wider (35 vs 23 ft) slightly higher roof same pitch, stepped gable parapet W facade, wood shingles. Historic photo p.1 viewed (stepped parapet, T massing).
MATCH: Point-in-footprint, score 90, 332 m2 T-shaped trace at 212 N Main; adjacent named Opera House rejected as separate building. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.58294630299997, 37.11185239100007]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="91000360"; NAME='St. George Social Hall'; GERS="8a3c020f-6805-4fa3-b955-305ab2208334"
ANG=89.5; EAVE=5.2; TOTAL=9.2
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.42, 0.38, 0.33, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="stucco"
ANCHOR=(-113.58286663, 37.11180446)
FOOTPRINTS=[
 {'gersId': '8a3c020f-6805-4fa3-b955-305ab2208334', 'version': 2, 'outline': [[-113.5828483, 37.1118582], [-113.583016, 37.1118593], [-113.5830171, 37.1117571], [-113.5828458, 37.1117559], [-113.5828463, 37.1117111], [-113.5827568, 37.1117105], [-113.5827548, 37.1118915], [-113.5828479, 37.1118921], [-113.5828483, 37.1118582]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dec1f4624d655cc00c65975e518e4240dd42572250655cc071a0d167518e42409060f42650655cc043cc800e4e8e42401a6778584d655cc049d16f044e8e42400e46915a4d655cc0d38ca08c4c8e424062612de34b655cc0560f98874c8e424092e5c9da4b655cc0a699ee75528e4240b54247614d655cc02317f77a528e4240dec1f4624d655cc00c65975e518e4240",-113.58286663,37.11180446)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.96,0.96)
A0=U0+Wd*0.02; A1=U0+Wd*0.62; B0=V0+Dp*0.08; B1=V0+Dp*0.92
def build():
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing/roof
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')  # foundation
    s.walls(U0+Wd*0.02,U0+Wd*0.62,V0+Dp*0.08,V0+Dp*0.92,0.45,5.6)  # volume 1
    s.roof_gable(U0+Wd*0.02,U0+Wd*0.62,V0+Dp*0.08,V0+Dp*0.92,5.6,8.6,axis='v',over=0.5)
    s.walls(U0+Wd*0.55,U0+Wd*0.98,V0+Dp*0.28,V0+Dp*0.72,0.45,5.0)  # volume 2
    s.roof_gable(U0+Wd*0.55,U0+Wd*0.98,V0+Dp*0.28,V0+Dp*0.72,5.0,7.8,axis='v',over=0.5)
    # Stage 2: identity - openings, porch, signature features
    W(((A0,B1),(A1,B1)),[0.113, 0.887],0.95,0.6,2.2,'arch')  # W windows
    W(((A0,B1),(A1,B1)),[0.25, 0.75],0.95,3.0,4.8,'arch')  # W windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,0.6,2.2,'arch')  # E windows
    W(((A1,B0),(A0,B0)),[0.25, 0.75],0.95,3.0,4.8,'arch')  # E windows
    W(((A1,B0),(A1,B1)),[0.125, 0.375, 0.625, 0.875],0.95,0.6,2.2,'arch')  # N windows
    W(((A1,B0),(A1,B1)),[0.125, 0.375, 0.625, 0.875],0.95,3.0,4.8,'arch')  # N windows
    W(((A0,B1),(A0,B0)),[0.125, 0.375, 0.625, 0.875],0.95,0.6,2.2,'arch')  # S windows
    W(((A0,B1),(A0,B0)),[0.125, 0.375, 0.625, 0.875],0.95,3.0,4.8,'arch')  # S windows
    W(((A0,B1),(A1,B1)),[0.5],1.1,0.45,2.45,'door')  # front door(s) W
    # stepped gable parapet on west facade (signature, full scale)
    for i,h in enumerate([6.4,7.4,8.4,9.2,8.4,7.4,6.4]):
        fu=0.08+i*0.14; s.box(U0+Wd*fu-Wd*0.08,U0+Wd*fu+Wd*0.08,B1-0.25,B1+0.25,5.2,h,mat='wall')
    s.chimney(U0+Wd*0.9,V0+Dp*0.5,4.6000000000000005,8.6,w=0.75)  # chimney seated in roof
    # Stage 3: materials/refinement - trim bands, steps
    s.band(A0,A1,B0,B1,4.88,5.2,mat='trim',off=0.09)  # eave cornice/frieze
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)  # water table
    s.steps(((A0,B1),(A1,B1)),0.5,w=2.2,top=0.45,n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2 m ridge 8.2 m from documented stories/photo proportions; Overture height 7.031387805938721.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
