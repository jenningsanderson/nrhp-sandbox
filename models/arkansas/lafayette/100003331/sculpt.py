#!/usr/bin/env python3
"""Gulf Oil Company Filling Station (100003331), 131 Main St., Stamps.
Evidence read/viewed: NPS nomination Section 7 (pp.4-6) + colour photos embedded
in Text PDF (Photos PDF is a placeholder PNG, not digitized). c.1930 one-story
white-painted brick station, flat roof with parapet, blue/white/orange Gulf
colours: southern office (central 15-light door flanked by plate glass) under a
large canopy on two brick columns with dentiled cornice + stuccoed parapet,
northern two-bay service addition (roll-up doors, 12-light upper grids) with
same cornice/parapet; SE side pair of 9/1 windows + ladies-restroom door,
rear men's-restroom door + windows, NW end two 2/2 windows. Large later metal
shed/canopy south of the office is a separate structure, NOT modelled.
MATCH: score 90.0 point-in-footprint, margin 60.2, area 362.8m2, but footprint
is MERGED: it also contains the southern metal shed (u 0.3..20.4). Modelled
building only: service u-14.8..-5.9/v-8.3..0.0, office u-5.9..0.3/v-8.3..1.4,
canopy to v6.9. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -75.3deg pointing SSE along front (front facade at +v, NE),
v depth. Heights from photo proportion (garage doors/canopy); Overture
height 3.09m is below parapet and not used. No procedural generator.
Stage 5 fix (judge 3/3/3/2/3=2.8 HELD, largest discrepancy navy tar roof):
accent desaturated to dark slate tar/blue-grey so flat roofs read tar, not
Gulf navy (blue remains only as dark base/glass/door tone; 4-material
palette has no separate tar+navy slots), orange weathered, white sectional
bay doors with 12-light upper grids, canopy parapet returns lowered,
rear/SE parapets added, wall baseColorFactor so white brick renders."""
import math, sys
from pathlib import Path
REF="100003331"; NAME="Gulf Oil Company Filling Station"; GERS="0190812c-48f0-4e17-afde-c374e239a046"
ANG=-75.3; EAVE=3.6; TOTAL=4.75
WALL=[0.95,0.94,0.90,1]; ROOF=[0.80,0.45,0.20,1]; ACCENT=[0.23,0.24,0.26,1]; TEXTURE="brick"  # ROOF=weathered Gulf orange parapet; ACCENT=dark slate tar roof/glass/blue base
ANCHOR=(-93.50018321,33.36251418)
FOOTPRINTS=[
 {'gersId': '0190812c-48f0-4e17-afde-c374e239a046', 'version': 4, 'outline': [[-93.5001991, 33.3625662], [-93.5002233, 33.3626438], [-93.5003099, 33.362625], [-93.5002138, 33.3623165], [-93.5001133, 33.3623384], [-93.5001683, 33.3625146], [-93.5001105, 33.3625272], [-93.5001275, 33.3625817], [-93.5001991, 33.3625662]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000046ff1543036057c048d1b99168ae40409f8c96a8036057c0708cae1c6bae40405d97d013056057c023dbf97e6aae40408100be80036057c08d26176360ae4040dbf236db016057c0e00acd1a61ae4040bdbfe6c1026057c048a9dfe066ae4040b87878cf016057c08af4914a67ae40402315c616026057c065d0bf1369ae404046ff1543036057c048d1b99168ae4040",-93.50018321,33.36251418)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (service north, office south, canopy NE)
    s.walls(-14.8,-5.9,-8.3,0.0,0,EAVE)
    s.walls(-5.9,0.3,-8.3,1.4,0,EAVE)
    s.box(-14.8,-5.9,-8.3,0.0,3.55,3.75,mat='accent')   # flat tar roof, service
    s.box(-5.9,0.3,-8.3,1.4,3.55,3.75,mat='accent')     # flat tar roof, office
    s.box(-5.9,0.3,1.4,6.9,3.3,3.55,mat='trim')         # canopy slab over pumps
    s.box(-5.95,-5.15,6.15,6.9,0,4.75,mat='wall')       # north brick canopy column
    s.box(-0.45,0.35,6.15,6.9,0,4.75,mat='wall')        # south brick canopy column
    # Stage 2: openings/features
    svc=((-14.8,0.0),(-5.9,0.0)); off=((-5.9,1.4),(0.3,1.4))
    # two white sectional roll-up bay doors, 12-light upper grid (stage 5)
    for t in (0.27,0.73):
        s.win(svc,t,2.8,0.1,2.9,mat='trim')
        cu=-14.8+t*8.9
        for h in (0.75,1.4,2.05):  # sectional horizontal joints
            s.box(cu-1.4,cu+1.4,0.0,0.08,h,h+0.05,mat='accent')
        for du in (-1.05,-0.35,0.35,1.05):  # 4x3=12 lights
            for hc in (2.28,2.52,2.76):
                s.box(cu+du-0.25,cu+du+0.25,0.0,0.08,hc-0.08,hc+0.08,mat='accent')
    s.win(off,0.5,1.0,0.1,2.55,'door'); s.win(off,0.18,1.7,0.7,2.6); s.win(off,0.82,1.7,0.7,2.6)
    se=((0.3,1.4),(0.3,-8.3))
    s.win(se,0.14,0.85,1.0,2.6); s.win(se,0.26,0.85,1.0,2.6)  # pair 9/1, SE side
    s.win(se,0.52,0.95,0.1,2.5,'door')                        # ladies restroom
    nw=((-14.8,-8.3),(-14.8,0.0))
    s.win(nw,0.35,0.95,1.1,2.6); s.win(nw,0.7,0.95,1.1,2.6)   # NW end 2/2 pair
    rear=((0.3,-8.3),(-14.8,-8.3))
    s.win(rear,0.07,0.95,0.1,2.5,'door')                      # men's restroom
    s.win(rear,0.3,0.95,1.1,2.6)
    for t in (0.62,0.76,0.9): s.win(rear,t,0.95,1.1,2.6)      # service rear windows
    # Stage 3: materials/refinement (orange parapets, dentiled cornice, blue base)
    s.box(-14.8,-5.9,-0.15,0.12,3.6,4.15,mat='roof')          # service front parapet
    s.box(-14.95,-14.65,-8.3,0.0,3.6,4.15,mat='roof')         # NW parapet
    s.box(-14.8,0.3,-8.45,-8.15,3.6,4.15,mat='roof')          # rear parapet (stage 5)
    s.box(0.15,0.45,-8.3,1.4,3.6,4.15,mat='roof')             # SE parapet (stage 5)
    s.box(-5.9,0.3,6.55,6.9,3.55,4.30,mat='roof')             # canopy front parapet, lowered
    s.box(-5.9,-5.6,1.4,6.9,3.55,4.05,mat='roof'); s.box(0.0,0.3,1.4,6.9,3.55,4.05,mat='roof')  # returns lowered
    s.box(-5.95,0.35,6.6,6.98,3.12,3.32,mat='trim')           # dentiled cornice (band)
    s.box(-14.85,-5.85,-0.08,0.18,3.32,3.52,mat='trim')       # service cornice
    s.box(-6.05,-5.05,6.05,7.0,4.55,4.75,mat='roof'); s.box(-0.55,0.45,6.05,7.0,4.55,4.75,mat='roof')
    s.band(-14.8,0.3,-8.3,1.4,0.0,0.42,mat='accent',off=0.05) # blue painted base
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/parapet-canopy total 4.75m from photo proportion; no measured heights in nomination.",photo_credit="NRHP nomination Text PDF photos (2018)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
