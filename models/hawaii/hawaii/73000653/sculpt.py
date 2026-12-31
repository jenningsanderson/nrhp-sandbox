#!/usr/bin/env python3
"""Hulihee Palace (73000653), Alii Dr, Kailua-Kona. Evidence: rectangular two-story (plus basement
and unfloored attic) rubble lava-rock palace (1838), approx 62x32 ft with 13 ft lanai extending
from rear (west/makai), dashed-cement stucco over lava rock after Kalakaua renovations, Victorian
trim at doorways/windows/eaves, three bays on east front (axial doorway, two windows each side,
three rooms across), small entrance porches east and south, stoop north, koa interior. Photos:
front/west lanai, aerial from bay, pre-1884 view, east entrance 1930 viewed -- two-story west
lanai with arched ground openings, columns and rails, broad hip roof. Identity PROVEN: OSM name
'Hulihe'e Palace Museum' (name-sim 0.78), 41.6 m from NRHP point, between Alii Dr and Kailua Bay,
footprint 21.2x15.1 m main rectangle vs 62 ft (18.9 m) + 32+13 ft depth (13.7 m) incl lanai/porches;
north protrusion likely stoop/outbuilding merged. Overture ML height 3.68 m contradicts two
stories, ignored. Frame u NE (east front u+), v NW. Anchor = ring vertex-mean. No args."""
import math, sys
from pathlib import Path
REF = "73000653"; NAME = "Hulihee Palace"
GERS = "837b2e9e-fc91-4ff9-b95f-695265ae27b4"
FOOTPRINTS=[
 {'gersId': '837b2e9e-fc91-4ff9-b95f-695265ae27b4', 'version': 5, 'outline': [[-155.9943729, 19.6391948], [-155.9942464, 19.6392604], [-155.9943447, 19.6394284], [-155.9943924, 19.6394037], [-155.9944308, 19.6394694], [-155.9944681, 19.63945], [-155.9944297, 19.6393843], [-155.9944712, 19.6393628], [-155.9943729, 19.6391948]]},
]
ANG = 29; EAVE = 7.0; TOTAL = 9.2
WALL = [0.86, 0.83, 0.76, 1]; ROOF = [0.74, 0.72, 0.66, 1]  # light roof (aerial photo)
ACCENT = [0.14, 0.22, 0.2, 1]; TEXTURE = "stucco"
ANCHOR = (-155.99439212222222, 19.639349844444446)
WKB = "01030000000100000009000000ebb01de7d17f63c0f4c53945a2a333404e85d3ddd07f63c0bda0cf91a6a333406eeef9abd17f63c034226294b1a3334083ac0210d27f63c0ff70fcf5afa3334053848a60d27f63c0f1ca3f44b4a333404acdc3aed27f63c05d6dc5feb2a333407af53b5ed27f63c06b1382b0aea333400b1a44b5d27f63c06c47cc47ada33340ebb01de7d17f63c0f4c53945a2a33340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    s.walls(-3.0,8.6,-16.0,5.2,0,7.0)                    # palace core (east of lanai)
    s.box(-6.5,-3.0,-16.0,5.2,3.45,3.7,"trim")           # upper lanai deck
    s.box(-6.5,-3.0,-16.0,5.2,0,0.4,"trim")              # ground lanai floor
    # split roofs: main hip over core only; lower shallow lanai roof on the
    # west columns, below main eave (two-level west silhouette in photos)
    s.roof_hip(-3.0,8.6,-16.0,5.2,7.0,9.2,inset=4.8,over=0.65)
    s.B.roof_quad("roof",(s.T(-6.95,-16.45),6.3),(s.T(-6.95,5.65),6.3),
                  (s.T(-2.75,5.65),6.9),(s.T(-2.75,-16.45),6.9))
    for v in (-16.45,5.65):                               # lanai roof end closures
        s.B.g.triangle("roof",P(s.T(-6.95,v),6.3),P(s.T(-2.75,v),6.9),P(s.T(-2.75,v),6.3))
    # north protrusion demoted to stoop (text allows only a north stoop; the
    # rest of the footprint protrusion is a merged outbuilding, not modelled)
    s.box(-1.6,2.9,5.2,8.6,0,0.45,"trim")
    s.box(-0.9,2.2,8.6,9.3,0,0.3,"trim")
    s.box(-0.2,1.5,9.3,10.0,0,0.15,"trim")
    s.box(8.6,10.1,-7.6,-3.2,0,0.5,"trim")               # east entrance porch platform
    s.roof_shed_u(8.6,10.3,-7.8,-3.0,3.3,2.9,over=0.15)
    # south entrance porch (text)
    s.box(1.2,4.4,-17.4,-16.0,0,0.45,"trim")
    s.roof_shed_v(1.0,4.6,-17.6,-15.9,2.75,3.15,over=0.05)

def openings(s):
    east=((8.6,-16.0),(8.6,5.2))                         # three-bay east front
    s.win(east,0.5,1.6,0.4,3.1,"door")                   # axial doorway
    for t in (0.465,0.535):                               # paired pointed lights (1930 photo)
        s.win(east,t,0.55,4.2,6.4,"gothic")
    for t in (0.16,0.32,0.68,0.84):
        s.win(east,t,1.15,0.9,3.0)
        s.win(east,t,1.15,4.3,6.4)
    west=((-3.0,5.2),(-3.0,-16.0))                       # core wall behind lanai
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(west,t,1.25,0.9,3.1)
        s.win(west,t,1.25,4.2,6.5)
    screen=((-6.5,5.2),(-6.5,-16.0))                     # arches in lanai screen, between columns
    for t in (0.11,0.245,0.38,0.515,0.65,0.785,0.92):
        s.win(screen,t,1.6,0.45,3.15,"arch")
    for seg in (((-3.0,-16.0),(8.6,-16.0)),((8.6,5.2),(-3.0,5.2))):
        for t in (0.3,0.62):
            s.win(seg,t,1.15,0.9,3.0)
            s.win(seg,t,1.15,4.3,6.4)
    s.win(((-3.0,-16.0),(8.6,-16.0)),0.5,1.3,0.4,2.9,"door")  # south entrance

def materials(s):
    # two-story west lanai: columns with bracketed capitals, rails, end stair
    for i in range(8):
        v=-15.2+i*2.85
        s.column(-6.35,v,0.4,3.45,r=0.13,mat="trim")
        s.column(-6.35,v,3.7,6.3,r=0.11,mat="trim")
        s.box(-6.62,-6.08,v-0.27,v+0.27,3.18,3.45,"trim")  # bracketed capitals
        s.box(-6.6,-6.1,v-0.25,v+0.25,6.02,6.3,"trim")
    s.box(-6.55,-6.2,-16.0,5.2,3.15,3.5,"trim")          # lanai entablature bands
    s.box(-6.55,-6.2,-16.0,5.2,6.0,6.35,"trim")
    s.rail(((-6.4,5.0),(-6.4,-15.8)),3.7,4.65,n=28)     # upper lanai rail
    s.rail(((-6.4,5.0),(-6.4,-15.8)),0.45,1.15,n=28)   # ground lanai rail
    for i,(v0,v1,h) in enumerate(((-17.6,-16.9,0.13),(-16.9,-16.3,0.27),(-16.3,-16.0,0.4))):
        s.box(-6.3,-3.6,v0,v1,0,h,"trim")                 # exterior stair at lanai south end
    s.band(-3.0,8.6,-16.0,5.2,6.7,7.0,mat="trim",off=0.08)   # eave trim
    s.band(-3.0,8.6,-16.0,5.2,3.5,3.75,mat="trim",off=0.06)  # floor band
    s.band(-3.0,8.6,-16.0,5.2,0,0.9,mat="accent",off=0.06)   # readable basement level
    for v in (-7.4,-3.4):
        s.column(9.9,v,0.5,3.0,r=0.1,mat="trim")         # east porch columns
    s.steps(((10.1,-7.6),(10.1,-3.2)),0.5,w=2.4,top=0.5,n=3)
    # small balcony under paired gothic lights, above east porch roof
    s.box(8.6,9.55,-6.7,-4.1,3.9,4.05,"trim")
    s.rail(((9.5,-6.6),(9.5,-4.2)),4.05,4.85,n=5)
    for v in (-6.4,-4.4):
        s.box(8.6,9.4,v-0.09,v+0.09,3.45,3.9,"trim")     # balcony brackets
    for u in (1.5,4.1):                                   # south porch columns
        s.column(u,-17.15,0.45,2.8,r=0.1,mat="trim")
    s.steps(((1.2,-17.4),(4.4,-17.4)),0.5,w=1.8,top=0.45,n=2)

def build():
    s = UVSculptor(PTS, T, _th); s.shed_v_step = 100.0
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.0 m, hip ridge 9.2 m; two stories + attic. Overture height 3.68 m rejected.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
