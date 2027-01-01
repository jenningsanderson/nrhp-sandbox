#!/usr/bin/env python3
"""Leeds Tithing Office (SW Corner 100 West and 100 North, Leeds).
Evidence: One-story stone rectangular 19x30 ft, gable roof, chimney east end, coursed ashlar, quoin-like corner stones, wide returning cornice (Greek Revival). Door+window south, two windows east facing main road, one window west, off-center door north; 6/4 sash, red sandstone lintels, main south door deep-set with stone steps. Photo p.1 viewed (gable end + stone fence).
MATCH: Reassigned: nearest candidates 1db7a67c (114 m2, 9.5x12 m) and a435f3ac (95 m2) rejected as too large for documented 19x30 ft (5.8x9.1 m, 53 m2); 77fc0d3f is 6.1x10.1 m, 62 m2, 23.1 m from NRHP point at SW corner of 100 West/100 North - size+corner convergence. Identity held (assumptive).
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.36300960699998, 37.23648598700004]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="85000291"; NAME='Leeds Tithing Office'; GERS="77fc0d3f-e6d7-48ee-a8df-cb945d6c60c4"
ANG=128.76; EAVE=3.4; TOTAL=6.0
WALL=[0.66, 0.48, 0.36, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-113.36298110, 37.23622518)
FOOTPRINTS=[
 {'gersId': '77fc0d3f-e6d7-48ee-a8df-cb945d6c60c4', 'version': 2, 'outline': [[-113.3629903, 37.2362781], [-113.3630441, 37.2362435], [-113.3629719, 37.2361723], [-113.3629181, 37.2362068], [-113.3629903, 37.2362781]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fad0aa3b3b575cc069215c5c3e9e42405e20521d3c575cc040321d3a3d9e42407df77dee3a575cc04d5cd8e43a9e424018a8d60c3a575cc0e18b40063c9e4240fad0aa3b3b575cc069215c5c3e9e4240",-113.36298110,37.23622518)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.92,0.92)
A0=CU-Wd*0.92/2; A1=CU+Wd*0.92/2; B0=CV-Dp*0.92/2; B1=CV+Dp*0.92/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Documented 19x30 ft stone block inside oversize trace; lower, photo-true roof pitch.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')
    s.walls(A0,A1,B0,B1,0.45,3.4)
    s.roof_gable(A0,A1,B0,B1,3.4,4.85,axis='u',over=0.45)
    # Quoin-like corner stones, full height, seated on corners.
    for _u,_v in [(A0,B0),(A0,B1),(A1,B0),(A1,B1)]:
        s.box(_u-0.17,_u+0.17,_v-0.17,_v+0.17,0.45,3.4,mat='trim')
    # Documented openings, regular sash, no overlaps: S door+window, E two, W one, N off-centre door+window.
    W(((A0,B1),(A0,B0)),[0.2],0.9,1.0,2.7)                 # south window
    W(((A0,B1),(A0,B0)),[0.58],1.05,0.45,2.45,'door')      # south main door
    W(((A1,B0),(A0,B0)),[0.3,0.7],0.9,1.0,2.7)             # east, facing road
    W(((A0,B1),(A1,B1)),[0.5],0.9,1.0,2.7)                 # west
    W(((A1,B0),(A1,B1)),[0.32],1.0,0.45,2.4,'door')        # north off-centre door
    W(((A1,B0),(A1,B1)),[0.72],0.9,1.0,2.7)                # north window
    s.chimney(A1-0.55,CV,3.1,5.35,w=0.5)                   # east-end chimney, to scale
    s.band(A0,A1,B0,B1,3.08,3.4,mat='trim',off=0.1)         # wide returning cornice
    s.band(A0,A1,B0,B1,0.45,0.73,mat='trim',off=0.07)
    s.steps(((A0,B1),(A0,B0)),0.58,w=1.8,top=0.45,n=3)      # stone entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4 m ridge 5.2 m from documented stories/photo proportions; Overture height 5.504950523376465.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
