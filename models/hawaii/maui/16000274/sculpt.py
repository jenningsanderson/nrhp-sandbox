#!/usr/bin/env python3
"""Kahului Railroad Administration Building (16000274). Evidence read/seen: 1924 single-story reinforced-concrete Classical Revival, 104'-2" five-bay facade, Doric pilasters/architrave, outset centre bay (infilled entry), east lanai bay, main body 29'-4" wide, rear central wing +45'-4" with vault, shallow corrugated-metal hip roofs, teal trim; 1954 L wings. Match: 6c3565b2 polygon-overlap 0.87, 936 m2 merged complex. Frame u 23 deg NE along facade, v NW rear.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "16000274"; NAME = "Kahului Railroad Administration Building"
GERS = "6c3565b2-a545-4b7c-ba79-df3bc04b04dc"
FOOTPRINTS=[
 {'gersId': '6c3565b2-a545-4b7c-ba79-df3bc04b04dc', 'version': 4, 'outline': [[-156.464587, 20.892964], [-156.464619, 20.893034], [-156.464775, 20.892972], [-156.464657, 20.892711], [-156.464586, 20.892739], [-156.464542, 20.892641], [-156.464244, 20.892759], [-156.464294, 20.89287], [-156.464401, 20.892827], [-156.464449, 20.892933], [-156.464552, 20.892893], [-156.464498, 20.892774], [-156.464577, 20.892742], [-156.464664, 20.892934], [-156.464587, 20.892964]]},
]
ANG = 23; EAVE = 3.8; TOTAL = 4.9
WALL = [0.82, 0.74, 0.64, 1]; ROOF = [0.62, 0.55, 0.42, 1]
ACCENT = [0.05, 0.35, 0.38, 1]; TEXTURE = "stucco"
ANCHOR = (-156.46453178571429, 20.892842357142857)
WKB = "0103000000010000000f000000b2648ee5dd8e63c05e81e84999e434403543aa28de8e63c0503750e09de43440f31fd26fdf8e63c0643e20d099e43440705b5b78de8e63c08ac745b588e43440be8575e3dd8e63c01edd088b8ae43440ca332f87dd8e63c09911de1e84e43440a8ab3b16db8e63c0ad3594da8be434405437177fdb8e63c05b94d92093e434405a677c5fdc8e63c05dfc6d4f90e434401e3526c4dc8e63c0e884d04197e4344053e9279cdd8e63c0ccd3b9a294e43440d6e1e82add8e63c017b83cd68ce4344029af95d0dd8e63c000c45dbd8ae434401d740987de8e63c0897c975297e43440b2648ee5dd8e63c05e81e84999e43440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=1.8 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (stage-4 judge defect).
install_panelization(Builder, [True, 1.8])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.6)
    # 1924 front bar 31.7 x 8.9 m (104'-2" x 29'-4"). Centre bay outsets
    # the documented 6 ft (1.83 m): centre front on the footprint front
    # v=-20.2, flanking front recessed to v=-18.37. East 1954 L wing is
    # absent from the matched footprint and is not invented outside it.
    s.walls(-8.7, 23.0, -18.37, -9.47, 0, EAVE, sides="NEW")
    s.seg((-8.7, -18.37), (4.0, -18.37), 0, EAVE)        # flank front, west
    s.seg((12.0, -18.37), (17.0, -18.37), 0, EAVE)       # flank front, east of centre
    s.seg((17.0, -16.9), (23.0, -16.9), 0, EAVE)         # lanai back wall (open bay)
    s.seg((17.0, -18.37), (17.0, -16.9), 0, EAVE)        # lanai return
    s.roof_hip(-8.7, 23.0, -18.37, -9.47, EAVE, 4.85, inset=4.5, over=0.55)
    s.walls(4.0, 12.0, -20.2, -18.0, 0, 4.0, sides="SEW")  # outset centre bay
    s.roof_hip(4.0, 12.0, -20.2, -13.0, 4.0, 4.9, inset=3.2, over=0.55)
    s.walls(1.0, 11.0, -10.5, 5.5, 0, 4.0, sides="NEW")   # rear central (vault) wing
    s.roof_hip(1.0, 11.0, -10.5, 5.5, 4.0, 5.0, inset=4.0, over=0.5)
    s.walls(-17.5, -9.5, -7.0, 22.5, 0, 3.4, sides="NESW")  # 1954 west L, long leg
    s.roof_hip(-17.5, -9.5, -7.0, 22.5, 3.4, 4.35, inset=3.6, over=0.5)
    s.walls(-17.5, -1.0, 15.0, 22.5, 0, 3.4, sides="NES")   # foot of L
    s.roof_hip(-17.5, -1.0, 15.0, 22.5, 3.4, 4.3, inset=3.4, over=0.5)
    # Covered walkway on posts, with a deck slab under its gable.
    s.box(-9.5, 1.0, -2.0, 1.0, 2.82, 2.98, "trim")
    s.roof_gable(-9.5, 1.0, -2.0, 1.0, 3.0, 3.75, axis="u", over=0.3)
    for u in (-8.8, -5.5, -2.2, 0.4):
        for v in (-1.75, 0.75):
            s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, 0, 2.82, "trim")
    # Five-bay facade: paired 4-ft sash as regular boxes in bays 1, 2, 4;
    # centre 7-ft infill with 22-in flankers on the outset face.
    for u in (-6.6, -4.4, -0.3, 1.9, 13.4, 15.6):
        s.box(u - 0.61, u + 0.61, -18.54, -18.36, 1.05, 3.15, "accent")
        s.box(u - 0.04, u + 0.04, -18.58, -18.42, 1.05, 3.15, "trim")
    s.box(6.93, 9.07, -20.37, -20.19, 0.9, 3.3, "accent")   # 7-ft infill window
    for u in (5.45, 10.55):
        s.box(u - 0.28, u + 0.28, -20.37, -20.19, 0.9, 3.3, "accent")
    s.box(5.17, 10.83, -20.37, -20.19, 3.38, 3.7, "accent")  # transom band
    # Open corner lanai: 30-in balustrade + posts at the front plane,
    # three back-wall sash (4 ft + 2 ft + 2 ft) on the recessed wall.
    s.box(17.0, 23.0, -18.5, -18.24, 0.41, 1.17, "trim")
    s.column(20.0, -18.37, 1.17, 3.35, r=0.09, mat="trim")
    for u, w in ((18.3, 1.22), (20.1, 0.61), (21.7, 0.61)):
        s.box(u - w / 2, u + w / 2, -17.04, -16.82, 1.05, 3.15, "accent")
    east = ((23.0, -18.37), (23.0, -9.47))
    s.win(east, 0.16, 1.6, 0.4, 3.0, "door")                # lanai double door
    for t in (0.55, 0.82):
        s.win(east, t, 1.1, 1.05, 3.15)
    west = ((-8.7, -9.47), (-8.7, -18.37))
    s.win(west, 0.5, 1.1, 0.4, 3.0, "door")
    for t in (0.18, 0.82):
        s.win(west, t, 1.1, 1.05, 3.15)
    for seg_ in (((1.0, -10.5), (1.0, 5.5)), ((11.0, 5.5), (11.0, -10.5))):
        for t in (0.22, 0.5, 0.78):
            s.win(seg_, t, 0.92, 1.0, 3.2)
    back = ((23.0, -9.47), (-8.7, -9.47))
    for t in (0.12, 0.24, 0.36, 0.72, 0.84, 0.94):
        s.win(back, t, 1.1, 1.05, 3.15)
    # B-wing courtyard front: inset lanai posts + shed under the eave,
    # glass office fronts behind.
    court = ((-9.5, 14.0), (-9.5, -6.0))
    for t in (0.12, 0.3, 0.48, 0.66, 0.84):
        s.win(court, t, 1.5, 0.5, 2.9)
    s.roof_shed_u(-9.5, -8.3, -6.0, 14.0, 3.15, 2.95, over=0.08)
    for v in (-5.0, -2.5, 0.0, 2.5, 5.0, 7.5, 10.0, 12.5):
        s.box(-8.55, -8.37, v - 0.09, v + 0.09, 0, 2.95, "trim")
    # White Doric pilasters proud of the wall, architrave, teal eave trim
    # tight to the wall, raised foundation, west entry steps.
    for u in (-8.7, -2.35, 17.0, 23.0):
        s.box(u - 0.28, u + 0.28, -18.66, -18.3, 0, EAVE, "trim")
    for u in (4.0, 12.0):
        s.box(u - 0.28, u + 0.28, -20.49, -20.13, 0, 4.0, "trim")
    s.box(-8.9, 4.0, -18.62, -18.32, 3.35, 3.8, "trim")
    s.box(12.0, 23.2, -18.62, -18.32, 3.35, 3.8, "trim")
    s.box(3.8, 12.2, -20.45, -20.15, 3.55, 4.0, "trim")
    s.band(-8.7, 23.0, -18.37, -9.47, 3.6, 3.8, mat="accent", off=0.12)
    s.band(-8.7, 23.0, -18.37, -9.47, 0, 0.41, mat="trim", off=0.08)
    s.band(-17.5, -9.5, -7.0, 22.5, 3.2, 3.4, mat="accent", off=0.12)
    for i in range(3):
        s.box(-9.6 - i * 0.32, -8.7, -15.9, -14.1, 0, 0.42 - i * 0.13, "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.8 m / shallow hip ridge 4.9 m from facade Photo 1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "PENDING-JUDGE; merged footprint contains 1924 T + west 1954 L wing, east L wing absent from footprint and not modelled"}))
