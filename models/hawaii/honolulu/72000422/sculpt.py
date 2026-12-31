#!/usr/bin/env python3
"""Royal Mausoleum (72000422). Evidence: Gothic Revival latin-cross mausoleum (1863-65), nomination 27'9in x 34'3in, cut coral walls (1904 light stucco scored as mortar joints), corner/mid-wall buttresses, steep gable roof originally English slate with bronzed/gilded crosses, peaked-arch entrance with cast-iron double gates in long arm, circular window in entrance gable, two arched gothic windows in each gable with rose-coloured glass (1904). Photos viewed: entrance gable with cross, circular window, flanking lancets and steps; interior groined wood trusses and gothic openings (B/W).
Match: Score 90 point-in-footprint, unnamed candidate 6df27754, area 222.8 m2, h8, cross-shaped outline in UV frame (u NE long arm 20.0 m, v NW transept 15.5 m). Footprint is ~2x nomination dimensions (10.4x8.5 m), likely including terrace/attached elements; modelled cross to footprint and flagged oversize rather than forcing nomination size off-footprint.
Local frame u at 45 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "72000422"; NAME = "Royal Mausoleum"
GERS = "6df27754-5f0a-4853-a2dd-095ba41e1b8b"
FOOTPRINTS=[
 {'gersId': '6df27754-5f0a-4853-a2dd-095ba41e1b8b', 'version': 1, 'outline': [[-157.8472937, 21.3253057], [-157.8473159, 21.3253264], [-157.8473662, 21.3252801], [-157.8473434, 21.3252589], [-157.8473937, 21.3252133], [-157.8473762, 21.3251962], [-157.8473909, 21.3251832], [-157.8473621, 21.3251544], [-157.8473475, 21.325168], [-157.8473306, 21.3251515], [-157.8472803, 21.3251974], [-157.8472616, 21.3251796], [-157.8472103, 21.3252273], [-157.8472294, 21.3252451], [-157.8472069, 21.3252654], [-157.8472723, 21.3253257], [-157.8472937, 21.3253057]]},
]
ANG = 45; EAVE = 3.1; TOTAL = 5.9
WALL = [0.86, 0.83, 0.76, 1]; ROOF = [0.38, 0.4, 0.42, 1]
ACCENT = [0.40, 0.23, 0.20, 1]  # rose glass / bronzed cross compromise
TEXTURE = "stone"
ANCHOR = (-157.8473113125, 21.3252298875)
WKB = "010300000001000000110000006b73ad071dbb63c0d0b3fe3b4753354030fc3b361dbb63c082864897485335408c97b89f1dbb63c0248a7f8e4553354068efe76f1dbb63c0a23bd22a44533540c48a64d91dbb63c068b9c72d41533540154db1b41dbb63c092c8e30e40533540b24d85d31dbb63c06935c9343f533540d66b1f971dbb63c087269a513d5335401e1b81781dbb63c0abb4c5353e533540cdfc0f551dbb63c0cfbef2203d533540716193eb1cbb63c086be05234053354003e55bc41cbb63c08c5363f83e533540b36ac6581cbb63c03244a91842533540b6a6d4801cbb63c02baf4b4343533540420ea5511cbb63c03685df9744533540d069ccda1cbb63c05e0c8a8b485335406b73ad071dbb63c0d0b3fe3b47533540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # Stage 5: chapel rebuilt at nomination scale (34'3" x 27'9" =
    # 10.44 x 8.46 m) instead of the ~2x footprint extent, centred on
    # the footprint transept crossing (u=3.45, v=0) so the cross
    # topology/anchor are preserved. FOOTPRINTS/GERS unchanged; the
    # oversize footprint is flagged too-big for coordinator rematch.
    # Long arm u -3.3..7.1 (nave width 4.9), transept u 1.5..5.4.
    s.walls(-3.3, 7.1, -2.45, 2.45, 0, EAVE)           # nave/long arm
    s.roof_gable(-3.3, 7.1, -2.45, 2.45, EAVE, TOTAL, axis="u", over=0.3)
    s.walls(1.5, 5.4, -4.23, 4.23, 0, EAVE)            # transept
    s.roof_gable(1.5, 5.4, -4.23, 4.23, EAVE, TOTAL, axis="v", over=0.3)
    # Projecting entrance porch/vestibule (entrance photo): own gable
    # in front of the main east gable.
    s.walls(7.1, 8.3, -1.7, 1.7, 0, 2.3, sides="NES")
    s.roof_gable(7.1, 8.3, -1.7, 1.7, 2.3, 3.85, axis="u", over=0.25)

def openings(s):
    east = ((8.3, -1.7), (8.3, 1.7))                   # porch face
    s.win(east, 0.5, 1.7, 0.35, 2.85, "gothic")        # peaked-arch gates
    s.win(east, 0.5, 0.5, 3.0, 3.5, "disc")            # porch circular window
    # Coat-of-arms disc in the gate arch tympanum (photo/text).
    s.win(((8.38, -1.7), (8.38, 1.7)), 0.5, 0.52, 2.28, 2.8, "disc", mat="trim")
    # Gate tracery: vertical + horizontal iron bars over the gates.
    for v in (-0.55, 0.0, 0.55):
        s.box(8.3, 8.4, v - 0.035, v + 0.035, 0.4, 2.35, "accent")
    for h in (1.05, 1.7):
        s.box(8.3, 8.4, -0.8, 0.8, h - 0.035, h + 0.035, "accent")
    # Lancets flanking the porch on the main east gable wall.
    main_east = ((7.1, -2.45), (7.1, 2.45))
    for t in (0.13, 0.87):
        s.win(main_east, t, 0.5, 0.9, 2.5, "gothic")
    # Paired gothic windows + circular window in each other gable
    # (rose-coloured glass via ACCENT; text: two in each gable).
    west = ((-3.3, 2.45), (-3.3, -2.45))
    for t in (0.32, 0.68):
        s.win(west, t, 0.55, 0.95, 2.65, "gothic")
    s.win(west, 0.5, 0.55, 3.85, 4.4, "disc")
    for seg in (((1.5, 4.23), (5.4, 4.23)), ((5.4, -4.23), (1.5, -4.23))):
        for t in (0.32, 0.68):
            s.win(seg, t, 0.55, 0.95, 2.65, "gothic")
        s.win(seg, 0.5, 0.55, 3.85, 4.4, "disc")
    # Nave side lancets between transept and gable ends.
    for seg in (((-3.3, -2.45), (1.5, -2.45)), ((5.4, 2.45), (7.1, 2.45)),
                ((-3.3, 2.45), (1.5, 2.45)), ((5.4, -2.45), (7.1, -2.45))):
        s.win(seg, 0.5, 0.5, 0.95, 2.55, "gothic")

def materials(s):
    # Stepped buttresses at corners/mid-walls + porch corners (photo).
    for u, v in ((-3.3, -2.45), (-3.3, 2.45), (7.1, -2.45), (7.1, 2.45),
                 (1.5, -4.23), (5.4, -4.23), (1.5, 4.23), (5.4, 4.23),
                 (-1.0, -2.45), (-1.0, 2.45)):
        s.box(u - 0.24, u + 0.24, v - 0.24, v + 0.24, 0, 1.7, "trim")
        s.box(u - 0.18, u + 0.18, v - 0.18, v + 0.18, 1.7, 2.55, "trim")
        s.box(u - 0.12, u + 0.12, v - 0.12, v + 0.12, 2.55, EAVE, "trim")
    for v in (-1.7, 1.7):                              # porch corner piers
        s.box(8.02, 8.48, v - 0.24, v + 0.24, 0, 1.55, "trim")
        s.box(8.1, 8.42, v - 0.17, v + 0.17, 1.55, 2.3, "trim")
    s.band(-3.3, 7.1, -2.45, 2.45, 0, 0.42, mat="trim", off=0.06)
    s.band(1.5, 5.4, -4.23, 4.23, 0, 0.42, mat="trim", off=0.06)
    s.steps(((8.3, -1.7), (8.3, 1.7)), 0.5, w=3.3, top=0.55, n=4)
    # Bronzed/gilded gable crosses (crosses, not spires) at each apex.
    for u, v, along_v in ((7.0, 0, True), (-3.2, 0, True),
                          (3.45, 4.13, False), (3.45, -4.13, False)):
        s.box(u - 0.06, u + 0.06, v - 0.06, v + 0.06, TOTAL - 0.1, TOTAL + 0.72, "accent")
        if along_v:
            s.box(u - 0.06, u + 0.06, v - 0.3, v + 0.3, TOTAL + 0.36, TOTAL + 0.5, "accent")
        else:
            s.box(u - 0.3, u + 0.3, v - 0.06, v + 0.06, TOTAL + 0.36, TOTAL + 0.5, "accent")
    # Large cross on the main east gable face above the porch (photo).
    s.box(7.1, 7.26, -0.07, 0.07, 4.15, 5.35, "accent")
    s.box(7.1, 7.26, -0.42, 0.42, 4.78, 4.92, "accent")

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.1 m / total 5.9 m at nomination scale; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
