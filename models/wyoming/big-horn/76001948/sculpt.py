#!/usr/bin/env python3
"""Evidence: nomination description + Photo 1 (north face) viewed. Plain
one-storey rectangular masonry/frame building 30.5 ft wide x 80 ft deep,
faces north on W C St, common wall east; north face beige face brick, two
sets of plate-glass windows each divided into four square panes, above
them (plain trim between) a linear panel of ten rectangular windows, above
that painted sign 'Basin Republican-Rustler Printing'; brick/wood trim
weathered. Match: named Overture footprint d47a2f9c accepted over
point-in merged 661 m2 block west. u east, v north; front v=14.1.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 (judge fix): facade heights reallocated to Photo 1 - tall dark two-line
painted sign panel above ten-light transom, coping only above; plate-glass
sets narrowed clear of door with wood separators/panelled bulkheads, four
square panes each; east common-wall parapet return; roof toned/inset.
Footprint front 7.9 m vs nomination 30.5 ft (9.3 m) retained (Overture root),
flagged - not widened beyond footprint."""
FOOTPRINTS=[
 {'gersId': 'd47a2f9c-b850-4d5a-b22d-27a362f0519b', 'version': 2, 'outline': [[-108.0396446, 44.3809798], [-108.0397439, 44.3809801], [-108.0397417, 44.3808691], [-108.0397449, 44.3807439], [-108.0396455, 44.3807437], [-108.0396453, 44.3807986], [-108.0396446, 44.3809798]]},
]
import math, sys
from pathlib import Path

REF = "76001948"; NAME = "Basin Republican-Rustler Printing Building"
GERS = "d47a2f9c-b850-4d5a-b22d-27a362f0519b"
ANG = 0; EAVE = 5.3; TOTAL = 5.5
WALL = [0.74, 0.66, 0.52, 1]; ROOF = [0.48, 0.45, 0.42, 1]  # toned roof behind parapet
ACCENT = [0.15, 0.17, 0.19, 1]; TEXTURE = "brick"
ANCHOR = (-108.03969432, 44.38085253)
WKB = "01030000000100000007000000a21d818989025bc0e3b732f2c3304640cbadff298b025bc0a2f6b6f4c33046406572c5208b025bc04a479451c0304640b36b312e8b025bc064535337bc304640c07b478d89025bc03ad4a535bc3046402bbc708c89025bc069ae2e02be304640a21d818989025bc0e3b732f2c3304640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # one-storey block; roof slab inset below parapet, east step = shared wall
    s.prism([(-3.9,14.1),(4.0,14.1),(3.9,-6.0),(3.9,-12.0),(-4.0,-12.0),(-3.8,1.8)],0,4.95,mat="wall",cap="roof")
    # parapet all round (east = common-wall return) + coping
    s.band(-4.0,4.0,-12.0,14.1,4.95,EAVE,"wall",0.05)
    s.band(-4.0,4.0,-12.0,14.1,EAVE,TOTAL,"trim",0.10)
    s.seg((4.0,14.1),(3.9,-6.0),0,EAVE,"wall",0.03)   # east common-wall face

    front=((4.0,14.1),(-3.9,14.1))      # north face
    def t_of(coord): return (coord-4.0)/(-7.9)
    # two plate-glass sets clear of central door: wood framing, separators,
    # panelled bulkheads below, four square panes (2x2 muntins) each
    for cu in (-1.95,1.95):
        s.win(front,t_of(cu),2.4,0.62,2.72)
        s.box(cu-0.05,cu+0.05,14.02,14.3,0.62,2.72,"trim")       # vertical muntin
        s.box(cu-1.2,cu+1.2,14.02,14.3,1.62,1.72,"trim")         # horizontal muntin
        s.seg((cu-1.25,14.1),(cu+1.25,14.1),0,0.62,"trim",0.09)  # bulkhead
        for d in (-0.8,0,0.8):
            s.box(cu+d-0.3,cu+d+0.3,14.16,14.3,0.12,0.5,"wall")  # bulkhead panels
        s.box(cu-1.32,cu-1.2,14.0,14.3,0,2.85,"trim")            # wood framing
        s.box(cu+1.2,cu+1.32,14.0,14.3,0,2.85,"trim")
    s.box(-0.68,-0.56,14.0,14.32,0,2.85,"trim")   # wood separators by door
    s.box(0.56,0.68,14.0,14.32,0,2.85,"trim")
    s.win(front,0.5,1.0,0,2.72,"door")            # entry, clear of both sets
    # plain trim course between plate glass and transom (nomination)
    s.seg((4.0,14.1),(-3.9,14.1),2.85,3.08,"trim",0.09)
    # linear panel of ten rectangular windows
    s.seg((4.0,14.1),(-3.9,14.1),3.08,3.82,"trim",0.05)
    for i in range(10):
        s.win(front,0.075+i*0.0945,0.55,3.18,3.72)
    # tall dark painted sign panel, two rows of lettering relief (Photo 1:
    # upper quarter of face), coping only above it
    s.seg((4.0,14.1),(-3.9,14.1),3.92,5.28,"accent",0.07)
    for i in range(17):                            # BASIN REPUBLICAN-RUSTLER row
        u=-3.55+i*0.44
        s.box(u-0.14,u+0.14,14.18,14.34,4.72,5.12,"trim")
    for i in range(8):                             # PRINTING row, centred
        u=-1.55+i*0.44
        s.box(u-0.14,u+0.14,14.18,14.34,4.08,4.48,"trim")
    s.seg((4.0,14.1),(-3.9,14.1),3.82,3.92,"trim",0.09)
    s.band(-4.0,4.0,-12.0,14.1,0,0.4,"trim",0.05)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "One-storey facade to coping 5.5 m: bulkhead/plate glass to 2.72 m, ten-light transom 3.18-3.72 m, dark sign panel 3.92-5.28 m (Photo 1 proportions; no Overture height).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage 3 HELD (mean 2.9); stage 5 judge-fix candidate pending re-judge; footprint front 7.9 m vs nomination 9.3 m, anchor unverified"}))
