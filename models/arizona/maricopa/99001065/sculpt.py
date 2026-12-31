#!/usr/bin/env python3
"""Ellis, George, House (99001065), 105 Cattle Track, Scottsdale.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Main Ellis house (Building 1): one-story redwood home, zoned plan, bedroom zone north separated from kitchen/living south by central roofed screened breezeway, two broad roomblocks connected by slender breezeway strap (saddlebags), low-pitched roof wide eave overhangs, glazing shaped to gable ends, strings of horizontally sliding wood windows, four corner/cantilevered fireplaces (two south block, one breezeway, one north block), low ceilings. Photos 1-4 viewed (porch/adobe secondary building also shown).
MATCH: Chosen point-in-footprint candidate score 90.0, dist 0.0m, area 480.0m2, height 3.37m, margin 65 over next. Footprint is merged/oversize for the main house alone (compound buildings merged); identity_held and model shrunk to documented saddlebag roomblocks+breezeway inside footprint bbox. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east, v north (footprint axes ~0deg), ranges inside footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001065"; NAME="Ellis, George, House"; GERS="fd7b42b7-ed42-45b7-a1ac-ccca12a5ec8a"
ANG=0.0; EAVE=2.5; TOTAL=3.9
WALL=[0.48, 0.3, 0.2, 1]; ROOF=[0.34, 0.27, 0.21, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="clapboard"
ANCHOR=(-111.91660365,33.52540083333333)
FOOTPRINTS=[
 {'gersId': 'fd7b42b7-ed42-45b7-a1ac-ccca12a5ec8a', 'version': 2, 'outline': [[-111.9165623, 33.5255946], [-111.9167148, 33.5255952], [-111.9167159, 33.5254067], [-111.9166786, 33.5254066], [-111.9166795, 33.5252615], [-111.916611, 33.5252612], [-111.9166109, 33.5252765], [-111.9164801, 33.5252759], [-111.9164798, 33.5253274], [-111.9165747, 33.5253278], [-111.9165735, 33.5255383], [-111.9165627, 33.5255383], [-111.9165623, 33.5255946]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
PANEL=[True,1.6]; install_panelization(Builder,PANEL)
PTS=footprint_from_wkb("0103000000010000000d000000c7cfebf4a8fa5bc023fa10af46c3404096708d74abfa5bc0a07719b446c34040498e2a79abfa5bc0b5ccd88640c340405bfcb7dcaafa5bc0200d028640c34040795a7ee0aafa5bc0882cd2c43bc34040d9092fc1a9fa5bc0caed4dc23bc340400eaac3c0a9fa5bc0bd6da6423cc34040d43b269ca7fa5bc040f09d3d3cc34040751ce49aa7fa5bc0ab58a1ed3dc34040d335ee28a9fa5bc0fe56fcf03dc3404056b8e523a9fa5bc0d1a5c9d644c34040f14e99f6a8fa5bc0d1a5c9d644c34040c7cfebf4a8fa5bc023fa10af46c34040",-111.91660365,33.52540083333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,w,h0,h1,kind="rect"):
        for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
    # Massing: two broad one-story roomblocks joined by slender open breezeway strap
    s.walls(-9.5,0.5,6.0,20.5,0,2.5)
    s.walls(-6.5,2.3,-12.5,-2.0,0,2.5)
    s.roof_gable(-9.5,0.5,6.0,20.5,2.5,3.65,axis='v',over=0.45)  # north bedroom block, low wide eave
    s.roof_gable(-6.5,2.3,-12.5,-2.0,2.5,3.8,axis='v',over=0.45)  # south living/kitchen block
    # Central roofed SCREENED breezeway strap joining the saddlebag blocks
    s.walls(-6.5,-1.0,-2.0,6.0,0.14,2.32,mat='accent',sides="EW")  # dark screen planes
    for u in (-6.52,-0.98):
        for v in (-2.0,0.0,2.0,4.0,6.0): s.box(u-0.07,u+0.07,v-0.07,v+0.07,0.1,2.4,mat='trim')
        s.box(u-0.06,u+0.06,-2.0,6.0,2.28,2.42,mat='trim')  # screen head rail
        s.box(u-0.06,u+0.06,-2.0,6.0,0.14,0.3,mat='trim')    # screen sill rail
    s.roof_gable(-6.5,-1.0,-2.0,6.0,2.42,3.05,axis='v',over=0.45)  # breezeway roof over screen
    for v in (-1.6,0.4,2.4,4.4):  # pergola slats over breezeway entry end (photo 2)
        s.box(-6.9,-0.6,v,v+0.14,3.02,3.12,mat='trim')
    s.box(-6.5,-1.0,-2.0,6.0,0,0.14,mat='trim')  # breezeway deck
    # Openings: strings of horizontal sliding windows, gable-end glazing
    row(((-9.5,20.5),(-9.5,6.0)),9,0.82,1.3,2.08)  # horizontal sliding-window strings
    row(((0.5,6.0),(0.5,20.5)),9,0.82,1.3,2.08)
    row(((-6.5,-2.0),(-6.5,-12.5)),7,0.82,1.3,2.08)
    row(((2.3,-12.5),(2.3,-2.0)),7,0.82,1.3,2.08)
    row(((-9.5,20.5),(0.5,20.5)),5,0.85,0.7,2.72)  # glazing shaped to gable ends
    row(((2.3,-12.5),(-6.5,-12.5)),5,0.85,0.7,2.8)
    s.win(((-6.5,-12.5),(2.3,-12.5)),0.5,1.0,0.1,2.2,'door')
    s.win(((-9.5,20.5),(0.5,20.5)),0.5,1.0,0.1,2.2,'door')
    # Refinement: four documented fireplaces/chimneys, porch rail at breezeway
    s.chimney(-8.6,18.5,2.2,3.9,0.8); s.chimney(-3.75,2.0,2.4,3.85,0.75)
    s.chimney(-5.6,-11.0,2.2,3.9,0.8); s.chimney(1.4,-4.0,2.2,3.9,0.8)
    s.rail(((-6.45,-1.8),(-6.45,5.8)),0.14,0.95,n=9)
    s.rail(((-1.05,-1.8),(-1.05,5.8)),0.14,0.95,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.5m/total 3.9m from nomination form, photo proportion and Overture height 3.3736422061920166.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
