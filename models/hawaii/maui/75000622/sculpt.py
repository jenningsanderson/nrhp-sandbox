#!/usr/bin/env python3
"""Kaahumanu Church (75000622). Evidence read/seen: large blue-stone church, walls >2 ft, high-pitched gable no overhang, wood clapboard gable ends with single window front/rear, four bays deep each with tall Gothic window, two-stage battered buttresses + diagonal corner buttresses with rusticated quoins, open entry porch with small gable/three columns/Gothic arch, elaborate three-stage wooden belfry (square, clock three sides, octagonal louvered, octagonal hip + high spire capped by sphere), plaster exterior. Match: nearest 2e75356b (416 m2 merged, axis NE-SW matching Photo 1 facing southwest from S. High St); d64b733f (30.7x20.1 m plain rectangle 46 m W) rejected as too wide/plain for the nave. Frame u 35 deg NE to front, v NW.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "75000622"; NAME = "Kaahumanu Church"
GERS = "2e75356b-bd9c-4311-9103-b671a618e26b"
FOOTPRINTS=[
 {'gersId': '2e75356b-bd9c-4311-9103-b671a618e26b', 'version': 1, 'outline': [[-156.4975154, 20.8934537], [-156.4975499, 20.8934992], [-156.497623, 20.893451], [-156.4975747, 20.8933871], [-156.4974912, 20.8934422], [-156.4974625, 20.8934043], [-156.4973807, 20.8934583], [-156.4973967, 20.8934794], [-156.4973751, 20.8934937], [-156.4973531, 20.8934646], [-156.4972973, 20.8935013], [-156.4972801, 20.8934785], [-156.4971986, 20.8935322], [-156.4972186, 20.8935587], [-156.4971992, 20.8935715], [-156.4972427, 20.8936292], [-156.497264, 20.8936151], [-156.4972807, 20.8936372], [-156.4974123, 20.8935505], [-156.4973889, 20.8935194], [-156.4974251, 20.8934955], [-156.497434, 20.8935074], [-156.4975154, 20.8934537]]},
]
ANG = 35; EAVE = 5.2; TOTAL = 9.2
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.3, 0.3, 0.32, 1]
ACCENT = [0.18, 0.18, 0.2, 1]; TEXTURE = "stucco"
ANCHOR = (-156.49738017272728, 20.89350590909091)
WKB = "0103000000010000001700000034886aa5eb8f63c07dfdb561b9e434401994c4edeb8f63c08e00135dbce4344099d71187ec8f63c018946934b9e4344025fac621ec8f63c0152b5904b5e434408841aa72eb8f63c0c5ddc5a0b8e43440910f7a36eb8f63c0149bea24b6e434402c05ee8aea8f63c0fad6e2aeb9e434406df47bacea8f63c053a6e210bbe43440088b2f7fea8f63c09aaecc00bce434400e620c51ea8f63c03c229518bae4344074fc06dce98f63c0f96e4e80bce4344074cef4b7e98f63c0dc2dc901bbe43440bed3090de98f63c045ecb886bee43440d03efb36e98f63c0688e5143c0e434401ef34b0ee98f63c03e23111ac1e4344097d58569e98f63c02ac01ce2c4e434404d2f3196e98f63c037b68df5c3e43440d3ed36b9e98f63c0307d5468c5e434401a2433cdea8f63c00fd3beb9bfe43440975c209cea8f63c06f57f9afbde43440b4160be8ea8f63c0889fff1ebce43440643db5faea8f63c0e7bba5e6bce4344034886aa5eb8f63c07dfdb561b9e43440"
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
    # Stone nave inside the footprint's church rectangle (u 0..17,
    # v -5.5..6.0), steep gable axis u, NE front at u=17. Low annex/
    # connector blocks fill the merged SW footprint; their identity is
    # unverified and flagged, not asserted as part of the church.
    s.walls(0.0, 17.0, -5.5, 6.0, 0, EAVE, sides="NESW")
    s.roof_gable(0.0, 17.0, -5.5, 6.0, EAVE, TOTAL, axis="u", over=0.25, gable="trim")
    s.walls(-23.0, -13.0, 1.0, 9.2, 0, 2.9, sides="NESW")  # SW annex in footprint
    s.roof_hip(-23.0, -13.0, 1.0, 9.2, 2.9, 4.0, inset=3.4, over=0.4)
    s.walls(-13.0, 0.0, -2.0, 5.0, 0, 2.7, sides="NESW")   # connector in footprint
    s.roof_hip(-13.0, 0.0, -2.0, 5.0, 2.7, 3.7, inset=3.0, over=0.4)
    # Four bays, tall Gothic windows both sides at regular rhythm.
    for seg_ in (((0.0, -5.5), (17.0, -5.5)), ((17.0, 6.0), (0.0, 6.0))):
        for t in (0.125, 0.375, 0.625, 0.875):
            s.win(seg_, t, 1.1, 1.4, 4.6, "gothic")
    front = ((17.0, -5.5), (17.0, 6.0))
    s.win(front, 0.5, 0.95, 5.7, 7.5, "gothic")           # front gable window
    s.win(front, 0.5, 1.7, 0.5, 3.3, "door")
    rear = ((0.0, 6.0), (0.0, -5.5))
    s.win(rear, 0.5, 0.95, 5.7, 7.5, "gothic")
    for u in (0.0, 4.25, 8.5, 12.75, 17.0):               # two-stage buttresses
        for v in (-5.82, 6.32):
            s.box(u - 0.45, u + 0.45, v - 0.34, v + 0.34, 0, 2.6, "wall")
            s.box(u - 0.34, u + 0.34, v - 0.26, v + 0.26, 2.6, 4.4, "wall")
    # Open entry porch: platform, entry steps, three columns, small gable
    # with a Gothic arch opening in its wood gable. No solid side walls.
    s.box(17.0, 19.6, -2.2, 2.7, 0, 0.35, "trim")
    for i in range(3):
        s.box(18.55 + i * 0.35, 19.6, -1.1, 1.6, 0.35, 0.72 - i * 0.12, "trim")
    for v in (-1.9, 0.25, 2.4):
        s.column(19.45, v, 0.35, 3.6, r=0.12, mat="trim")
    s.roof_gable(17.0, 19.6, -2.2, 2.7, 3.6, 5.4, axis="u", over=0.3, gable="trim")
    porch_front = ((19.6, -2.2), (19.6, 2.7))
    s.win(porch_front, 0.5, 1.05, 3.75, 5.05, "gothic")   # arch cut in porch gable
    annex = ((-23.0, 1.0), (-13.0, 1.0))
    for t in (0.2, 0.5, 0.8):
        s.win(annex, t, 1.1, 0.9, 2.4)
    # Three-stage wooden belfry: square stage, smaller clock stage with
    # modest faces, octagonal louvered stage, low hip pierced by a tall
    # slender spire capped by a sphere.
    s.band(0.0, 17.0, -5.5, 6.0, 4.95, 5.2, mat="trim", off=0.14)
    s.walls(13.3, 16.9, -1.55, 2.05, 6.4, 11.2, mat="trim", sides="NESW")
    for u, v in ((13.3, -1.55), (13.3, 2.05), (16.9, -1.55), (16.9, 2.05)):
        s.box(u - 0.18, u + 0.18, v - 0.18, v + 0.18, 6.4, 11.2, "trim")
    s.roof_hip(13.3, 16.9, -1.55, 2.05, 11.2, 12.0, inset=1.5, over=0.45, mat="roof")
    s.walls(13.85, 16.35, -1.0, 1.5, 12.0, 14.5, mat="trim", sides="NESW")
    for seg_ in (((13.85, -1.0), (16.35, -1.0)), ((16.35, 1.5), (13.85, 1.5)),
                 ((16.35, -1.0), (16.35, 1.5))):
        s.win(seg_, 0.5, 1.05, 12.7, 13.9, "disc")         # clock faces, three sides
    s.roof_hip(13.85, 16.35, -1.0, 1.5, 14.5, 15.25, inset=1.1, over=0.4, mat="roof")
    s.cyl(15.1, 0.25, 0.9, 15.25, 17.7, mat="trim", seg=8)  # octagonal louvered stage
    for du, dv in ((0.88, 0), (-0.88, 0), (0, 0.88), (0, -0.88)):
        s.box(15.1 + du - 0.18, 15.1 + du + 0.18, 0.25 + dv - 0.18, 0.25 + dv + 0.18,
              15.65, 17.3, "accent")
    s.cone(15.1, 0.25, 1.2, 17.7, 18.4, mat="roof", seg=8)   # low octagonal hip
    s.cone(15.1, 0.25, 0.55, 18.3, 23.5, mat="roof", seg=8)  # tall slender spire
    s.cyl(15.1, 0.25, 0.16, 23.5, 23.82, mat="accent", seg=8)  # sphere cap (approx)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Nave eave 5.2 m / ridge 9.2 m, belfry spire to 23.8 m, from Photo 1 proportion; no Overture height.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "PENDING-JUDGE; merged footprint (church+annex/connector), annex identity unverified"}))
