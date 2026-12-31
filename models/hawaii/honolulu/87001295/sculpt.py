#!/usr/bin/env python3
"""CINCPAC Headquarters (87001295). Evidence: 1942 white reinforced-concrete HQ, originally 2 stories + bombproof basement, 3rd story added by early 1945; upper stories encircled by wide lanais/verandas eliminating interior corridors; separate concrete protective wall parallel to rear wall with narrow Marine-guarded gateway; large covered entry on front side. Photos PDF: 1 interior press-conference photo only (no exterior view) - exterior form from text + footprint + Overture height 9.96 m.
Local frame u at 20 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "87001295"; NAME = "CINCPAC Headquarters"
GERS = "27b7d3aa-8577-4794-90ac-a34751aad1dd"
FOOTPRINTS=[
 {'gersId': '27b7d3aa-8577-4794-90ac-a34751aad1dd', 'version': 3, 'outline': [[-157.9351345, 21.3628115], [-157.9358404, 21.3625718], [-157.9357853, 21.3624312], [-157.9350794, 21.3626709], [-157.9351345, 21.3628115]]},
]
ANG = 20; EAVE = 10.0; TOTAL = 10.4
WALL = [0.93, 0.92, 0.88, 1]; ROOF = [0.55, 0.56, 0.55, 1]
ACCENT = [0.18, 0.24, 0.28, 1]; TEXTURE = "stucco"
ANCHOR = (-157.9354599, 21.36262135)
WKB = "0103000000010000000500000090db2f9fecbd63c0da1ce736e15c3540d1089167f2bd63c0ad736781d15c35407b7203f4f1bd63c0cf0c874ac85c35403a45a22becbd63c0fdb50600d85c354090db2f9fecbd63c0da1ce736e15c3540"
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
    # Massing: 77.8x16.6 m slab, 3 stories, flat roof, lanai slabs
    s.walls(-38.9,38.9,-7.2,7.2,0,10.0)
    s.box(-39.3,39.3,-8.7,8.7,9.85,10.4,"roof")
    for z in (3.35,6.7):
        s.box(-39.2,39.2,-9.6,9.6,z-0.18,z,"trim")
    # Covered front entry: open portico (columns + roof), size inferred
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,-12.2,0,3.35,0.18)
    s.box(-6,6,-12.5,-11.9,0,0.35,"trim")
    s.box(-6.6,6.6,-13.1,-6.8,3.35,3.7,"roof")
    # Openings/features: lanai columns+rails, window rows, rear wall
    for z0 in (3.35,6.7):  # lanais encircle upper stories (text): all 4 sides
        for u in range(-38,39,4):
            s.column(u,-9.4,z0,z0+3.3,0.14); s.column(u,9.4,z0,z0+3.3,0.14)
        for v in range(-8,9,4):
            s.column(-39.0,v,z0,z0+3.3,0.14); s.column(39.0,v,z0,z0+3.3,0.14)
        s.rail(((-39,-9.4),(39,-9.4)),z0+0.1,z0+1.1,n=20)
        s.rail(((-39,9.4),(39,9.4)),z0+0.1,z0+1.1,n=20)
        s.rail(((-39.0,-9.4),(-39.0,9.4)),z0+0.1,z0+1.1,n=6)
        s.rail(((39.0,-9.4),(39.0,9.4)),z0+0.1,z0+1.1,n=6)
    # Bay rhythm inferred (no exterior photo): upper floors regular windows
    # opening to lanais; ground front alternates doors/windows, no overlap.
    for z0 in (4.25,7.6):
        for t in [i/16 for i in range(1,16)]:
            s.win(((-38.9,-7.2),(38.9,-7.2)),t,1.5,z0,z0+1.9)
            s.win(((38.9,7.2),(-38.9,7.2)),t,1.5,z0,z0+1.9)
    for t in [i/16 for i in range(1,16)]:  # ground rear windows
        s.win(((38.9,7.2),(-38.9,7.2)),t,1.5,0.9,2.8)
    for u in range(-36,37,12):  # ground front doors, windows between them
        s.win(((-38.9,-7.2),(38.9,-7.2)),(u+38.9)/77.8,1.2,0,2.5,"door")
    for u in range(-30,31,12):
        s.win(((-38.9,-7.2),(38.9,-7.2)),(u+38.9)/77.8,1.5,0.9,2.8)
    s.win(((-38.9,-7.2),(38.9,-7.2)),0.5,3.2,0,2.9,"door")  # main entry door
    # rear protective concrete wall parallel to rear (v=+11), gateway gap at centre
    s.box(-38.9,-2,10.8,11.2,0,3.2,"trim"); s.box(2,38.9,10.8,11.2,0,3.2,"trim")
    s.box(-2.4,-1.8,10.6,11.4,0,3.6,"trim"); s.box(1.8,2.4,10.6,11.4,0,3.6,"trim")
    # Materials/refinement: parapet, floor bands, entry steps
    s.band(-38.9,38.9,-7.2,7.2,3.2,3.5,mat="trim",off=0.08)
    s.band(-38.9,38.9,-7.2,7.2,6.55,6.85,mat="trim",off=0.08)
    s.band(-38.9,38.9,-7.2,7.2,9.55,10.0,mat="trim",off=0.1)
    s.steps(((-6,-12.5),(6,-12.5)),0.5,w=4.0,top=0.45,n=3)
    # No roof plant: none documented (removed stage-5, judge regression pass)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 10.0 m / total 10.4 m; see README.")

if __name__ == "__main__":
    _res = write_model(SPEC, build().B.g, HERE, "candidate", extras={"held": True, "heldReason": "stage-5 fix, independent re-judge pending; exterior inferred (interior photo only); see README"})
    # Clean final script (no legacy stage params): apply documented wall
    # colour to the wall material, which write_model otherwise leaves pale.
    import json as _json
    _p = HERE / "candidate.gltf"; _d = _json.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"] == "wall":
            _m.setdefault("pbrMetallicRoughness", {})["baseColorFactor"] = WALL
    _p.write_text(_json.dumps(_d, separators=(",", ":")))
    print(_res)
