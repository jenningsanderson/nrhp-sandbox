#!/usr/bin/env python3
"""House at 222 West Ninth St. (02000743), 222 W. Ninth St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Bungalow/Craftsman wood-frame stucco house, little over 1000sqft, front street-facing gable echoed by smaller porch gable, porch on concrete slab with tapered/battered piers and carved wood posts, 1/1 double-hung wood windows, entry slightly offset, eave brackets/rafter tails, decorative attic vents. Photo: wide front gable, inset porch, metal roof.
MATCH: score 32.0, dist 8.0m, area 148.2m2 incl porch; margin 14.7. Rectangle 16.2 deep x 9.2 wide on footprint axes; porch modelled within front 2.5m of footprint, main wall recessed behind it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.6deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000743"; NAME="House at 222 West Ninth St."; GERS="905af4e0-cfb4-4e40-9684-a684e1e10830"
ANG=89.6; EAVE=3.4; TOTAL=5.8
WALL=[0.89, 0.84, 0.74]; ROOF=[0.55, 0.58, 0.56]; ACCENT=[0.16, 0.18, 0.2]; TEXTURE="stucco"
ANCHOR=(-111.7558149,32.88187277)
FOOTPRINTS=[{'gersId': '905af4e0-cfb4-4e40-9684-a684e1e10830', 'version': 1, 'outline': [[-111.7557655, 32.881946], [-111.7558631, 32.8819465], [-111.7558643, 32.8817996], [-111.7557667, 32.881799], [-111.7557655, 32.881946]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007c7c42765ef05bc0446b459be370404034b09f0f60f05bc02c29779fe3704040b12da81460f05bc01dd02dcfde704040f9f94a7b5ef05bc0a05225cade7040407c7c42765ef05bc0446b459be3704040",-111.7558149,32.88187277)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    rect(-8.1,5.6,-4.6,4.6,3.4)
    s.roof_gable(-8.1,5.6,-4.6,4.6,3.4,5.8,axis='u',over=0.4)
#STAGE2
    F=((5.6,-4.6),(5.6,4.6)); Lf=((-8.1,-4.6),(5.6,-4.6)); Rt=((5.6,4.6),(-8.1,4.6))
    s.win(F,0.42,1.1,0.2,2.5,'door'); s.win(F,0.16,1.2,1.0,2.5); s.win(F,0.72,1.2,1.0,2.5)
    s.win(F,0.5,0.6,4.3,4.9,'disc')  # attic vent in modelled front gable
    for t in (0.3,0.6,0.85): s.win(Lf,t,1.1,1.0,2.5); s.win(Rt,t,1.1,1.0,2.5)
#STAGE3
    s.box(5.6,8.1,-3.2,3.2,0,0.35,mat='trim')  # porch slab, attached within footprint
    s.roof_gable(5.6,8.1,-3.2,3.2,3.0,4.4,axis='u',over=0.3)  # porch gable echoing main
    for v in (-2.9,2.9):
        s.box(7.55,8.15,v-0.32,v+0.32,0.35,1.25,mat='wall')  # battered pier
        s.column(7.85,v,1.25,3.0,0.13)
    s.brackets(((8.1,-4.6),(8.1,4.6)),3.35,n=8)
    s.steps(((8.1,-3.2),(8.1,3.2)),0.42,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
