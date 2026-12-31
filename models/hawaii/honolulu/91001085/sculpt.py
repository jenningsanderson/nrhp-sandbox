#!/usr/bin/env python3
"""Kelly, John and Kate, House (91001085). Evidence: Rambling 2-story Craftsman frame house, dark brown cut-shingle siding, composition-shingle hip roofs with overhanging eaves/exposed rafters, lava-rock foundation; profile = two hip roofs, main 2-story body + equally large offset 1-story front wing with garage below; 2nd-story lanai with wood/bamboo-trim balustrade, balcony along wing, covered entry lanai with Chinese granite paving, large frosted plate-glass studio window. Photos 1-2 viewed (looking south, garage under wing, deep shade). Wing/main split within footprint inferred.
Local frame u at 15 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "91001085"; NAME = "Kelly, John and Kate, House"
GERS = "9a92eb2d-c0ea-44ff-b9a3-d4c689ef6ecf"
FOOTPRINTS=[
 {'gersId': '9a92eb2d-c0ea-44ff-b9a3-d4c689ef6ecf', 'version': 2, 'outline': [[-157.7927022, 21.2577458], [-157.7927874, 21.2577247], [-157.7927686, 21.2576586], [-157.7924525, 21.257737], [-157.7924693, 21.2577959], [-157.7924871, 21.2577915], [-157.7925037, 21.2578498], [-157.7927168, 21.257797], [-157.7927022, 21.2577458]]},
]
ANG = 15; EAVE = 6.2; TOTAL = 9.4
WALL = [0.32, 0.22, 0.16, 1]; ROOF = [0.25, 0.23, 0.22, 1]
ACCENT = [0.16, 0.13, 0.11, 1]; TEXTURE = "shingle"
ANCHOR = (-157.79261094999998, 21.2577625375)
WKB = "01030000000100000009000000f40e01d15db963c06daef5a0fb413540ca75ae835eb963c015dff53efa4135407649415c5eb963c07c88fce9f5413540456458c55bb963c01af8510dfb413540b0d293e85bb963c0fb8a7fe9fe4135400f20e80d5cb963c0d1afad9ffe413540b02eb8305cb963c0b747ca7102423540ac5f9fef5db963c0c501f4fbfe413540f40e01d15db963c06daef5a0fb413540"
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
    # Massing: main 2-story body east + offset 1-story wing west, two hip roofs
    # Equally large masses (text): 2-story main body east, offset 1-story
    # front wing west with garage below; steep hips, deep overhanging eaves.
    s.walls(-2.0,15.1,-7.0,6.5,0,6.2)
    s.roof_hip(-2.0,15.1,-7.0,6.5,6.2,9.4,inset=4.2,over=1.0)
    s.walls(-18.8,-2.0,-7.0,2.2,0,3.6)
    s.roof_hip(-18.8,-2.0,-7.0,2.2,3.6,6.0,inset=3.6,over=1.0)
    s.box(-18.8,15.1,-7.3,6.8,-0.7,0.0,"accent")  # lava-rock foundation plinth
    # Openings/features: garage, entry lanai, lanai/balcony, studio glass
    s.win(((-18.8,2.2),(-2.0,2.2)),0.42,3.6,0,2.6,"door")  # garage under front wing (photo 1)
    s.box(1,7,6.5,8.6,0,0.25,"trim")  # entry lanai, Chinese-granite paving
    for u in range(2,7): s.box(u,u+0.08,6.6,8.5,0.25,0.3,"accent")
    for u in (1.4,6.6): s.column(u,8.3,0.25,3.1,0.13)
    s.box(0.6,7.4,6.3,8.9,3.1,3.45,"roof")
    s.win(((1,6.5),(7,6.5)),0.5,3.6,0.4,2.95)  # large frosted plate-glass studio window
    s.win(((-2.0,6.5),(15.1,6.5)),0.06,1.2,0.2,2.6,"door")  # entry door, lanai left wall
    s.box(-18.8,-3.0,2.2,2.55,0,1.15,"accent")  # brick wall along side of wing
    for t in (0.3,0.52,0.74,0.92):  # sliding / 1-over-1 sash (narrow, no X-muntin)
        s.win(((-2.0,6.5),(15.1,6.5)),t,1.1,0.9,2.7)
        s.win(((15.1,-7.0),(-2.0,-7.0)),t,1.1,0.9,2.7)
    for t in (0.18,0.42,0.88):  # upper floor
        s.win(((-2.0,6.5),(15.1,6.5)),t,1.1,3.9,5.8)
        s.win(((15.1,-7.0),(-2.0,-7.0)),t,1.1,3.9,5.8)
    s.win(((-2.0,6.5),(15.1,6.5)),0.66,3.2,3.8,5.9)  # large plate-glass lanai studio window
    # Dining-nook bay window, rear (south): projecting bay, boarded casements
    s.walls(8.0,11.4,-8.3,-7.0,0.4,3.0)
    s.roof_shed_v(8.0,11.4,-8.5,-6.9,3.25,3.55,over=0.1)
    s.win(((8.0,-8.3),(11.4,-8.3)),0.5,2.2,0.9,2.7)
    s.win(((11.4,-8.3),(11.4,-7.0)),0.5,0.9,0.9,2.7); s.win(((8.0,-7.0),(8.0,-8.3)),0.5,0.9,0.9,2.7)
    s.box(-1,13.2,6.5,8.4,3.35,3.6,"trim")  # covered 2nd-story lanai deck
    s.rail(((-1,8.3),(13.2,8.3)),3.6,4.65,n=20)  # wood balustrade, bamboo trim
    s.box(-1,13.2,8.22,8.38,4.02,4.14,"accent")   # bamboo trim rail line
    for u in (0,4,9,12.8):
        s.column(u,8.3,0.25,3.35,0.12); s.column(u,8.3,3.6,5.95,0.11)
    s.box(-18.8,-2.0,2.2,3.7,2.55,2.8,"trim")  # balcony along length of wing
    s.rail(((-18.8,3.6),(-2.0,3.6)),2.8,3.85,n=18)
    s.box(-18.8,-2.0,3.52,3.68,3.22,3.34,"accent")
    for t in (0.18,0.42,0.66,0.88):  # wing sliding / 1-over-1 windows
        s.win(((-18.8,-7.0),(-2.0,-7.0)),t,1.1,1.0,2.8)
        s.win(((-18.8,2.2),(-2.0,2.2)),t,1.1,1.0,2.8)
    # Materials/refinement: exposed-rafter brackets, bands, steps
    s.brackets(((-2.0,6.5),(15.1,6.5)),6.2,n=18); s.brackets(((15.1,-7.0),(-2.0,-7.0)),6.2,n=18)
    s.brackets(((-18.8,2.2),(-2.0,2.2)),3.6,n=14); s.brackets(((-2.0,-7.0),(-18.8,-7.0)),3.6,n=14)
    s.band(-2.0,15.1,-7.0,6.5,3.25,3.55,mat="trim",off=0.07)
    s.band(-18.8,15.1,-7.0,6.5,-0.05,0.5,mat="accent",off=0.1)  # lava-rock foundation
    s.steps(((1,8.6),(7,8.6)),0.5,w=2.4,top=0.25,n=2)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 9.4 m (stage-5 fix); see README.")

if __name__ == "__main__":
    _res = write_model(SPEC, build().B.g, HERE, "candidate", extras={"held": True, "heldReason": "stage-5 fix, independent re-judge pending; footprint choice unverified; see README"})
    # Clean final script (no legacy stage params): apply documented wall
    # colour to the wall material, which write_model otherwise leaves pale.
    import json as _json
    _p = HERE / "candidate.gltf"; _d = _json.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"] == "wall":
            _m.setdefault("pbrMetallicRoughness", {})["baseColorFactor"] = WALL
    _p.write_text(_json.dumps(_d, separators=(",", ":")))
    print(_res)
