#!/usr/bin/env python3
"""Honolulu Academy of Arts (72000415). Evidence: One- and two-story stone-wall museum, textured white plastered walls, columned entrance lanai, dominating high-pitched tile roof, interior arranged around five open courts surrounded by exhibit galleries (Spanish/Chinese influences), wide lanais, 1960 wing added mauka-ewa corner for education offices/lecture halls, otherwise original form. Photos viewed: Beretania front behind hedge/lawn, entrance lanai close with stone piers, tile roof overhang, lattice window (B/W).
Match: Score 90 point-in-footprint, candidate named The Honolulu Museum of Art (successor name), area 6553 m2, OBB 74.5x131.5 m. Outline is the whole museum complex solid over its five courts, including 1960 wing; modelled as stepped gallery wings following outline rectangles with pitched tile roofs, entrance lanai on SW long side (u=-39.6) where NRHP point sits.
Local frame u at 68 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "72000415"; NAME = "Honolulu Academy of Arts"
GERS = "0329f30f-df0f-4745-b9da-fb62038ab04b"
FOOTPRINTS=[
 {'gersId': '0329f30f-df0f-4745-b9da-fb62038ab04b', 'version': 2, 'outline': [[-157.8485636, 21.3044649], [-157.8485799, 21.3044257], [-157.8487644, 21.3044926], [-157.848744, 21.3045414], [-157.8490167, 21.3046402], [-157.8491384, 21.3043488], [-157.8490208, 21.3043062], [-157.8491246, 21.3040576], [-157.8488768, 21.3039678], [-157.8489124, 21.3038824], [-157.8486922, 21.3038026], [-157.8484927, 21.3037302], [-157.848452, 21.3038277], [-157.8482006, 21.3037366], [-157.8481452, 21.3038693], [-157.8480112, 21.3038207], [-157.8479515, 21.3039635], [-157.8480798, 21.30401], [-157.8480165, 21.3041615], [-157.8478771, 21.304111], [-157.847839, 21.3042023], [-157.8485636, 21.3044649]]},
]
ANG = 68; EAVE = 6.5; TOTAL = 11.0
WALL = [0.93, 0.91, 0.86, 1]; ROOF = [0.55, 0.32, 0.22, 1]
ACCENT = [0.2, 0.22, 0.2, 1]; TEXTURE = "stucco"
ANCHOR = (-157.84849997142857, 21.304112523809525)
WKB = "010300000006000000160000006fd2d96e27bb63c0a8476469f14d354060d1089127bb63c0d98fb9d7ee4d35404a80f51329bb63c0bfdf1e3af34d3540a4552de928bb63c02f47d96cf64d3540400812252bbb63c0020c70e6fc4d3540e3384b242cbb63c0ac938ecde94d3540f633ab2d2bbb63c054f8d802e74d354055675a072cbb63c0aa1908b8d64d3540a9caadff29bb63c07d0970d5d04d35406765564a2abb63c07ad4a93ccb4d3540d96b8b7c28bb63c09570d701c64d3540a2ac29da26bb63c0bbce2b43c14d35403a07cf8426bb63c0701ef3a6c74d354053ae957524bb63c026998baec14d35404d08670124bb63c027c2e160ca4d3540895462e822bb63c00b598231c74d354003232f6b22bb63c07dad4b8dd04d3540beac3f7823bb63c02fa86f99d34d3540fdbe7ff322bb63c0ca332f87dd4d3540e0f027cf21bb63c0965aef37da4d3540bf28417f21bb63c034deb133e04d35406fd2d96e27bb63c0a8476469f14d3540050000006783a7eb24bb63c0fcee0c09ce4d3540badd263725bb63c082412d61c84d35402ee983c025bb63c03f7a79f0c94d3540db8e047525bb63c090a8ab96cf4d35406783a7eb24bb63c0fcee0c09ce4d35400700000010b3976d27bb63c043c13170e54d354044824ead23bb63c00d2f2d8fda4d35400e6cf01924bb63c0353dcd6ed24d354096bcf03926bb63c0382adc97d84d3540d52a55fd25bb63c006668522dd4d3540180b9e9d27bb63c00f8ccdd8e14d354010b3976d27bb63c043c13170e54d3540050000008f0dee1828bb63c0dfb6007ed74d3540febd6fd726bb63c05e8830d9d34d3540cb9e043627bb63c0689192c3cc4d3540429eb87728bb63c0e9bf6268d04d35408f0dee1828bb63c0dfb6007ed74d354005000000dff714a529bb63c0a5486359d54d354008d04ab52abb63c026bfea6dd84d3540942012742abb63c0954e7f51dd4d35406b48dc6329bb63c0ea584a3bda4d3540dff714a529bb63c0a5486359d54d3540050000004e4c721b28bb63c017f950fdde4d3540bbae04f728bb63c0f2bad97ae14d35403fbece9728bb63c00c2c369ce84d3540ecab06bc27bb63c05be95a20e64d35404e4c721b28bb63c017f950fdde4d3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def massing(s):
    # Galleries around five OPEN courts (Sec.7): the solid outline is
    # built as perimeter gallery wings plus four cross-gallery bars, so
    # the court zone (u -11..13, v -28..25) is five distinct unroofed
    # voids, not one roofed slab. Court/bar arrangement is inferred --
    # the outline carries no court voids (see README). High-pitched tile
    # roofs with deep overhangs, per text/photos.
    s.walls(-27, -11, -44, 41, 0, 6.5)                 # SW gallery wing
    s.roof_gable(-27, -11, -44, 41, 6.5, 10.6, axis="v", over=0.8)
    s.walls(13, 29, -44, 41, 0, 6.5)                   # NE gallery wing
    s.roof_gable(13, 29, -44, 41, 6.5, 10.6, axis="v", over=0.8)
    s.walls(-11, 13, -44, -28, 0, 6.5)                 # SE connector gallery
    s.roof_gable(-11, 13, -44, -28, 6.5, 10.2, axis="u", over=0.8)
    s.walls(-11, 13, 25, 41, 0, 6.5)                   # NW connector gallery
    s.roof_gable(-11, 13, 25, 41, 6.5, 10.2, axis="u", over=0.8)
    for v0, v1 in ((-20, -15), (-9, -4), (2, 7), (13, 18)):  # cross galleries
        s.walls(-11, 13, v0, v1, 0, 5.6)
        s.roof_gable(-11, 13, v0, v1, 5.6, 8.8, axis="u", over=0.7)
    s.box(-11, 13, -28, 25, 0, 0.12, "trim")           # open court floors
    s.walls(-39.6, -27, -16, 30, 0, 4.4)               # entrance lanai wing
    s.roof_shed_u(-39.6, -27, -16, 30, 4.4, 6.6, over=0.8)
    s.walls(-29, 34, 41, 58, 0, 6.5)                   # NW galleries
    s.roof_gable(-29, 34, 41, 58, 6.5, 10.8, axis="u", over=0.8)
    s.walls(-0.6, 34, 58, 71.5, 0, 7.0)                # far NW block
    s.roof_gable(-0.6, 34, 58, 71.5, 7.0, 11.0, axis="v", over=0.8)
    s.walls(-11, 6, -60, -44, 0, 5.2)                  # SE protrusion
    s.roof_gable(-11, 6, -60, -44, 5.2, 8.4, axis="u", over=0.7)
    # 1960 mauka-ewa wing differentiated: plainer trim walls, lower and
    # shallower roof than the 1927 galleries (location inferred, README).
    s.walls(24, 35, -60, -44, 0, 5.2, mat="trim")
    s.roof_gable(24, 35, -60, -44, 5.2, 7.0, axis="v", over=0.4)
    s.walls(-39.6, -27, 30, 41, 0, 5.0)                # link to NW galleries
    s.roof_shed_u(-39.6, -27, 30, 41, 5.0, 6.8, over=0.7)

def openings(s):
    front = ((-39.6, -16), (-39.6, 30))
    s.win(front, 0.5, 3.4, 0, 3.6, "door")             # entrance
    for t in (0.08, 0.19, 0.3, 0.41, 0.59, 0.7, 0.81, 0.92):
        s.win(front, t, 1.6, 1.0, 3.2)                 # lattice windows
    # Regular gallery openings on street-facing walls.
    for seg in (((-27, -44), (29, -44)), ((29, 41), (-27, 41)),
                ((-29, 58), (34, 58)), ((34, -60), (34, 71.5))):
        for i in range(10):
            s.win(seg, (i + 0.5) / 10, 1.5, 1.6, 4.6)
    for seg in (((-11, -60), (6, -60)), ((24, -60), (35, -60))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.5, 1.2, 3.8)
    # Court-facing gallery openings: regular dark lattice panels proud of
    # the inner gallery walls (thin boxes, so they face into the courts),
    # with a pale centre mullion. West/east wings every 6 m; cross
    # galleries on both court faces.
    for v in range(-25, 24, 6):
        s.box(-11, -10.8, v - 0.75, v + 0.75, 1.6, 4.4, "accent")
        s.box(-10.82, -10.74, v - 0.06, v + 0.06, 1.6, 4.4, "trim")
        s.box(12.8, 13, v - 0.75, v + 0.75, 1.6, 4.4, "accent")
        s.box(12.74, 12.82, v - 0.06, v + 0.06, 1.6, 4.4, "trim")
    for v0, v1 in ((-20, -15), (-9, -4), (2, 7), (13, 18)):
        for u in (-7, 0, 7):
            s.box(u - 0.75, u + 0.75, v0 - 0.2, v0, 1.4, 4.0, "accent")
            s.box(u - 0.75, u + 0.75, v1, v1 + 0.2, 1.4, 4.0, "accent")

def materials(s):
    # Columned entrance lanai: heavy stone piers with regular arched
    # openings between them under the tile overhang (front/court photos).
    piers = [-13, -6, 1, 8, 15, 22, 28]
    for v in piers:
        s.box(-41.0, -39.6, v - 0.5, v + 0.5, 0, 4.4, "trim")
    s.box(-41.2, -39.5, -16, 30, 4.15, 4.6, "trim")    # lanai beam
    arch_seg = ((-40.2, -16), (-40.2, 30))
    for v in [(piers[i] + piers[i + 1]) / 2 for i in range(len(piers) - 1)]:
        s.win(arch_seg, (v + 16) / 46, 3.4, 0.6, 4.1, "arch")
    s.steps(((-39.6, -16), (-39.6, 30)), 0.5, w=6.0, top=0.7, n=4)
    s.band(-27, 29, -44, 41, 0, 0.7, mat="trim", off=0.07)   # stone plinth
    s.band(-39.6, -27, -16, 30, 0, 0.6, mat="trim", off=0.07)
    # No roof finials/vents: none are evidenced in text or photos.

def build():
    s = UVSculptor(PTS, T, _th)
    massing(s); openings(s); materials(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.5 m / total 11.0 m (high-pitched tile roofs); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
