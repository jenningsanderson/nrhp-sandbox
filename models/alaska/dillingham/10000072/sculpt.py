#!/usr/bin/env python3
"""Brooks River Historic Ranger Station (10000072). Evidence: Section 7 + photos in Text PDF (Photos PDF placeholder). Original 17'4" x 21'6" single-story dark-brown saddle-notch log cabin, east-west gable, east porch on sill-log extensions with three posts, nine-light windows; 1998 addition 12' x 26' N-S at east enclosing porch and extending south, giving current L plan matching the footprint; roof extended east, N-S gable over SE addition section. Modelled as historic cabin (west/north) + 1998 addition (east/south) filling the L footprint.
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor, never the NRHP point. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix (2026-12-30): openings rebuilt per Section 7 current appearance
(historic N/S nine-light, 1998 north porch/door/large window, NE three-window
group; invented east door/extra north windows removed), 1991 west hipped
porch added, east porch posts removed, addition narrowed to documented
3.66 m width with split-log veneer differentiated from historic log.
PENDING RE-JUDGE."""
import math, sys
from pathlib import Path

REF = "10000072"; NAME = "Brooks River Historic Ranger Station"
GERS = "20349d1f-b164-41f8-87b6-d75124992186"
ANG = 0; EAVE = 2.7; TOTAL = 4.3
WALL = [0.23, 0.15, 0.09, 1]; ROOF = [0.3, 0.32, 0.26, 1]
ACCENT = [0.12, 0.09, 0.06, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.77822228333335, 58.55614166666666)
WKB = "0103000000010000000700000087b88322e77863c0b9c7d2872e474d4037e2c96ee67863c0599187742e474d40dbb97a5fe67863c02e200fd830474d400c74ed0be87863c02849320631474d40575f5d15e87863c02f826b932f474d4090cb6e1ce77863c0948f93782f474d4087b88322e77863c0b9c7d2872e474d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '20349d1f-b164-41f8-87b6-d75124992186', 'version': 1, 'outline': [[-155.7782147, 58.5561075], [-155.778129, 58.5561052], [-155.7781217, 58.5561781], [-155.778326, 58.5561836], [-155.7783305, 58.5561394], [-155.7782118, 58.5561362], [-155.7782147, 58.5561075]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: historic log cabin NW + enclosed east-porch link + 1998 addition
    # narrowed to documented 12' (3.66 m) width x 26' (7.92 m), east face kept
    # on the L footprint's east edge; the link fills the enclosed-porch gap.
    s.walls(-6.1, 0.5, -0.4, 4.5, 0.15, EAVE)              # historic cabin
    s.roof_gable(-6.1, 2.0, -0.4, 4.5, EAVE, TOTAL, axis="u", over=0.4)  # +E extension over link
    s.walls(0.5, 2.0, 0.6, 4.02, 0.15, 2.7, sides="NS")  # enclosed porch link, split-log veneer
    s.walls(2.0, 5.66, -3.9, 4.02, 0.15, 2.7)  # 1998 addition, split-log veneer (banding below)
    s.roof_gable(2.0, 5.66, -3.9, 4.02, 2.7, 3.95, axis="v", over=0.35)
    s.box(-7.95, -6.1, -0.1, 4.32, 0, 0.35, "trim")        # 1991 west porch deck 6' x 14'2"
    # === stage 2: openings/features (Section 7 current appearance) ===
    s.win(((-6.1, 4.5), (0.5, 4.5)), 0.5, 1.05, 1.05, 2.2)   # historic N nine-light
    s.win(((0.5, -0.4), (-6.1, -0.4)), 0.5, 1.05, 1.05, 2.2) # historic S nine-light
    s.win(((-6.1, 4.5), (-6.1, -0.4)), 0.42, 0.95, 0.35, 2.35, "door")  # west door to porch
    # 1998 north elevation: six-light door + large window east of it
    s.win(((2.0, 4.02), (5.66, 4.02)), 0.3, 0.95, 0.3, 2.35, "door")
    s.win(((2.0, 4.02), (5.66, 4.02)), 0.72, 1.25, 0.95, 2.25)
    # small covered north porch over the 1998 door, steps E and W sides
    s.box(2.45, 4.15, 4.02, 5.05, 0, 0.3, "trim")
    for u in (2.6, 4.0):
        s.column(u, 4.9, 0.3, 2.5, 0.08, "trim")
    s.roof_hip(2.35, 4.25, 3.95, 5.15, 2.5, 3.05, inset=0.55, over=0.12)
    s.steps(((2.45, 4.02), (2.45, 5.05)), 0.5, w=0.9, top=0.3, n=3)
    s.steps(((4.15, 5.05), (4.15, 4.02)), 0.5, w=0.9, top=0.3, n=3)
    # NE three-window group: tall centre pane flanked by two single panes
    s.win(((5.66, -3.9), (5.66, 4.02)), 0.745, 0.65, 1.0, 2.2)
    s.win(((5.66, -3.9), (5.66, 4.02)), 0.84, 0.7, 0.65, 2.45)
    s.win(((5.66, -3.9), (5.66, 4.02)), 0.935, 0.65, 1.0, 2.2)
    s.win(((5.66, -3.9), (2.0, -3.9)), 0.5, 1.1, 1.0, 2.2)   # addition S window (inferred)
    # 1991 open west porch: four poles + modified hipped cedar-shingle roof
    for u, v in ((-7.8, 0.05), (-7.8, 4.15), (-6.35, 0.05), (-6.35, 4.15)):
        s.column(u, v, 0.35, 2.5, 0.09, "trim")
    s.roof_hip(-7.95, -6.0, -0.2, 4.42, 2.5, 3.3, inset=0.75, over=0.15)
    s.steps(((-7.95, -0.1), (-7.95, 4.32)), 0.5, w=1.4, top=0.35, n=2)
    # === stage 3/5: materials/refinement ===
    s.band(-6.1, 0.5, -0.4, 4.5, 0, 0.22, mat="accent", off=0.05)  # river-rock foundation
    s.band(2.0, 5.66, -3.9, 4.02, 0, 0.22, mat="trim", off=0.05)   # plank-on-grade addition
    for i in range(7):  # historic saddle-notched log courses
        h = 0.5 + i * 0.3
        s.band(-6.1, 0.5, -0.4, 4.5, h, h + 0.07, mat="accent", off=0.03)
    for i in range(5):  # split-log veneer courses on addition (sparser, paler)
        h = 0.55 + i * 0.42
        s.band(2.0, 5.66, -3.9, 4.02, h, h + 0.06, mat="trim", off=0.025)
    s.chimney(-4.6, 2.0, 3.6, 4.7, 0.34, mat="accent")     # stove pipe
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.7 m / total 4.3 m from nomination dimensions and photo proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge"}))
