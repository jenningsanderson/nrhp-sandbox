#!/usr/bin/env python3
"""MANUAL bespoke HELD model: Gilman State Bank (83003993), Main St, Gilman.
Read Section 7 + Photos (north, south, west/long side). Evidence: 'corner of
Main and Center; one story rectangular brick, brick foundation, full basement,
Prairie School; measures 30 x 60 ft; primary facades north and east, red brick
corbelling vs pressed buff brick; south/west party walls low-fired brick plain;
pilasters red bases/crowns, red water table, red stringcourse, pressed metal
cornice egg-and-dart, parapet concrete coping; north entrance + two windows,
cast concrete sign THE GILMAN STATE BANK; east rear entrance, four evenly
spaced windows + one by rear entrance; large fixed pane + transom; basement
windows under north windows; flat roof, chimney rear south'.
Photo captions label long decorated side 'west' vs text 'east' -- modelled
east per Section 7, discrepancy flagged.
FOOTPRINT: HELD/UNMATCHED. Queue candidate dc11dee5 is 5.4x6.6 m h1.64 ruin;
6ad7c497 (164 m2) size-matches but sits in building cluster ~490 m south of
Gilman Main Street, where Waymarking GPS (47.513917,-112.360300) and OSM
Gilman Main Street place the bank; no Overture footprint within 198 m of that
point in cached extract. Do not force. Held model from nomination 30x60 ft
(9.14x18.29 m), parapet 5.4 m estimated from photos. North = +y.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF, GERS = "83003993", ""
W, L, H = 9.14, 18.29, 5.4   # 30 x 60 ft, parapet height est.

def build():
    x0, x1, y0, y1 = -W/2, W/2, -L/2, L/2
    B = Builder([[x0,y0],[x1,y0],[x1,y1],[x0,y1]])
    B.box("wall", x0, x1, y0, y1, 0, H-0.22)                    # buff pressed brick
    # plain low-fired party walls south + west (darker overlay)
    B.strip([x1,y0],[x0,y0], 0, H, "roof", 0.04)
    B.strip([x0,y0],[x0,y1], 0, H, "roof", 0.04)
    # flat roof inset + parapet coping + metal cornice + red stringcourse
    B.box("accent", x0+0.35, x1-0.35, y0+0.35, y1-0.35, H-0.25, H-0.05)
    for a, b in [([x0,y1],[x1,y1]),([x1,y1],[x1,y0]),([x1,y0],[x0,y0]),([x0,y0],[x0,y1])]:
        B.strip(a, b, H-0.18, H+0.08, "trim", 0.14)        # concrete coping
        B.strip(a, b, H-0.62, H-0.18, "trim", 0.18)        # pressed metal cornice
        B.strip(a, b, H-1.05, H-0.78, "roof", 0.1)         # red stringcourse
        B.strip(a, b, 0.55, 0.95, "roof", 0.1)             # red water table
    # sign band north (cast concrete, text not modelled as geometry)
    B.strip([x0,y1],[x1,y1], 4.15, 4.75, "trim", 0.12)
    B.strip([x0+0.7,y1],[x1-0.7,y1], 4.32, 4.58, "accent", 0.16)  # sign lettering band
    # pilasters north + east with red bases/crowns (roof mat = red brick)
    def pilaster(a, b, t):
        B.rect(a, b, t, 0.62, 0.95, 4.15, mat="wall")
        B.rect(a, b, t, 0.78, 3.55, 4.15, mat="roof")
        B.rect(a, b, t, 0.78, 0.55, 1.25, mat="roof")
    N = ([x0,y1],[x1,y1]); E = ([x1,y1],[x1,y0])
    for t in (0.04, 0.36, 0.68, 0.97): pilaster(N[0], N[1], t)
    for t in (0.03, 0.22, 0.41, 0.60, 0.79, 0.97): pilaster(E[0], E[1], t)
    # north: two large fixed+transom windows west, entrance east, basement slits
    for t in (0.2, 0.52):
        B.rect(N[0], N[1], t, 1.55, 1.15, 3.55)
        B.rect(N[0], N[1], t, 1.55, 3.6, 4.05)
        B.rect(N[0], N[1], t, 1.1, 0.18, 0.52)
    B.door(N[0], N[1], 0.83, w=1.25, h0=0.35, h1=3.1)
    B.rect(N[0], N[1], 0.83, 1.25, 3.2, 3.95)
    B.steps(N[0], N[1], 0.83, w=1.9, top=0.35, n=2)
    # east: four evenly spaced windows + one by rear (south) entrance
    for t in (0.125, 0.315, 0.505, 0.695, 0.86):
        B.rect(E[0], E[1], t, 1.35, 1.15, 3.55)
        B.rect(E[0], E[1], t, 1.35, 3.6, 4.05)
    B.door(E[0], E[1], 0.95, w=1.05, h0=0.3, h1=2.9)
    # south rear: single small window (photo), chimney at rear
    B.rect([x1,y0],[x0,y0], 0.5, 0.85, 1.9, 3.3)
    B.chimney(0, y0+0.7, H-0.4, H+1.15, 0.75)
    return B

if __name__ == "__main__":
    B = build(); root = Path(__file__).resolve().parents[2]
    bm.facade_texture = plain_texture("brick")
    bm.OUT = root/"conflation/lewis-clark-test/held"; bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": REF, "name": "Gilman State Bank (held, unmatched)", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF",
             "photoPage": "", "photoPdfPage": 1, "wallColor": [0.78,0.66,0.48,1],
             "roofColor": [0.48,0.24,0.18,1], "accentColor": [0.15,0.18,0.20,1],
             "eaveHeightM": H, "totalHeightM": H+1.15,
             "heightNote": "HELD unmatched: no defensible Overture footprint (true Main St site ~490m north of NRHP point, no footprint within 198m in cache). Model from nomination 30x60ft, parapet 5.4m est. Buff brick, red corbelling."}
    print(REF, bm.write_gltf(model, B.g, b""))
