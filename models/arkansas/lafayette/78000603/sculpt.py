#!/usr/bin/env python3
"""King-Whatley Building (78000603), 2nd and Maple Sts., Lewisville.
Evidence read/viewed: NPS nomination description (1977) + B/W photos 1-3
embedded in Text PDF (Photos PDF is a placeholder PNG, not digitized):
south+east elevations from SE, south elevation, north+west elevations.
c.1902 single-story native red-brick bank/law-office building, approx
25x75 ft (7.6x22.9m), NW corner of Second (E-W) and Maple (N-S), facing
south; unique curved metal canopy across the two front (south+east) sides,
walls extending several feet above flat (originally metal) roof, brick
pilasters at intervals capped with concrete, main corner double-door
entrance, large beveled-glass storefront windows (2 on east, 2 + narrower
bays on south), stepped/peaked parapet at the SE corner, small high windows
on north wall, west end two windows + later rear door.
MATCH (identity_held): chosen northern candidate score 35.9/dist 4.1m/
409.4m2 is an L-shaped MERGED footprint; its southern strip is the King
building row. Southern candidate (score 37.7, 26.2x14.5m rectangle) is
explicitly REJECTED: it lies south of the NRHP point/across 2nd St (would
be SW corner, contradicting NW corner) and is far deeper than 25 ft.
Modelled King portion only, trimmed to documented size from the SE corner:
u-10.86..12.0 (22.86m=75ft) x v-6.5..1.1 (7.6m=25ft), canopy to
v-8.6/u13.5 within footprint (strip extends to u-16.2); merged
northern/western neighbour mass not modelled. Identity remains held:
west trim is inferred from documented length, not a footprint edge.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -4.4deg east along south front, v north. Heights from photo
proportion. No procedural generator; explicit dimensions from evidence.
Stage 5 fix (judge 3/4/3/3/2=3.0 HELD): west end extended 21.4->22.86m
to documented 75ft, peaked (pyramidal) SE pediment replacing steps,
recessed parapet panels between full-height pilasters replacing pale
band, thinner stepped-curved canopy, wall baseColorFactor (red brick)."""
import math, sys
from pathlib import Path
REF="78000603"; NAME="King-Whatley Building"; GERS="c44ea7dc-0e18-4b45-932b-1c75961b98e1"
ANG=-4.4; EAVE=5.4; TOTAL=6.45
WALL=[0.55,0.29,0.21,1]; ROOF=[0.32,0.30,0.29,1]; ACCENT=[0.12,0.14,0.16,1]; TEXTURE="brick"
ANCHOR=(-93.57738082,33.35662050)
FOOTPRINTS=[
 {'gersId': 'c44ea7dc-0e18-4b45-932b-1c75961b98e1', 'version': 1, 'outline': [[-93.5775616, 33.356554], [-93.5772429, 33.3565336], [-93.5772349, 33.3566209], [-93.5773513, 33.3566284], [-93.577346, 33.3566866], [-93.5775482, 33.3566995], [-93.5775616, 33.356554]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003adbedc4f66457c006a1bc8fa3ad40404956348cf16457c06bf69be4a2ad40400767a66af16457c0f948efc0a5ad404066f3dd52f36457c09369d9ffa5ad40407e1ea33cf36457c0f2f510e8a7ad404046b7b98cf66457c0f17f4754a8ad40403adbedc4f66457c006a1bc8fa3ad4040",-93.57738082,33.35662050)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (King strip of merged footprint only)
    s.walls(-10.86,12.0,-6.5,1.1,0,EAVE)
    s.box(-10.66,11.8,-6.3,0.9,4.55,4.72,mat='roof')     # flat roof behind parapet
    # curved metal canopy as thin stepped curve (stage 5), south + east
    s.box(-10.86,13.5,-8.0,-6.5,3.34,3.44,mat='accent')
    s.box(-10.86,13.5,-8.6,-8.0,3.18,3.30,mat='accent')
    s.box(12.0,12.9,-6.5,1.1,3.34,3.44,mat='accent')
    s.box(12.9,13.5,-6.5,1.1,3.18,3.30,mat='accent')
    # Stage 2: openings/features
    south=((-10.86,-6.5),(12.0,-6.5)); east=((12.0,-6.5),(12.0,1.1))
    s.win(south,0.94,1.5,0.1,3.0,'door')                  # main corner double door
    s.win(south,0.82,2.0,0.6,3.05); s.win(south,0.69,2.0,0.6,3.05)  # large storefronts
    for t in (0.53,0.40,0.27,0.14,0.05): s.win(south,t,1.1,0.8,3.0) # narrower south bays
    s.win(east,0.27,1.9,0.6,3.05); s.win(east,0.68,1.9,0.6,3.05)    # east storefronts
    north=((12.0,1.1),(-10.86,1.1))
    for t in (0.2,0.4,0.6,0.8): s.win(north,t,0.9,2.2,3.4)          # small high north windows
    west=((-10.86,1.1),(-10.86,-6.5))
    s.win(west,0.25,1.0,1.0,3.0); s.win(west,0.78,1.0,1.0,3.0)
    s.win(west,0.52,1.0,0.1,2.6,'door')                   # later rear-end door
    # Stage 3/5: full-height pilasters between bays, concrete caps,
    # recessed parapet panels, peaked corner pediment (stage 5)
    south_pil=(-10.6,-8.8,-6.18,-3.2,-0.23,3.09,6.4,9.43,11.7)
    for u in south_pil:
        s.box(u-0.32,u+0.32,-6.82,-6.42,0,5.68,mat='wall')
        s.box(u-0.42,u+0.42,-6.9,-6.36,5.68,5.86,mat='trim')   # concrete cap
    for a,b in zip(south_pil,south_pil[1:]):  # recessed parapet panel
        s.box(a+0.48,b-0.48,-6.56,-6.48,4.55,5.30,mat='roof')
    east_pil=(-2.89,0.75)  # SE corner pier is south pilaster at u11.7
    for v in east_pil:
        s.box(11.92,12.32,v-0.32,v+0.32,0,5.68,mat='wall')
        s.box(11.86,12.4,v-0.42,v+0.42,5.68,5.86,mat='trim')
    for a,b in ((-6.5,-2.89),(-2.89,0.75)):
        s.box(11.98,12.07,a+0.48,b-0.48,4.55,5.30,mat='roof')
    s.box(10.65,12.25,-6.85,-6.35,5.4,5.9,mat='wall')     # pediment base, south
    s.box(11.85,12.35,-6.5,-5.15,5.4,5.9,mat='wall')      # pediment base, east return
    s.pyramid(11.45,-6.0,0.8,0.85,5.9,6.45,mat='wall')    # peaked SE pediment
    s.box(-10.86,13.5,-8.72,-8.58,3.02,3.20,mat='accent') # canopy front edge (curve)
    s.box(13.38,13.52,-8.6,1.1,3.02,3.20,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Parapet eave 5.4m/total 6.45m at corner pediment, from photo proportion; nomination gives plan 25x75ft only.",photo_credit="NRHP nomination Text PDF photos 1-3 (1977)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
