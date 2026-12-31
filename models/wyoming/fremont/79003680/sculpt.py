#!/usr/bin/env python3
"""Welty's General Store, 220 Ramshorn St., Dubois (79003680) -- stage-5 fix.
Evidence read/seen: NPS nomination Section 7 + Photos (1898/1916/1922/1925
exhibits, 1967 Loretta Smith due-south facade, 1979 interiors), fetched to
shared Wyoming NPS cache 2026-12-30, contact sheets viewed. Log store:
1897 Hays-Yeomans centre room N-S flanked by lean-to wings, 1889 42x18 ft
store rebuilt 1898 as rear addition, 1915 street-level front, 1922 longer log
storefront with projecting log roof beams and full-length log portico,
central indented double door with flanking display windows, wings enlarged
1949-early1950s. 1967 photo: very wide low log front, central north gable,
broad sloped wing roofs, full-length portico.
Match: Overture 2026-12-16.0 exact-name footprint, point-in-footprint, but
1260 m2 / 46.7x46.3 m merged-oversize: north block (40x23 m) is the enlarged
store, south-western lobe takes in rear addition and other merged fabric.
Modelled inside it at those roots; footprint_problem too-big. Adjacent named
Amoretti/Welty bank footprint east and unnamed block west (possible later gas
station) not modelled: identity/contributing status not defensible here.
Local u east, v north (front = +v); origin = footprint ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generic generator, no
photo textures, no Mapillary. Stage-3 judge HELD 2.6. Stage 5: rear addition shrunk to documented
42x18 ft (12.8x5.5 m) with sod-toned roof, rest of SW merged lobe left
unfilled; central gable steepened/raised to 1979 photo proportions;
central double door + flanking display recessed 1.6 m behind wing fronts
(indented entry, log piers/returns); stone texture replaced by horizontal
log coursing (clapboard line texture, the shared plain_texture log-course
reading); invented chimneys and all sign boards removed; portico columns
and projecting beam ends thickened. Gas station: second contributing
building stays UNMODELLED and flagged -- Section 7 gives only 'immediate
west' + Exhibit 4, no dimensions/form, and the unnamed 6.7x13.2 m block
west in the match set cannot be defensibly identified as it, so modelling
it would invent identity; complex is 1-of-2 contributing, footprint
too-big, anchor unverified. Status HELD, stage-5 PENDING-REJUDGE."""
FOOTPRINTS=[{'gersId': 'f6adc15e-fa54-437b-a77a-f7450159fdf1', 'version': 2, 'outline': [[-109.6335051, 43.5335019], [-109.6335026, 43.5336049], [-109.6340033, 43.5336073], [-109.6340007, 43.5333982], [-109.6340811, 43.533233], [-109.6338826, 43.5331882], [-109.6337941, 43.533373], [-109.6337271, 43.5333593], [-109.6336788, 43.5334255], [-109.6335715, 43.5334216], [-109.6335051, 43.5335019]]}]
import math, sys
from pathlib import Path
REF="79003680"; NAME="Welty's General Store"
GERS="f6adc15e-fa54-437b-a77a-f7450159fdf1"
ANG=0; EAVE=3.8; TOTAL=10.8
WALL=[0.36,0.27,0.19,1]; ROOF=[0.30,0.27,0.24,1]; ACCENT=[0.16,0.20,0.24,1]; TEXTURE="clapboard"  # horizontal log coursing, NOT stone
ANCHOR=(-109.6337747, 43.5334113)
WKB='0103000000010000000b0000005996f9588b685bc04b6d4eca49c44540953b7d4e8b685bc0203e552a4dc4454097c3938293685bc01434773e4dc445400809ac7793685bc0655f686446c44540c0e0e4c894685bc0f1129cfa40c445403920538891685bc07acecc823fc4454075f9201590685bc0e2c8039145c44540b1451cfc8e685bc03c42171e45c44540c98a86318e685bc01dad6a4947c445405f0b7a6f8c685bc0707db32847c445405996f9588b685bc04b6d4eca49c44540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# footprint uv: north front v~21.5, main block u-18.4..22.0 v-1.4..21.7,
# merged south-west lobe to u-24.7, v-24.7. Store modelled within north block.

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Enlarged east/west wings + full-length log portico (north block root).
    s.walls(-18.0,-5.5,-0.5,18.0,0,3.6)                 # west wing
    s.walls(5.5,21.5,-0.5,18.0,0,3.6)                   # east wing
    s.roof_gable(-18.0,-5.5,-0.5,18.0,3.6,6.4,axis="u",over=0.55)
    s.roof_gable(5.5,21.5,-0.5,18.0,3.6,6.4,axis="u",over=0.55)
    # Central section: front wall recessed to v=16.4 (indented entry),
    # log piers at the wing front line v=18.0 flanking the recess.
    s.walls(-5.5,5.5,-3.5,16.4,0,3.9)
    s.walls(-5.5,-3.2,16.4,18.0,0,3.9)                  # west entry pier/return
    s.walls(3.2,5.5,16.4,18.0,0,3.9)                    # east entry pier/return
    # Steep tall central gable (1979 photos): eave 3.9, ridge 10.8, ~51 deg.
    s.roof_gable(-5.5,5.5,-3.5,18.6,3.9,TOTAL,axis="v",over=0.55)
    s.box(-18.2,21.7,18.0,21.5,0,0.28,"trim")            # portico deck
    s.roof_shed_v(-18.2,21.7,17.8,21.7,4.15,3.55,over=0.25)  # portico roof
    # 1889 rear addition at DOCUMENTED 42x18 ft = 12.8x5.5 m only,
    # adjoining the rear; rest of SW merged lobe honestly unfilled.
    # Sod/dirt roof distinguished in wall-brown against dark wing roofs.
    s.walls(-16.5,-3.7,-9.0,-3.5,0,3.0)
    s.roof_gable(-16.5,-3.7,-9.0,-3.5,3.0,4.6,axis="u",over=0.45,mat="wall")
    # Openings: wing display windows, recessed indented double door with
    # flanking display windows on the v=16.4 wall, gable window.
    front_w=((-18.0,18.0),(-5.5,18.0)); front_e=((5.5,18.0),(21.5,18.0))
    for t in (0.14,0.38,0.62,0.86):
        s.win(front_w,t,2.3,0.65,3.15,"rect")
        s.win(front_e,t,2.3,0.65,3.15,"rect")
    s.win(((-3.2,16.4),(3.2,16.4)),0.5,1.9,0.2,2.9,"door")   # indented door
    for t in (0.14,0.86):
        s.win(((-3.2,16.4),(3.2,16.4)),t,1.5,0.65,2.95,"rect")
    s.win(((-5.5,18.6),(5.5,18.6)),0.5,1.2,6.2,8.3,"rect")  # gable window
    for u in range(-17,22,4):                                    # portico columns
        s.column(u,21.25,0.28,3.55,r=0.24,mat="wall")
    for v in (3.0,8.0,13.0):
        s.win(((-18.0,v+2),(-18.0,v-2)),0.5,1.1,1.0,2.9,"rect")
        s.win(((21.5,v-2),(21.5,v+2)),0.5,1.1,1.0,2.9,"rect")
    for u in (-15.0,-9.0,9.0,15.0):
        s.win(((u+2,-0.5),(u-2,-0.5)),0.5,1.1,1.0,2.9,"rect")
    for u in (-14.0,-10.0,-6.0):                                 # rear addition
        s.win(((u+1.5,-9.0),(u-1.5,-9.0)),0.5,1.0,1.0,2.5,"rect")
    s.win(((-16.5,-6.25),(-16.5,-8.25)),0.5,1.0,0.2,2.5,"door")
    # Projecting log roof beams: heavy ends through the portico roof.
    for u in range(-17,22,4):
        s.box(u-0.17,u+0.17,17.4,22.35,3.55,3.95,"wall")
    # Saddle-notch log-end stacks, alternating protrusion, at log corners.
    for (u,v) in [(-18.0,18.0),(21.5,18.0),(-5.5,18.0),(5.5,18.0),
                  (-16.5,-9.0),(-3.7,-9.0)]:
        for i,h in enumerate((0.35,0.85,1.35,1.85,2.35,2.85)):
            d=0.30 if i%2==0 else 0.22
            s.box(u-d,u+d,v-d,v+d,h,h+0.30,"wall")
    s.band(-18.0,21.5,-0.5,18.0,3.38,3.62,mat="trim",off=0.07)
    # NO chimneys, NO sign boards: removed as unevidenced (stage-3 judge).
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated from 1922/1925/1967 nomination photos; central gable tallest, wings/portico lower; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,
        extras={"held":True,"heldReason":"1-of-2 contributing (gas station unmodelled, identity not defensible); too-big merged footprint; stage-5 pending-rejudge"}))
