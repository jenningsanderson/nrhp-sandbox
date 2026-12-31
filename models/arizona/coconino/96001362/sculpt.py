#!/usr/bin/env python3
"""Tuba Trading Post (96001362), Jct. of Main and Moenave Sts., NW corner, Tuba City.
Evidence (text+photos): Section 7 + photo viewed: Tuba Trading Post mixed stone episodes: 1891 shed-roofed 70x30 ft blue-limestone store centre, 1905 two-story octagon (Navajo hogan pattern) with 8-sided wooden clerestory 3 sash windows/side, embossed metal shingle roof+clerestory walls, east entry wing gabled boxed cornice returns with sign + upper 1/1 windows, 1927 Spanish Colonial Revival living quarters west, 1930s NW room, 1955 cement-block room. Photo: stone gable front, sign, door flanked by wagon wheels, upper paired window, flat-roof side wings with painted sign.
MATCH: Point-in-footprint score 111.8, name 'Tuba City Trading Post', area 931.4 m2 complex footprint. GERS 4edcc709-c50b-4a6f-bf36-ba386ac06a7c v4 score 111.8 dist 0.0m area 931.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 179.84deg (footprint longest edge),
u -23.6..25.1m, v -13.9..12.1m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001362"; NAME="Tuba Trading Post"; GERS="4edcc709-c50b-4a6f-bf36-ba386ac06a7c"
ANG=179.84; EAVE=4.6; TOTAL=8.6
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.25, 0.22, 0.19, 1]; TEXTURE="stone"
ANCHOR=(-111.24030465,36.13021363)
FOOTPRINTS=[
 {'gersId': '4edcc709-c50b-4a6f-bf36-ba386ac06a7c', 'version': 4, 'outline': [[-111.2402072, 36.130298], [-111.240207, 36.1303389], [-111.2405124, 36.1303396], [-111.2405717, 36.1303397], [-111.2405717, 36.1303298], [-111.2405836, 36.1303298], [-111.2405844, 36.1301486], [-111.2405315, 36.1301484], [-111.2405312, 36.1302284], [-111.2404591, 36.1302282], [-111.2404596, 36.1301229], [-111.2403484, 36.1301226], [-111.2403483, 36.1301537], [-111.2403283, 36.1301536], [-111.2402897, 36.1301243], [-111.2402633, 36.1301043], [-111.2401682, 36.1301073], [-111.2401037, 36.1301615], [-111.2400565, 36.1301644], [-111.2400577, 36.1301775], [-111.2400424, 36.1301784], [-111.240049, 36.1302492], [-111.2400749, 36.1302477], [-111.2401021, 36.130246], [-111.2401644, 36.1302979], [-111.2402072, 36.130298]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000e110058e5fcf5bc0fb5dd89aad1042404c512e8d5fcf5bc0c472f0f1ae10424014121f8e64cf5bc0d6afcff7ae104240f6f5d78665cf5bc06b6fa6f8ae104240f6f5d78665cf5bc0dc589aa5ae1042400d7dc1b865cf5bc0dc589aa5ae104240617b1cbc65cf5bc0624f96b5a81042401a8a3bde64cf5bc039d0e8b3a8104240bb6af9dc64cf5bc05581ff52ab104240a3a190ae63cf5bc02b025251ab1042409780a9b063cf5bc0f8faffdda7104240576941de61cf5bc039bc7bdba71042408c09d6dd61cf5bc0097a5ee0a81042406933f38961cf5bc074ba87dfa810424034c40ce860cf5bc01b75bee9a710424075fb517960cf5bc0d4c8f841a7104240822271ea5ecf5bc0453c235ba710424083c9e8db5dcf5bc062d9cc21a91042404d2cf0155dcf5bc03e8d203aa9104240caa9f81a5dcf5bc0689604a8a9104240d069ccda5ccf5bc0a35291afa9104240001c7bf65ccf5bc0432a7b01ac104240ca051d635dcf5bc08af0e5f4ab104240dccc32d55dcf5bc0a837a3e6ab10424076ea80da5ecf5bc0669e019aad104240e110058e5fcf5bc0fb5dd89aad104240",-111.24030465,36.13021363)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: signature 1905 octagon/clerestory uncompressed and clear of
    # the entry wing; regular octagons, two-story stone drum + tall clerestory.
    s.walls(-8.0,14.0,-9.0,7.0,0,3.8)           # 1891 shed-roof store centre
    s.roof_shed_v(-8.0,14.0,-9.0,7.0,4.6,3.8,over=0.35)
    import math as _m
    oct1=[(-15.5+7.0*_m.cos(_m.radians(22.5+45*i)),0.5+7.0*_m.sin(_m.radians(22.5+45*i))) for i in range(8)]
    s.prism(oct1,0,4.6,mat='wall')              # 1905 two-story stone octagon
    oct2=[(-15.5+5.2*_m.cos(_m.radians(22.5+45*i)),0.5+5.2*_m.sin(_m.radians(22.5+45*i))) for i in range(8)]
    s.prism(oct2,4.6,6.8,mat='accent')          # 8-sided wooden clerestory
    s.cone(-15.5,0.5,5.5,6.8,8.6,mat='roof',seg=8)  # embossed-metal octagon roof
    s.walls(-25.5,-21.8,-4.0,5.5,0,4.2)         # narrow east entry wing, clear of octagon
    s.roof_gable(-25.5,-21.8,-4.0,5.5,4.2,6.2,axis='u',over=0.4)
    s.walls(14.0,25.0,-13.0,7.0,0,4.0)          # 1927 Spanish Colonial Revival quarters
    s.band(14.0,25.0,-13.0,7.0,3.7,4.25,mat='trim',off=0.12)  # parapet, not a hip roof
    s.roof_shed_v(14.0,25.0,-13.0,7.0,4.25,3.95,over=0.15)
    return s
def stage2(s):
    E=((-25.5,5.5),(-25.5,-4.0))
    s.win(E,0.5,1.6,0.15,2.7,'door'); s.win(E,0.5,1.5,3.4,5.2)  # entry + upper paired window
    F=((-8.0,-9.0),(14.0,-9.0))
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(F,t,1.2,1.1,2.8)
    W=((25.0,7.0),(25.0,-13.0))
    for t in (0.25,0.55,0.85): s.win(W,t,1.15,1.1,2.7)
    # clerestory windows on modelled octagon faces
    import math as _m
    oct2=[(-15.5+5.2*_m.cos(_m.radians(22.5+45*i)),0.5+5.2*_m.sin(_m.radians(22.5+45*i))) for i in range(8)]
    for i in range(8):
        for t in (0.24,0.5,0.76):               # THREE sash windows per clerestory side
            s.win((oct2[i],oct2[(i+1)%8]),t,0.55,4.95,6.45)
    oct1=[(-15.5+7.0*_m.cos(_m.radians(22.5+45*i)),0.5+7.0*_m.sin(_m.radians(22.5+45*i))) for i in range(8)]
    for i in (0,1,2,6,7):
        s.win((oct1[i],oct1[(i+1)%8]),0.5,1.0,1.2,3.2)  # octagon drum windows
def stage3(s):
    s.box(-25.85,-25.45,-1.8,3.2,2.95,3.55,mat='trim')  # trading-post sign band (lettering not modelled)
    s.box(-8.0,10.0,-9.45,-9.05,2.95,3.5,mat='trim')    # painted side sign band
    for v in (-2.6,4.4): s.win(((-25.5,v+0.8),(-25.5,v-0.8)),0.5,1.05,0.9,2.0,'disc')  # wagon wheels
    s.steps(((-25.5,5.5),(-25.5,-4.0)),0.5,w=2.4,top=0.4,n=2)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Octagon eave 4.6, clerestory+roof total 8.6 m (stage-5 uncompressed); Overture 3.44 m is low wing.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
