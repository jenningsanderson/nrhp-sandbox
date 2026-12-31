#!/usr/bin/env python3
"""Salvation Army Waioli Tea Room (98001288). Evidence: One-story bungalow tea room (1921-22, large wing added 1926): original 4-bay L plan, addition made U plan; hipped shingle roof, clapboard siding, lava rock extensive - battered stone piers, buttresses, two stone fireplaces; wide roofed lanai along main facade with pocket French doors, floor-to-ceiling/triple-hung windows, gift shop at lanai end with wrap-around plate/jalousie windows, low modern entry portico added 1960s, front lanai railing. Photos 1-3 viewed (Oahu Ave, lanai close, c.1958 addition). Footprint is whole U complex; wing split inferred.
Local frame u at 20 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "98001288"; NAME = "Salvation Army Waioli Tea Room"
GERS = "ab7f6a3b-cc14-4ea5-9591-1d83eb52e2a6"
FOOTPRINTS=[
 {'gersId': 'ab7f6a3b-cc14-4ea5-9591-1d83eb52e2a6', 'version': 1, 'outline': [[-157.8120571, 21.3160789], [-157.8121822, 21.3164028], [-157.8123373, 21.3164356], [-157.8124257, 21.3163442], [-157.8123155, 21.3162518], [-157.8123085, 21.3161271], [-157.812428, 21.3160271], [-157.8123457, 21.3159419], [-157.8122377, 21.3160324], [-157.8121818, 21.3159745], [-157.8120571, 21.3160789]]},
]
ANG = 20; EAVE = 3.4; TOTAL = 5.4
WALL = [0.9, 0.87, 0.8, 1]; ROOF = [0.42, 0.4, 0.36, 1]
ACCENT = [0.35, 0.3, 0.26, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.81228195, 21.31616163)
WKB = "0103000000010000000b00000082df2b5ffcb963c0a674fa8bea503540966c8665fdb963c0e25c1ec6ff503540451acbaafeb963c0464a69ec01513540c27d2e64ffb963c07f47f9eefb5035401651137dfeb963c0174dc2e0f55035406938656efeb963c01be1a3b4ed5035405a4b0169ffb963c05426eb26e75035407bd168bcfeb963c0a4ef7f91e150354081c2ead9fdb963c0f579d67fe750354001adaf64fdb963c0b5de6fb4e350354082df2b5ffcb963c0a674fa8bea503540"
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
    # Massing: U complex - front wing, north wing, south-west wing, hip roofs
    s.walls(7.0,18.8,-16.6,21.5,0,3.4)
    s.roof_hip(7.0,18.8,-16.6,21.5,3.4,5.4,inset=9.0,over=0.8)
    s.walls(-7.0,10.0,12.0,29.0,0,3.4)
    s.roof_hip(-7.0,10.0,12.0,29.0,3.4,5.2,inset=6.5,over=0.8)
    # South-west wing extended to u=10 so it overlaps/connects the front
    # wing (u 7..18.8): one connected U-plan building, no detached pavilion.
    s.walls(-18.0,10.0,-21.0,-4.0,0,3.4)
    s.roof_hip(-18.0,10.0,-21.0,-4.0,3.4,5.2,inset=7.0,over=0.8)
    # Openings/features: front lanai + piers, French doors, portico, gift shop
    s.box(18.8,21.6,-14.0,19.0,0.35,0.6,"trim")  # lanai deck
    s.box(18.6,21.9,-14.5,19.5,3.05,3.35,"roof")  # lanai roof
    for v in range(-13,20,4):  # slender pale lanai posts on lava bases (photo)
        s.box(21.05,21.55,v-0.25,v+0.25,0,0.6,"accent")
        s.box(21.12,21.48,v-0.18,v+0.18,0.6,3.05,"trim")
    s.rail(((21.5,-14.0),(21.5,19.0)),0.6,1.55,n=30)
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):  # floor-to-ceiling pocket French doors
        s.win(((18.8,-16.6),(18.8,21.5)),t,2.2,0.6,3.18,"door")
        vv=-16.6+38.1*t  # multi-light door bars
        for h in (1.25,1.9,2.55): s.box(18.72,18.88,vv-1.0,vv+1.0,h,h+0.07,"trim")
    s.box(21.85,22.0,-2.2,4.2,2.82,3.28,"trim")  # WAIOLI TEA ROOM sign board (photo)
    s.box(21.6,24.6,-1.5,5.5,0.35,0.6,"trim")  # entry portico deck
    s.box(21.4,25.0,-2.0,6.0,2.75,3.05,"roof")
    for v in (-1.2,5.2): s.column(24.5,v,0.6,2.75,0.14)
    s.steps(((24.6,-1.5),(24.6,5.5)),0.5,w=3.0,top=0.6,n=3)
    for t in (0.18,0.42,0.66,0.88):  # triple-hung windows, side wings
        s.win(((-7.0,29.0),(10.0,29.0)),t,1.1,0.9,3.05)
        s.win(((10.0,-21.0),(-18.0,-21.0)),t,1.1,0.9,3.05)
        uu=-7.0+17.0*t; uw=10.0-28.0*t
        for h in (1.62,2.34):  # triple-hung sash bars
            s.box(uu-0.55,uu+0.55,28.9,29.1,h,h+0.07,"trim")
            s.box(uw-0.55,uw+0.55,-21.1,-20.9,h,h+0.07,"trim")
    # Gift shop at lanai (north) end: wrap-around plate/jalousie glass
    s.win(((18.8,21.5),(18.8,14.0)),0.5,5.0,0.75,3.1)
    s.win(((7.0,21.5),(18.8,21.5)),0.78,4.0,0.75,3.1)
    for vv in (15.8,17.75,19.7): s.box(18.72,18.88,vv-0.04,vv+0.04,0.75,3.1,"trim")
    s.chimney(12.0,14.0,3.6,6.7,w=1.8,mat="accent")  # two large stone fireplaces
    s.chimney(-8.0,-12.0,3.6,6.5,w=1.8,mat="accent")
    # Materials/refinement: lava foundation/buttresses, eave brackets
    s.band(7.0,18.8,-16.6,21.5,0,0.7,mat="accent",off=0.09)
    s.band(-7.0,10.0,12.0,29.0,0,0.7,mat="accent",off=0.09)
    s.band(-18.0,10.0,-21.0,-4.0,0,0.7,mat="accent",off=0.09)
    for v in range(-14,22,6): s.box(18.4,19.3,v-0.45,v+0.45,0,1.9,"accent")  # lava buttresses
    s.brackets(((18.8,-16.6),(18.8,21.5)),3.4,n=16)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / total 5.4 m, chimneys to 6.7 m (stage-5 fix); see README.")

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
