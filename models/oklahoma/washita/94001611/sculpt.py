#!/usr/bin/env python3
"""Canute Service Station (94001611), Jct. of Main St. and US 66, SW corner, Canute.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. One-story Pueblo Deco service station, three asymmetrical bays: east canopied bay + center bay crowned by pair of triangular parapets (service station), west long gabled roadhouse/dance-hall section with stucco false front; stucco walls, continuous belt course, castellations alternating triangular pediments with tile coping at corners/canopy, tiled diamonds, red clay roof tiles; east elevation garage door + oversized door; center paired aluminium/glass windows + paneled door; false-front centered door flanked display windows, transom covered; gabled tin roof behind false front; recent metal addition SW. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, margin 61.6; 24.8x24.4m L footprint = north building band + east canopy leg + west gabled leg, modelled in those parts. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001611"; NAME='Canute Service Station'; GERS="f7445301-3da8-49ae-ae6b-d9f40193a227"
ANG=0; EAVE=4.3; TOTAL=6.3
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.55, 0.3, 0.22, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-99.28071540,35.42168615)
FOOTPRINTS=[
 {'gersId': 'f7445301-3da8-49ae-ae6b-d9f40193a227', 'version': 4, 'outline': [[-99.2806687, 35.4216577], [-99.2805736, 35.4216578], [-99.2805736, 35.4217889], [-99.2808472, 35.4217889], [-99.2808472, 35.4215681], [-99.2807721, 35.4215681], [-99.2807721, 35.4217298], [-99.2806687, 35.4217299], [-99.2806687, 35.4216577]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b2e0d979f6d158c0a4cd27e1f8b54140be07f9eaf4d158c0398dfee1f8b54140be07f9eaf4d158c06da8bd2dfdb5414015cb8866f9d158c06da8bd2dfdb5414015cb8866f9d158c0b84489f1f5b5414045c88a2bf8d158c0b84489f1f5b5414045c88a2bf8d158c0d35ff93dfbb54140b2e0d979f6d158c0681fd03efbb54140b2e0d979f6d158c0a4cd27e1f8b54140",-99.28071540,35.42168615)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-12,12.9,4.8,11.4,0,4.3); s.box(-12.2,13.1,4.6,11.6,4.3,4.55,mat='roof')
    s.walls(-12,-5.1,-13,4.8,0,3.6); s.roof_gable(-12,-5.1,-13,4.8,3.6,5.3,axis='v',over=0.3,mat='roof')  # stage5: red-tile gable, not dark box
    s.box(4.2,12.9,-3.1,4.8,3.75,4.05,mat='trim')
    # openings/features
    for u,w,h0,h1 in ((-8.0,1.3,0.2,3.0),(-10.75,2.2,1.0,3.0),(-5.3,2.2,1.0,3.0),(-0.8,2.0,1.1,3.1),(2.45,2.0,1.1,3.1),(4.95,1.2,0.2,3.0),(9.15,3.2,0.15,3.2)):  # stage5: storefront/garage/doors as proud panels on re-entrant front (win() flips here)
        s.box(u-w/2-0.09,u+w/2+0.09,4.58,4.82,h0-0.06,h1+0.06,mat='trim'); s.box(u-w/2,u+w/2,4.5,4.8,h0,h1,mat='accent')
    s.win(((12.9,-3.1),(12.9,11.4)),0.35,3.0,0.15,3.2,'door'); s.win(((12.9,-3.1),(12.9,11.4)),0.62,1.3,0.2,3.0,'door')
    for t in (0.25,0.55,0.85): s.win(((-12,4.8),(-12,-13)),t,1.15,1.15,2.85)
    s.win(((-5.1,-13),(-12,-13)),0.5,1.35,0.2,3.05,'door')  # false-front door
    for t in (0.18,0.82): s.win(((-5.1,-13),(-12,-13)),t,1.9,0.9,2.95)  # display windows
    s.box(-12.25,-4.85,-13.3,-12.95,3.55,4.55,mat='wall')  # stucco false front
    # materials/refinement
    s.band(-12,12.9,4.8,11.4,3.25,3.55,mat='trim',off=0.09)
    for u in (-11.4,-6.2,-1.0,3.4,8.2,12.5):  # stage5: triangular pediments with tile coping along front
        s.roof_gable(u-1.15,u+1.15,4.25,5.05,5.3,6.15,axis='v',over=0.08,mat='roof',gable='wall')
        s.box(u-0.16,u+0.16,4.35,4.95,6.05,6.3,mat='roof')
    for u in (-8.8,-3.6,1.2,5.8,10.4): s.box(u-0.42,u+0.42,4.42,4.88,4.55,5.45,mat='wall')  # castellations between pediments
    for t in (0.14,0.3,0.46,0.62,0.78,0.92):  # tiled diamonds on front elevation
        s.B.poly(s.T(12.9,4.55),s.T(-12,4.55),t,0.85,[(-0.5,3.95),(0,4.42),(0.5,3.95),(0,3.48)],'roof',0.1)
    for u,v in ((4.6,-2.7),(12.5,-2.7),(12.5,4.4),(8.5,-2.7)): s.column(u,v,0,3.75,0.24,mat='accent')
    s.box(4.0,13.1,-3.35,-2.9,4.05,4.6,mat='wall'); s.box(12.65,13.1,-3.1,4.8,4.05,4.6,mat='wall')
    for u in (5.2,8.5,11.8):  # canopy castellations + diamonds, canopy elevation no longer blank
        s.roof_gable(u-0.95,u+0.95,-3.55,-2.85,4.6,5.3,axis='v',over=0.06,mat='roof',gable='wall')
        s.B.poly(s.T(13.1,-3.12),s.T(4.0,-3.12),(u-4.0)/9.1,0.7,[(-0.5,4.32),(0,4.72),(0.5,4.32),(0,3.92)],'roof',0.1)
    s.box(-12.2,-4.9,4.35,4.85,4.55,5.35,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 5.6m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
