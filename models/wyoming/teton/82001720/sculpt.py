#!/usr/bin/env python3
"""Madison Museum, Madison Junction, Yellowstone National Park (82001720), NHL trailside museum.
Evidence read/seen: NPS nomination Section 7 + Photos fetched cache-first paced to shared Wyoming NPS cache 2026-12-31 (looking northeast, southwest corner). Built 1930, T-plan approx 41 ft long, former ranger-naturalist stem 13 ft wide, exhibit wing 21 ft 10 in wide, one story frame on native rubblestone (rhyolite) foundation extending approx 1/3 up wall with buttresses, large transition log to cedar-shingled wall (8-in alternating with 2-in shingles, strong horizontal pattern), upper gable ends vertical boards with diamond and fir-tree cutouts, large log brackets from masonry foundation supporting heavy log-framed cedar-shingled roof, multi-pane casements, large plate glass in exhibit area, terrace with stone slab floor, buttressed retaining walls and wood slab benches.
Match: named candidate 0749e5d3 v2 'Madison Museum' (3.2 m from NRHP point, 128.6 m2, height 3.24 m, name-sim 1.00); outline bbox 11.1x14.7 m vs documented T-plan approx 12.5 m long, model inset to documented widths. footprintProblem none (single value). Anchor = footprint ring vertex-mean, never NRHP point. No generator, no photo textures, no Mapillary, no Overpass. Stage 1-3, pending judge."""
FOOTPRINTS=[{'gersId': '0749e5d3-a558-4245-b12f-28fc448135ad', 'version': 2, 'outline': [[-110.8620786, 44.6423182], [-110.8621576, 44.6423171], [-110.8621556, 44.642255], [-110.8621986, 44.6422544], [-110.8621966, 44.642185], [-110.8620586, 44.642187], [-110.8620606, 44.6422582], [-110.8620766, 44.642258], [-110.8620786, 44.6423182]]}]
REF="82001720"; NAME='Madison Museum'
GERS="0749e5d3-a558-4245-b12f-28fc448135ad"
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.34, 0.28, 0.22, 1]; ACCENT=[0.3, 0.42, 0.48, 1]
TEXTURE="clapboard"
ANCHOR=(-110.8621229, 44.6422541)
WKB="010300000001000000090000003765b84b2cb75bc01350977b37524640ddff11972db75bc0ae145d72375246400c84ae8e2db75bc0a3586e69355246400c6a09432eb75bc026db6564355246403ceea53a2eb75bc0aa7d3a1e33524640138fd5f72bb75bc04b75012f33524640e40a39002cb75bc03e4b46843552464066e954432cb75bc014cc9882355246403765b84b2cb75bc01350977b37524640"
ANG=0; EAVE=2.95; TOTAL=4.75
NOTE='T-plan trailside museum at documented widths inside named footprint; eave 2.95 m, ridge 4.75 m estimated from photos vs ML height 3.24 m; pending judge (see README).'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def win(s,u,v,w,h0,h1,kind="rect",face="S",mat="accent"):
    if face=="S": seg=((u+w/2,v),(u-w/2,v))
    elif face=="N": seg=((u-w/2,v),(u+w/2,v))
    elif face=="E": seg=((u,v+w/2),(u,v-w/2))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)
def cross(s,u,v,h0,h1,mat="trim"):
    s.box(u-0.07,u+0.07,v-0.07,v+0.07,h0,h1,mat)
    s.box(u-0.42,u+0.42,v-0.07,v+0.07,h1-0.55,h1-0.38,mat)

# T-plan: exhibit wing south x[-5.3,5.3] y[-7.3,-0.7], stem north
# x[-2,2] y[-0.7,5.8]; terrace south.
WING=(-5.3,5.3,-7.3,-0.7); STEM=(-2.0,2.0,-0.7,5.8)
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0); s.B.c=s.T(0,-1)
    # Stage 1 massing: rubblestone foundation, cedar-shingle T-plan
    # walls, intersecting heavy gable roofs, south terrace.
    for r in (WING,STEM):
        s.prism([(r[0]-0.18,r[2]-0.18),(r[1]+0.18,r[2]-0.18),(r[1]+0.18,r[3]+0.18),(r[0]-0.18,r[3]+0.18)],0,1.05,mat="trim")
        s.prism([(r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3])],1.05,2.95,mat="wall")
    s.roof_gable(*WING,2.95,4.75,axis="u",over=0.65)
    s.roof_gable(*STEM,2.95,4.45,axis="v",over=0.6)
    s.box(-5.6,5.6,-9.3,-7.3,0,0.32,"trim")       # stone-slab terrace
    s.box(-5.6,5.6,-9.55,-9.3,0,0.75,"trim")      # retaining wall
    for u in (-4.6,-2.3,0,2.3,4.6):               # foundation buttresses S
        s.box(u-0.42,u+0.42,-7.95,-7.35,0,1.25,"trim")
    for v in (-5.5,-3.0):
        s.box(-5.95,-5.35,v-0.42,v+0.42,0,1.25,"trim")
        s.box(5.35,5.95,v-0.42,v+0.42,0,1.25,"trim")
    if stage<2: return s
    # Stage 2 openings/features: large plate glass exhibit windows,
    # multi-pane casements in stem, entrance, big log brackets from
    # foundation to roof, gable diamond/fir-tree cutout panels.
    for u in (-3.6,0,3.6): win(s,u,-7.3,2.5,1.15,2.8,"rect",face="S")
    win(s,-5.3,-4.0,2.4,1.15,2.8,"rect",face="W")
    win(s,5.3,-4.0,2.4,1.15,2.8,"rect",face="E")
    for v in (0.8,3.2):
        win(s,-2.0,v,1.05,1.35,2.75,"rect",face="W")
        win(s,2.0,v,1.05,1.35,2.75,"rect",face="E")
    win(s,0,5.8,1.15,0.35,2.6,"door",face="N")
    win(s,-3.9,-0.7,1.0,1.35,2.7,"rect",face="N")
    win(s,3.9,-0.7,1.0,1.35,2.7,"rect",face="N")
    for u in (-4.8,-2.4,0,2.4,4.8):  # log brackets, south eave
        s.box(u-0.14,u+0.14,-7.85,-7.25,1.05,2.85,"wall")
        s.box(u-0.14,u+0.14,-8.05,-7.7,2.55,2.9,"wall")
    for v in (-6.2,-4.0,-1.8):
        s.box(-5.85,-5.25,v-0.14,v+0.14,1.05,2.85,"wall")
        s.box(5.25,5.85,v-0.14,v+0.14,1.05,2.85,"wall")
    for u,face in ((-5.3,"W"),(5.3,"E")):  # gable cutout panels
        win(s,u,-4.0,0.75,3.45,4.15,"rect",face=face,mat="trim")
    win(s,0,5.8,0.7,3.3,4.0,"rect",face="N",mat="trim")
    for u in (-3.8,3.8): s.box(u-0.9,u+0.9,-8.9,-8.45,0.32,0.62,"trim")  # slab benches
    if stage<3: return s
    # Stage 3 materials: transition log band atop stone foundation,
    # alternating cedar-shingle course lines, vertical-board gable bands.
    for r in (WING,STEM):
        s.band(r[0],r[1],r[2],r[3],1.02,1.28,mat="trim",off=0.16)
        h=1.55
        while h<2.85:
            s.band(r[0],r[1],r[2],r[3],h,h+0.06,mat="trim",off=0.04); h+=0.42
        s.band(r[0],r[1],r[2],r[3],2.78,2.95,mat="trim",off=0.12)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    for st in (1,2):
        print(write_model(SPEC,build(st).B.g,HERE/"rounds",f"stage-{st}",stage=st,extras={"held":True,"heldReason":"pending-judge"}))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"heldReason":"pending-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
