#!/usr/bin/env python3
"""Harmon School (Jct. Kirn Rd. and Harmon Rd., Fallon).
Evidence: Harmon School (1915), Kirn/Harmon Rds, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-6 viewed (1989 principal/east+north elevations). One-story coursed concrete-block school, symmetrical five-bay, raised concrete foundation, intersecting gable roof projecting eaves exposed rafters, two interior brick chimneys corbelled caps, T plan (center hall, flanking classrooms, rear auditorium + 1935 two-bay frame/stucco extension), central three-bay north entrance recessed beneath projecting gable inscribed HARMON 1915 (lettering not modelled), double single-light doors flanked paired 4/4 sash, remaining 2/2 sash, iron bell lost (not modelled). Teacherage and pumphouse are separate contributing buildings, NOT modelled.
MATCH: Chosen 8dc67b35 named 'Harmon School' (387 m2, 37.7 m, score 57.3 name convergence); T-shaped outline (main bar + north rear stem in outline coords) converges with T plan. Anchor unverified (name match, point offset).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000055"; NAME="Harmon School"; GERS="8dc67b35-d930-4521-92eb-bd93e3094f76"
ANG=0; EAVE=4.4; TOTAL=7.0
WALL=[0.78, 0.72, 0.64, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-118.688525, 39.490264725)
FOOTPRINTS=[
 {'gersId': '8dc67b35-d930-4521-92eb-bd93e3094f76', 'version': 2, 'outline': [[-118.6886622, 39.4902524], [-118.6886622, 39.4901561], [-118.6883838, 39.4901585], [-118.6883838, 39.4902573], [-118.6884734, 39.4902622], [-118.688483, 39.4903907], [-118.6885726, 39.4903882], [-118.688579, 39.4902524], [-118.6886622, 39.4902524]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000073bf9e0a13ac5dc08c643497c0be434073bf9e0a13ac5dc0abb7616fbdbe43402806ed7a0eac5dc09fad8383bdbe43402806ed7a0eac5dc009104fc0c0be43409f4abcf20fac5dc085bb69e9c0be43408736001b10ac5dc09b61591fc5be4340fd7acf9211ac5dc012ac600ac5be4340986da7ad11ac5dc08c643497c0be434073bf9e0a13ac5dc08c643497c0be4340",-118.688525,39.490264725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-12,12,-9.5,2,0,0.7,mat='trim')
    s.walls(-12,12,-9.5,1.2,0.7,4.4)  # main five-bay bar
    s.roof_gable(-12,12,-9.5,1.2,4.4,7.0,axis='u',over=0.6)
    s.walls(-4.5,3.5,1.2,13.5,0.7,4.2)  # rear auditorium stem (T)
    s.roof_gable(-4.5,3.5,1.2,13.5,4.2,6.6,axis='v',over=0.55)
    s.walls(-3.2,3.2,-11.2,-9.5,0.7,4.0,sides='ESW')  # recessed north entry projection (front -v in frame)
    s.roof_gable(-3.2,3.2,-11.2,-9.5,4.0,5.7,axis='v',over=0.45)
    W((-3.2,-11.2),(3.2,-11.2),[0.5],1.9,0.75,3.3,'door')
    W((-3.2,-11.2),(3.2,-11.2),[0.14,0.86],1.15,1.4,3.5)
    W((-12,-9.5),(12,-9.5),[0.12,0.3,0.7,0.88],1.2,1.5,3.7)
    W((-12,1.2),(-12,-9.5),[0.35,0.7],1.2,1.5,3.7); W((12,-9.5),(12,1.2),[0.35,0.7],1.2,1.5,3.7)
    W((-4.5,13.5),(-4.5,1.2),[0.3,0.6,0.85],1.2,1.5,3.7); W((3.5,1.2),(3.5,13.5),[0.3,0.6,0.85],1.2,1.5,3.7)
    W((-4.5,13.5),(3.5,13.5),[0.5],1.25,0.75,3.2,'door')
    s.box(-2.4,2.4,-11.45,-11.22,4.35,5.05,mat='trim')  # HARMON 1915 inscription panel, lettering not modelled
    s.chimney(-6,-4,6.0,7.6,0.75,mat='accent'); s.chimney(6,-4,6.0,7.6,0.75,mat='accent')
    s.brackets(((-12,-10.1),(12,-10.1)),4.35,n=16)  # exposed rafters
    s.steps(((-3.2,-11.2),(3.2,-11.2)),0.5,w=2.6,top=0.7,n=4)
    s.band(-12,12,-9.5,1.2,4.1,4.4,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4/ridge 7.0 m from 1989 photo proportion; Overture height 2.3 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
