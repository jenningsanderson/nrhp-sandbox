#!/usr/bin/env python3
"""Government Indian School, Haines (80000756). Evidence: Section 7 + Photos 1-4 (1978). Originally 71' x 30', 1.5 stories on pilings, four windowed roof dormers, bell tower and front portico (both removed c.1947), white-painted siding, exceptional window space, three enclosed porch extensions; later concrete foundation, metal roof, asbestos siding; woodshed section became principal entrance. Footprint 16.0 x 9.7 m is shorter than documented 21.6 m length (too-small); model fills footprint, dormers/steep roof/entrance wing from photos, bell tower/portico omitted as removed.
Local frame u at 72.5 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): modelled at documented 71' x 30' (21.6 x 9.1 m)
centred on the too-small footprint (ends overhang the 16.0 m outline,
recorded as such; footprintProblem stays too-small), paired sash bays for
exceptional window space, whitened siding, raised concrete foundation,
NE bay on posts. Bell tower/portico still omitted (removed c.1947).
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "80000756"; NAME = "Government Indian School"
GERS = "82231e15-e133-4c4c-a79e-420a870f11a2"
ANG = 72.5; EAVE = 4.6; TOTAL = 8.3
WALL = [0.88, 0.87, 0.82, 1]; ROOF = [0.55, 0.57, 0.55, 1]  # white siding, light metal roof
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-135.442415925, 59.237578725)
WKB = "01030000000100000005000000838d469928ee60c046c549ab6b9e4d402f75464a29ee60c01f865627679e4d402191b6f127ee60c0a2f4e049669e4d4090f9804027ee60c05ef3aace6a9e4d40838d469928ee60c046c549ab6b9e4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '82231e15-e133-4c4c-a79e-420a870f11a2', 'version': 1, 'outline': [[-135.4424559, 59.2376608], [-135.4425403, 59.237523], [-135.442376, 59.2374966], [-135.4422915, 59.2376345], [-135.4424559, 59.2376608]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: documented 21.6 x 9.1 m (71' x 30') centred on footprint;
    # footprint is only ~16.0 m long, so both ends overhang the outline.
    s.walls(-10.82, 10.82, -4.57, 4.57, 0.85, EAVE)
    s.roof_gable(-10.82, 10.82, -4.57, 4.57, EAVE, TOTAL, axis="u", over=0.35)
    s.walls(-10.82, -7.8, 4.57, 6.35, 0.5, 2.9, sides="NES")  # woodshed/entrance wing, S end
    s.roof_gable(-10.82, -7.8, 4.57, 6.35, 2.9, 4.2, axis="v", over=0.25)
    # === stage 2: openings/features ===
    for u in (-8.2, -4.1, 0.0, 4.1, 8.2):                  # five regular bays, paired sash
        for du in (-0.58, 0.58):                           # exceptional window space
            t = (u + du + 10.82) / 21.64
            s.win(((-10.82, 4.57), (10.82, 4.57)), t, 0.85, 1.35, 2.85)
            s.win(((-10.82, 4.57), (10.82, 4.57)), t, 0.85, 3.3, 4.45)
            s.win(((10.82, -4.57), (-10.82, -4.57)), 1 - t, 0.85, 1.35, 2.85)
            s.win(((10.82, -4.57), (-10.82, -4.57)), 1 - t, 0.85, 3.3, 4.45)
    for t in (0.35, 0.65):                                 # gable-end window pairs, both ends
        s.win(((10.82, 4.57), (10.82, -4.57)), t, 0.95, 3.2, 4.5)
        s.win(((-10.82, -4.57), (-10.82, 4.57)), t, 0.95, 3.2, 4.5)
    s.win(((-9.7, 6.35), (-7.8, 6.35)), 0.5, 0.95, 0.5, 2.55, "door")  # principal entrance
    s.win(((-10.82, 4.57), (-10.82, 6.35)), 0.5, 0.8, 1.3, 2.4)        # wing window
    for u in (-5.4, 5.4):                                  # four dormers, two per slope
        s.dormer(u, 3.35, "N", 5.15, w=1.5, h=1.25, depth=1.5)
        s.dormer(u, -3.35, "S", 5.15, w=1.5, h=1.25, depth=1.5)
    # === stage 3/5: materials/refinement ===
    s.band(-10.82, 10.82, -4.57, 4.57, 0, 0.9, mat="trim", off=0.06)  # raised concrete foundation
    s.chimney(-7.5, 0, 7.4, 8.9, 0.55, mat="accent")
    s.chimney(6.5, 0, 7.4, 8.9, 0.55, mat="accent")
    s.box(10.82, 11.7, -1.1, 1.1, 2.2, 3.6, "trim")        # NE enclosed porch/bay (photo 2)
    s.roof_hip(10.7, 11.85, -1.25, 1.25, 3.6, 4.25, inset=0.6, over=0.1)
    s.win(((11.7, 1.1), (11.7, -1.1)), 0.5, 0.85, 2.5, 3.35)          # bay window
    for v in (-0.95, 0.95):                                # bay support posts, downhill side
        s.column(11.55, v, 0, 2.2, 0.09, "trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m / total 8.3 m from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-small"}))
