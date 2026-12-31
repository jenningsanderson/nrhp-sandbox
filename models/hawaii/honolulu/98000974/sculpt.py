#!/usr/bin/env python3
"""Schofield Barracks Stockade (98000974). Evidence: 1918 one-story concrete stockade, L plan: sections 42x112 ft and 42x96 ft (east wing extended 24 ft north 1956, CMU), exterior walls enclose inner L creating two courtyards; courtyard wall 6 in thick, 10 ft high, buttresses at 12-ft intervals; low-slope concrete gable roof, tar-and-gravel; small wood guard watch tower at outer corner of courtyards with concrete steps; wood 6/6 double-hung windows, steel grills. Photos 1-4 viewed (exterior, tower/courtyard wall, courtyard, cells).
Local frame u at 82 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "98000974"; NAME = "Schofield Barracks Stockade"
GERS = "1b1a7e37-054c-4ce2-aed4-46ca3c017b21"
FOOTPRINTS=[
 {'gersId': '1b1a7e37-054c-4ce2-aed4-46ca3c017b21', 'version': 2, 'outline': [[-158.0524112, 21.4836737], [-158.0523883, 21.4838177], [-158.0525243, 21.4838354], [-158.0525353, 21.483763], [-158.0525613, 21.4835751], [-158.0526223, 21.4835824], [-158.0528363, 21.4836092], [-158.0528543, 21.4834837], [-158.0524503, 21.4834283], [-158.0524112, 21.4836737]]},
]
ANG = 82; EAVE = 4.0; TOTAL = 8.6
WALL = [0.88, 0.85, 0.78, 1]; ROOF = [0.5, 0.5, 0.48, 1]
ACCENT = [0.25, 0.25, 0.24, 1]; TEXTURE = "concrete"
ANCHOR = (-158.05257595555557, 21.483640944444446)
WKB = "0103000000010000000a00000036be405aadc163c0716f230ad27b35402d663a2aadc163c0d7b90e7adb7b3540d9d77047aec163c0a7a503a3dc7b3540566c825eaec163c0cd0358e4d77b354021110995aec163c0f1a8e793cb7b35404a31f614afc163c0d3eb600ecc7b35405591c0d5b0c163c0730b02d0cd7b35407f3e80fbb0c163c02aa67796c57b35404b6540acadc163c0fc7502f5c17b354036be405aadc163c0716f230ad27b3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # STAGE1 massing: L wings in 82-deg frame + low gable roofs + tower
    s.walls(-21.5,22.0,-16.4,-2.3,0,4.0)   # long wing (112 ft + 24 ft ext)
    s.roof_gable(-21.5,22.0,-16.4,-2.3,4.0,5.1,axis="u",over=0.35)
    s.walls(-21.5,-7.0,-2.3,26.2,0,4.0)    # short wing (96 ft)
    s.roof_gable(-21.5,-7.0,-2.3,26.2,4.0,5.1,axis="v",over=0.35)
    s.box(-7.6,-3.4,-2.9,1.3,0,6.2,"wall")  # guard tower shaft at courtyard corner
    s.box(-8.2,-2.8,-3.5,1.9,6.2,7.9,"trim")  # wood watch cab
    s.pyramid(-5.5,-0.8,3.1,3.1,7.9,8.6)
    # STAGE2 openings/features: courtyard walls+buttresses, windows, doors
    # courtyard enclosure walls (10 ft = 3.05 m) around inner L, gate gap east
    s.box(-7.0,20.0,23.8,24.05,0,3.05,"wall")
    s.box(19.75,20.0,-2.3,10.0,0,3.05,"wall"); s.box(19.75,20.0,13.0,24.0,0,3.05,"wall")
    s.box(-7.15,-6.9,1.5,23.9,0,3.05,"wall")
    s.box(6.3,6.55,-2.3,23.9,0,3.05,"wall")  # divider between two courtyards (inferred)
    for u in range(-4,20,4): s.box(u-0.3,u+0.3,23.55,24.3,0,3.05,"trim")  # buttresses ~12 ft
    for v in range(0,24,4): s.box(19.5,20.25,v-0.3,v+0.3,0,3.05,"trim")
    for t in [i/14 for i in range(1,14)]:
        s.win(((-21.5,-16.4),(22.0,-16.4)),t,1.15,1.5,3.4)   # outer long-wing 6/6
        s.win(((22.0,-2.3),(-7.0,-2.3)),t,1.15,1.5,3.4)      # courtyard face
    for t in [i/10 for i in range(1,10)]:
        s.win(((-21.5,26.2),(-21.5,-2.3)),t,1.15,1.5,3.4)
        s.win(((-7.0,-2.3),(-7.0,26.2)),t,1.15,1.5,3.4)
    s.win(((-21.5,-16.4),(22.0,-16.4)),0.5,1.6,0,2.6,"door")
    s.win(((-8.2,-0.8),(-2.8,-0.8)),0.5,3.6,6.45,7.7)  # tower cab glazing band (approx, south face seg)
    s.steps(((-3.4,-2.9),(-3.4,1.3)),0.5,w=1.6,top=2.2,n=6)  # tower steps (approx)
    # STAGE3 materials/refinement: dark lower band (photo), eave bands
    s.band(-21.5,22.0,-16.4,-2.3,0,1.15,mat="accent",off=0.07)
    s.band(-21.5,-7.0,-2.3,26.2,0,1.15,mat="accent",off=0.07)
    s.band(-21.5,22.0,-16.4,-2.3,3.75,4.0,mat="trim",off=0.08)
    s.band(-21.5,-7.0,-2.3,26.2,3.75,4.0,mat="trim",off=0.08)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.0 m / total 8.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
