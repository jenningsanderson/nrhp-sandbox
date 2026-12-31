#!/usr/bin/env python3
"""Burningham, Thomas Alexander, House (93001029). Evidence: Single-story 3-bedroom bungalow (1910), flared hipped composition-shingle roof, raised battered lava-rock foundation, stucco walls textured with lava rock; inset left-corner lanai dominates facade with battered lava-rock piers, concrete floor, 11 concrete steps, bi-fold doors + single door, leaded-glass Wyatt window; paired casement bedroom windows with 5-light transoms. Photo 1 viewed (facade/lanai/steps).
Local frame u at 43 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "93001029"; NAME = "Burningham, Thomas Alexander, House"
GERS = "947c7cd9-e8ab-4f68-986c-863395a7a86c"
FOOTPRINTS=[
 {'gersId': '947c7cd9-e8ab-4f68-986c-863395a7a86c', 'version': 1, 'outline': [[-157.8401483, 21.3353131], [-157.8402455, 21.3352278], [-157.8402351, 21.3352175], [-157.84027, 21.3351868], [-157.840264, 21.335176], [-157.8402783, 21.3351634], [-157.8402285, 21.3351142], [-157.8402222, 21.3351198], [-157.8401779, 21.3350761], [-157.8400928, 21.3351509], [-157.8400648, 21.3351233], [-157.8400072, 21.3351738], [-157.8401483, 21.3353131]]},
]
ANG = 43; EAVE = 3.35; TOTAL = 5.4
WALL = [0.82, 0.76, 0.66, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.3, 0.24, 0.2, 1]; TEXTURE = "stucco"
ANCHOR = (-157.84018621666667, 21.335170225)
WKB = "0103000000010000000d0000004809b07ee2ba63c09e6b4e14d75535408fe3874ae3ba63c0c4b5357dd1553540716eb834e3ba63c0008c67d0d0553540eb39e97de3ba63c0070d58cdce55354032005471e3ba63c073672618ce5535403b41518fe3ba63c0f0d0c144cd5535405915e126e3ba63c0da6c510bca553540f1cbaa19e3ba63c0f83d4569ca5535404d6ac3bce2ba63c0d52b1b8cc75535405db34b0ae2ba63c097b90a73cc553540aa5093cfe1ba63c0aaa0fda3ca553540f28cc756e1ba63c0de793df3cd5535404809b07ee2ba63c09e6b4e14d7553540"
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
    # Massing: stepped orthogonal body in 43-deg frame, flared hip roof
    s.walls(-7.4,13.6,-8.2,6.0,0,3.35)
    s.walls(-0.2,13.6,6.0,8.8,0,3.35)     # facade strip east of inset lanai
    s.walls(5.6,13.8,-12.4,-8.2,0,3.35)   # rear wing
    # Flared hip at photo proportions: low wide flare with deep eaves over
    # the main body only, steeper upper hip; rear wing roofed separately.
    # Walls end at 3.35, at/above the skirt eave line -- no poke-through.
    s.roof_hip(-7.4,13.6,-8.2,8.8,3.35,4.05,inset=2.8,over=0.95)
    s.roof_hip(-5.6,11.8,-6.4,7.0,4.05,5.4,inset=4.6,over=0.2)
    s.roof_hip(5.6,13.8,-12.4,-8.2,3.35,4.35,inset=1.8,over=0.7)
    s.box(-7.6,13.8,-8.4,9.0,-0.5,0.05,"accent")   # raised lava foundation, main
    s.box(5.4,14.0,-12.6,-8.0,-0.5,0.05,"accent")  # rear wing foundation
    # Openings/features: inset corner lanai (NW, u<0 v>6), piers, steps, doors
    s.box(-7.4,-0.2,6.0,8.8,0.85,1.05,"trim")  # lanai concrete floor
    for u,v in ((-7.0,8.4),(-3.8,8.4),(-0.6,8.4),(-7.0,6.4)):  # battered lava piers
        s.box(u-0.52,u+0.52,v-0.52,v+0.52,0,1.05,"accent")
        s.box(u-0.43,u+0.43,v-0.43,v+0.43,1.05,2.1,"accent")
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,2.1,3.2,"accent")
    s.steps(((-7.4,8.8),(-0.2,8.8)),0.5,w=2.6,top=1.05,n=11)  # 11 concrete steps (text)
    for cu in (-5.1,-3.7):  # double set of bi-fold doors, beveled glass
        s.win(((cu-0.65,6.0),(cu+0.65,6.0)),0.5,1.2,1.05,3.15,"door")
    s.win(((-2.4,6.0),(-0.6,6.0)),0.5,1.6,1.45,2.85)   # leaded-glass Wyatt window
    s.win(((-2.4,6.0),(-0.6,6.0)),0.5,1.6,2.9,3.25)    # Wyatt transoms above
    for du in (-0.53,0,0.53): s.box(-1.5+du-0.04,-1.5+du+0.04,5.9,6.1,1.45,3.25,"trim")
    s.win(((-0.2,8.8),(13.6,8.8)),0.07,1.1,1.05,3.1,"door")  # front bedroom door, right of lanai
    for t in (0.34,0.55,0.76,0.93):  # paired casements + 5-light transoms
        cu=-0.2+13.8*t
        for du in (-0.45,0.45):
            s.win(((cu+du-0.4,8.8),(cu+du+0.4,8.8)),0.5,0.72,1.35,2.9)
        s.win(((cu-0.85,8.8),(cu+0.85,8.8)),0.5,1.65,2.95,3.28)
        for du in (-0.51,-0.17,0.17,0.51):
            s.box(cu+du-0.035,cu+du+0.035,8.7,8.9,2.95,3.28,"trim")
    for t in (0.16,0.38,0.6,0.82):  # paired casements, side/rear (regular)
        s.win(((13.6,-8.2),(-7.4,-8.2)),t,1.1,1.35,2.95)
        s.win(((-7.4,-8.2),(-7.4,6.0)),t,1.1,1.35,2.95)
    for t in (0.3,0.7):
        s.win(((13.8,-12.4),(5.6,-12.4)),t,1.1,1.35,2.95)
    # Materials/refinement: lanai beam, foundation band, eave trim
    s.box(-7.6,0.0,8.35,8.85,2.95,3.3,"trim")  # lanai beam
    for u in (-6.2,-3.8,-1.4):  # three large lanai ceiling beams (text)
        s.box(u-0.14,u+0.14,6.0,8.8,3.02,3.3,"accent")
    s.band(-7.4,13.6,-8.2,8.8,0,0.55,mat="accent",off=0.09)
    s.band(-7.4,13.6,-8.2,8.8,3.12,3.35,mat="trim",off=0.08)
    # No lanai rails: none documented (removed stage-5, judge regression pass)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.35 m / total 5.4 m (stage-5 fix); see README.")

if __name__ == "__main__":
    _res = write_model(SPEC, build().B.g, HERE, "candidate", extras={"held": True, "heldReason": "stage-5 fix, independent re-judge pending; see README"})
    # Clean final script (no legacy stage params): apply documented wall
    # colour to the wall material, which write_model otherwise leaves pale.
    import json as _json
    _p = HERE / "candidate.gltf"; _d = _json.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"] == "wall":
            _m.setdefault("pbrMetallicRoughness", {})["baseColorFactor"] = WALL
    _p.write_text(_json.dumps(_d, separators=(",", ":")))
    print(_res)
