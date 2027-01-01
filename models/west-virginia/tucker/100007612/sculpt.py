#!/usr/bin/env python3
"""Buxton and Landstreet Company Store (571 Douglas Rd., Thomas).
Evidence: NOT DIGITIZED at NPS (placeholders). Substitute photos viewed (CoalCampUSA Dec 2005, cache-wv5): 1900 company store, 2-story, red brick long sides, tan/yellow brick front, flat roof parapet, front ground storefront glass bays, upper arched windows six each side of large central arch, stone basement/front terrace, side upper tall narrow windows 8 bays + small lower windows, plaques A.D. 1900 over doorway (lettering not modelled). Label substitute-source.
MATCH: Top score 106.7 point-in-footprint name 'Buxton & Landstreet Gallery and Studios', 914.2 m2 rectangle 37.7x24.3 m. Accepted high confidence; evidence substitute.
Frame u at 90 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100007612"; NAME='Buxton and Landstreet Company Store'; GERS="d54c3d75-7292-44ae-a1fb-3ed102ccbf35"
ANG=90; EAVE=8.6; TOTAL=9.3
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-79.50695354999999, 39.14210955)
FOOTPRINTS=[
 {'gersId': 'd54c3d75-7292-44ae-a1fb-3ed102ccbf35', 'version': 2, 'outline': [[-79.5067356, 39.1419995], [-79.5067351, 39.142219], [-79.5071715, 39.1422196], [-79.507172, 39.1420001], [-79.5067356, 39.1419995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000036e275b6ee053c03046240a2d9243400f8f0e596ee053c056ef703b34924340a67d737f75e053c0d36c7940349243409a5c8c8175e053c0adc32c0f2d924340036e275b6ee053c03046240a2d924340",-79.50695354999999,39.14210955)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: long axis v (ang90), front at +v short end; tan front slab over red-brick body
    s.box(-12.2,12.2,-18.9,18.9,0,1.1,mat='trim')  # stone basement
    s.walls(-12.0,12.0,-18.7,18.7,1.1,8.6)
    s.box(-12.25,12.25,18.55,18.95,1.1,8.9,mat='trim')  # tan/yellow brick front read
    for _i in range(12): s.box(-12.3,12.3,-19.0+3.17*_i,-15.83+3.17*_i,8.6,8.9,mat='roof')  # panelized flat roof
    s.band(-12.0,12.0,-18.7,18.7,8.9,9.3,mat='wall',off=0.06)  # parapet
    # openings/features
    W(((-12.0,18.95),(-3.2,18.95)),[0.12,0.28,0.44,0.60,0.76,0.92],0.95,5.2,8.0,'arch')
    W(((3.2,18.95),(12.0,18.95)),[0.08,0.24,0.40,0.56,0.72,0.88],0.95,5.2,8.0,'arch')
    W(((-3.2,18.95),(3.2,18.95)),[0.5],4.6,3.4,8.3,'arch')  # large central arch
    W(((-12.0,18.95),(-3.2,18.95)),[0.25,0.55,0.85],2.3,1.3,4.6)
    W(((3.2,18.95),(12.0,18.95)),[0.15,0.45,0.75],2.3,1.3,4.6)
    W(((-3.2,18.95),(3.2,18.95)),[0.5],2.6,1.1,4.4,'door')
    for seg in [((-12.0,-18.7),(-12.0,18.7)),((12.0,18.7),(12.0,-18.7))]:
        W(seg,[0.10,0.22,0.34,0.46,0.58,0.70,0.82,0.93],1.05,5.0,7.9)
        W(seg,[0.10,0.22,0.34,0.46,0.58,0.70,0.82,0.93],0.95,1.8,3.8)
    W(((12.0,-18.7),(-12.0,-18.7)),[0.2,0.4,0.6,0.8],1.1,5.0,7.9); W(((12.0,-18.7),(-12.0,-18.7)),[0.2,0.4,0.6,0.8],1.0,1.8,3.8)
    # materials/refinement
    s.band(-12.25,12.25,18.55,18.95,8.25,8.9,mat='trim',off=0.05)
    s.brackets(((-12.0,19.0),(12.0,19.0)),8.25,n=16)
    s.band(-12.0,12.0,-18.7,18.7,4.55,4.85,mat='trim',off=0.07)
    s.steps(((-3.2,18.95),(3.2,18.95)),0.5,w=3.4,top=1.1,n=4)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6/total 9.3 (parapet) from 2 tall stories+substitute photo; Overture height 7.89 close.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
