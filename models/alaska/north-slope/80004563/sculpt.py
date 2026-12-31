#!/usr/bin/env python3
"""Point Barrow Refuge Station (80004563). Evidence: Section 7 + Photos 1-2 (1979). Original rectangular 30' x 48' one-story-with-loft frame building, medium gable (raised c.1920-30), shed-roofed coal-bunker extension at east end of SE wall, later 15' forward extension and flat-roofed appendage; white walls, dark roof, front (SW gable) door flanked by windows, three SE-wall windows. Matched by exact OSM name 'Point Barrow Refuge Station (Historical)' 162 m from NRHP point (point rejected as inaccurate); footprint is a merged complex outline (one-of-several), main block + wing modelled inside it.
Local frame u at -35 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): extant complex modelled more completely --
15' forward extension (same 30' width, recessed junction seam, front
door/windows/loft window moved to its front) and enlarged ~18' square
flat-roofed coal-bunker appendage on the SE wall, historic 30' x 48'
block kept legible between them. Placement in merged outline unverified.
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "80004563"; NAME = "Point Barrow Refuge Station"
GERS = "30f2d4f7-2f42-4dd3-94a8-37c73eff73a5"
ANG = -35; EAVE = 3.1; TOTAL = 5.7
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.22, 0.2, 0.19, 1]
ACCENT = [0.14, 0.14, 0.15, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.773196975, 71.29842991666668)
WKB = "0103000000010000000d000000ae0a79a9bd9863c02e98535d1bd35140acb65153c19863c04cb7369e19d35140e8024d3ac09863c04770c8ab18d351401eeb98a9bf9863c0f3cd91f018d35140393effe2be9863c08ec3054518d351405d2e8782be9863c088ec287318d35140cb20883dbe9863c0776a2e3718d351409ac5d512bc9863c06486d73f19d35140e71a6668bc9863c08e61a98919d351409436b0b0bb9863c00536e7e019d35140bd0ee6c0bc9863c0cfc0c8cb1ad35140051a6ceabc9863c0a52a12b81ad35140ae0a79a9bd9863c02e98535d1bd35140"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '30f2d4f7-2f42-4dd3-94a8-37c73eff73a5', 'version': 1, 'outline': [[-156.7731521, 71.2985452], [-156.7735993, 71.2984386], [-156.7734653, 71.2983808], [-156.7733963, 71.2983972], [-156.7733016, 71.2983563], [-156.7732556, 71.2983673], [-156.7732227, 71.298353], [-156.7729582, 71.2984161], [-156.772999, 71.2984337], [-156.7729114, 71.2984545], [-156.7730412, 71.2985105], [-156.773061, 71.2985058], [-156.7731521, 71.2985452]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: historic 14.6 x 9.1 m (48' x 30') block + 4.6 m (15') forward
    # extension of same width at the front (-u) end + enlarged flat-roofed
    # coal-bunker appendage (~5.4 m square, documented ~20' square) on SE wall.
    s.walls(-7.3, 7.3, -4.55, 4.55, 0.25, EAVE)           # historic block
    s.walls(-11.9, -7.3, -4.55, 4.55, 0.25, EAVE, sides="NSW")  # forward extension
    s.roof_gable(-11.9, 7.3, -4.55, 4.55, EAVE, TOTAL, axis="u", over=0.35)  # raised roof, continuous
    s.walls(1.9, 7.3, -9.9, -4.55, 0.25, 2.7, sides="SEW")      # flat-roofed appendage
    s.box(1.75, 7.45, -10.05, -4.4, 2.7, 2.88, "roof")          # flat roof slab
    s.box(-12.7, -11.9, -2.6, 2.6, 0, 0.4, "trim")         # front platform (photo 1)
    for v in (-4.62, 4.55):                                # junction seam, extension/historic
        s.box(-7.42, -7.18, v, v + 0.07, 0.25, EAVE, "trim")
    # === stage 2: openings/features ===
    s.win(((-11.9, 4.55), (-11.9, -4.55)), 0.5, 0.95, 0.4, 2.4, "door")  # front door
    s.win(((-11.9, 4.55), (-11.9, -4.55)), 0.2, 1.05, 1.15, 2.25)
    s.win(((-11.9, 4.55), (-11.9, -4.55)), 0.8, 1.05, 1.15, 2.25)
    s.win(((-11.9, 4.55), (-11.9, -4.55)), 0.5, 0.9, 3.7, 4.6)          # loft window
    for u in (-5.2, -2.2, 0.8):                            # three SE-wall windows, regular
        s.win(((7.3, -4.55), (-7.3, -4.55)), (7.3 - u) / 14.6, 1.0, 1.15, 2.3)
    for t in (0.3, 0.62):                                  # NW wall windows (photo 2)
        s.win(((-11.9, 4.55), (7.3, 4.55)), t, 1.0, 1.15, 2.3)
    for t in (0.3, 0.7):                                   # appendage SE windows (photo 1 wing)
        s.win(((7.3, -9.9), (1.9, -9.9)), t, 0.95, 1.2, 2.2)
    s.win(((7.3, -4.55), (7.3, -9.9)), 0.5, 0.9, 1.2, 2.2)            # appendage east window
    s.box(5.9, 6.5, -10.02, -9.9, 1.95, 2.45, "accent")   # wing vent (photo 1)
    s.steps(((-12.7, -2.6), (-12.7, 2.6)), 0.5, w=1.6, top=0.4, n=2)
    # === stage 3/5: materials/refinement ===
    s.band(-11.9, 7.3, -4.55, 4.55, 0, 0.3, mat="trim", off=0.05)
    s.band(1.9, 7.3, -9.9, -4.55, 0, 0.3, mat="trim", off=0.05)
    s.chimney(4.6, 0, 4.9, 6.15, 0.5, mat="accent")
    s.chimney(-3.4, 0, 4.9, 6.0, 0.45, mat="accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / total 5.7 m from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; one-of-several merged outline"}))
