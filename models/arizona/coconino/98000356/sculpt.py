#!/usr/bin/env python3
"""DelSue Motor Inn (98000356), 234 E US 66, Williams.
Evidence (text+photos): Section 7 + photo viewed: DelSue Motor Inn / Grand Motel 1936 Spanish Colonial Revival, stucco brick/block, units enclose 3 sides of courtyard open north to Route 66, verandas 4 ft with low adobe-look wall curved/arched openings square posts, hipped metal-tile roofs terracotta ~30deg, central square double unit in courtyard, 1939 office curved wall glass block + picture window, 1963 two-story room#1 with neon signs, crown sign in driveway.
MATCH: Rejected nearest 69.5 m2 at 9.4 m (single small unit); chose 'Grand Motel' 773.6 m2 at 11.4 m score 28.6, U-shaped courtyard footprint, name+form convergence. Other name in nomination is Grand Motel. GERS 7bf550ec-4e1c-424b-8927-3e334c4c42e9 v2 score 28.6 dist 11.4m area 773.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 112.54deg (footprint longest edge),
u -26.5..18.1m, v -17.2..20.9m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000356"; NAME="DelSue Motor Inn"; GERS="7bf550ec-4e1c-424b-8927-3e334c4c42e9"
ANG=112.54; EAVE=3.4; TOTAL=5.6
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.62, 0.3, 0.18, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-112.18519512,35.25128544)
FOOTPRINTS=[
 {'gersId': '7bf550ec-4e1c-424b-8927-3e334c4c42e9', 'version': 2, 'outline': [[-112.1849089, 35.2511231], [-112.1850969, 35.2514957], [-112.185122, 35.2514873], [-112.1851615, 35.251474], [-112.185007, 35.2511676], [-112.1852633, 35.2510814], [-112.1854164, 35.2513849], [-112.1854833, 35.2513624], [-112.1852968, 35.2509926], [-112.1849089, 35.2511231]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000518f238cd50b5cc094e23ecd24a04140d305aba0d80b5cc0d54ad70231a041404af1f109d90b5cc0ff6d60bc30a041409dbe9eafd90b5cc0ace5ce4c30a04140fda19927d70b5cc04ce8894226a041408aa9995adb0b5cc023d1706f23a041401789bfdcdd0b5cc0a71a62612da0414011dd58f5de0b5cc0d7b8a3a42ca041406c031ce7db0b5cc0dd44888620a04140518f238cd50b5cc094e23ecd24a04140",-112.18519512,35.25128544)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-26.5,18.1,-17.2,-10.8,0,3.4); s.roof_hip(-26.5,18.1,-17.2,-10.8,3.4,5.6,3.0,over=0.45)
    s.walls(-26.5,-18.6,-10.8,20.9,0,3.4); s.roof_hip(-26.5,-18.6,-10.8,20.9,3.4,5.6,3.4,over=0.45)
    s.walls(-18.6,18.1,14.4,20.9,0,3.4); s.roof_hip(-18.6,18.1,14.4,20.9,3.4,5.6,3.0,over=0.45)
    s.walls(-4.0,6.0,-2.0,7.0,0,3.3)            # central double unit in courtyard
    s.roof_hip(-4.0,6.0,-2.0,7.0,3.3,5.4,3.2,over=0.45)
    return s
def stage2(s):
    # veranda arches + room doors/windows on modelled courtyard faces
    A=((-18.6,-10.8),(18.1,-10.8))
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.win(A,t,1.7,0.25,2.75,'arch')
    C=((18.1,14.4),(-18.6,14.4))
    for t in (0.08,0.20,0.32,0.44,0.56,0.68,0.80,0.92):
        s.win(C,t,1.7,0.25,2.75,'arch')
    L=((-18.6,14.4),(-18.6,-10.8))
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(L,t,1.7,0.25,2.75,'arch')
    CF=((-4.0,-2.0),(6.0,-2.0)); s.win(CF,0.3,1.0,0.2,2.4,'door'); s.win(CF,0.7,1.1,1.0,2.5)
    CB=((6.0,7.0),(-4.0,7.0)); s.win(CB,0.5,1.0,0.2,2.4,'door'); s.win(CB,0.22,1.1,1.0,2.5)
def stage3(s):
    for u in range(-16,18,6): s.column(u,-9.9,0,2.9,0.14,mat='trim')   # veranda posts
    for u in range(-16,18,6): s.column(u,13.5,0,2.9,0.14,mat='trim')
    s.cyl(17.2,-13.8,1.9,0,3.4,mat='accent',seg=12)  # curved glass-block office wall
    s.box(14.5,18.1,-17.2,-10.8,3.4,5.9,mat='wall')  # 1963 two-story sign facade end
    s.box(14.7,17.9,-17.55,-17.15,4.3,5.5,mat='accent')  # neon sign band (lettering not modelled)
    s.column(10.5,1.5,0,6.4,0.13,mat='accent')       # crown sign pole in driveway
    s.box(8.9,12.1,1.25,1.75,5.2,6.7,mat='trim')     # crown sign board

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Wing eave 3.4/hip total 5.6 m one-story motel + photo; central unit similar.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
