#!/usr/bin/env python3
"""MANUAL bespoke: Hayward Lodge (15000216), main lodge only.
Read S7 (Text PDF pp.5-7) + photos/site plan embedded in Text PDF
pp.32-33,36-43,55-63 (Photos PDF is NPS not-digitized placeholder).
Evidence: one-story wood-frame lodge, irregular plan = central hexagonal
component (each side 16ft) + two 40ft rectangular gable-roofed wings
extending WNW and ENE covering two north-facing hexagon sections;
narrow faux-log siding with alternating notched corner ends; red fish-scale
asphalt shingle roof, open eaves/plain fascia; flagpole at hexagon peak;
interior brick chimney through north slope of east wing; steel stove pipes
in south slopes of both wings; north wall at grade, south wall ~5ft above
bank; wooden deck along entire south elevation + around east end, log
columns + 2x4 railing, stairs at deck ends; north hexagon double doors,
east-wing single entry + 3 six-light hopper windows, west-wing north
4 openings (westmost boarded); south hexagon ribbon of 6 twelve-light
hopper sash, SW/SE hexagon faces each entry + 2 paired twelve-light
windows; east wing south 3 windows + entry near east end; west wing south
3 casements; east end central 6x6 sliding window; west end blank.
Other contributing buildings (ice house, outhouse, wood shed, generator
shed) + noncontributing vault toilet are separate resources, NOT modeled.
FOOTPRINT: OSM polygon named "Wood's Cabin", simplified chevron incl.
deck, 35.2x19.6m, no hexagon notch. Model is evidence form (hexagon +
wings at footprint wing angles 165/40deg) rooted inside it, flagged.
Heights by photo proportion (Overture area-default 5.0/9.68 rejected):
wing eave 3.9, wing ridge 6.0, hexagon eave 4.3, hexagon peak 7.1.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'88ad4d15-5888-4828-8c7b-b57d358d5189','version':1,
  'outline':[[-114.2447896,46.0654478],[-114.2448171,46.0653714],[-114.2444946,46.0653155],[-114.2444724,46.0653769],[-114.244361,46.0654648],[-114.2444074,46.0654932],[-114.2444974,46.0654222],[-114.2446252,46.0654193],[-114.2447896,46.0654478]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "15000216", "88ad4d15-5888-4828-8c7b-b57d358d5189"
C = (1.5, -1.5); S = 4.88  # hexagon centre, side (16ft)
def add(a, b): return [a[0]+b[0], a[1]+b[1]]
def mul(a, k): return [a[0]*k, a[1]*k]
def dirv(deg): r = math.radians(deg); return [math.cos(r), math.sin(r)]
# hexagon vertices E,NE,NW,W,SW,SE (flat north/south faces)
HEX = [add(C, mul(dirv(a), S)) for a in (0, 60, 120, 180, 240, 300)]
EAVE_W, RIDGE_W, EAVE_H, PEAK_H, FLOOR = 3.9, 6.0, 4.3, 7.1, 0.75

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def wall(a, bb, h, inside, mat="wall", h0=FLOOR, off=0.0):
        B.c = tuple(inside); B.wall(a, bb, h, mat, h0, off)
    def rect(a, bb, t, w, h0, h1, inside, mat="accent", trim=True, mull=1):
        B.c = tuple(inside); B.rect(a, bb, t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def door(a, bb, t, inside, w=1.0):
        B.c = tuple(inside); B.door(a, bb, t, w=w, h0=FLOOR+0.05, h1=FLOOR+2.15, transom=False)
    def boxat(c, w, d, h0, h1, mat="wall", yaw=0.0):
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=yaw)
    # ---- wings ----
    wings = {}
    for name, ang in (("west", 165), ("east", 40)):
        d = dirv(ang); n = [-d[1], d[0]]  # left normal (north side for east wing)
        if name == "west": n = [d[1], -d[0]]  # north side
        hw, L0, L1 = 3.5, 2.0, 16.5
        def pt(along, side, d=d, n=n): return add(C, add(mul(d, along), mul(n, side)))
        corners = {"n0": pt(L0, hw), "n1": pt(L1, hw), "s1": pt(L1, -hw), "s0": pt(L0, -hw)}
        wings[name] = (d, n, pt, corners)
        mid = pt(9, 0)
        wall(corners["n0"], corners["n1"], EAVE_W, mid)       # north long wall
        wall(corners["s1"], corners["s0"], EAVE_W, mid)       # south long wall
        wall(corners["n1"], corners["s1"], EAVE_W, mid)       # end wall
        # gable roof: ridge along wing axis, overhang all round
        ov = 0.45
        rn0, rn1 = pt(L0-0.3, hw+ov), pt(L1+ov, hw+ov)
        rs0, rs1 = pt(L0-0.3, -hw-ov), pt(L1+ov, -hw-ov)
        B.roof_quad("roof", (rn0, EAVE_W), (rn1, EAVE_W), (pt(L1+ov, 0), RIDGE_W), (pt(L0-0.3, 0), RIDGE_W))
        B.roof_quad("roof", (rs1, EAVE_W), (rs0, EAVE_W), (pt(L0-0.3, 0), RIDGE_W), (pt(L1+ov, 0), RIDGE_W))
        g.triangle("wall", P(corners["n1"], EAVE_W), P(corners["s1"], EAVE_W), P(pt(L1, 0), RIDGE_W))
        # foundation posts under south edge
        for along in (5, 8, 11, 14, 16):
            boxat(pt(along, -hw+0.25), 0.28, 0.28, 0, FLOOR, "trim")
    # ---- central hexagon ----
    for i in range(6):
        wall(HEX[i], HEX[(i+1) % 6], EAVE_H, C)
    # pyramidal hexagon roof with overhang, flagpole at peak
    hexo = [add(C, mul([p[0]-C[0], p[1]-C[1]], 1.10)) for p in HEX]
    for i in range(6):
        g.triangle("roof", P(hexo[i], EAVE_H), P(hexo[(i+1) % 6], EAVE_H), P(list(C), PEAK_H))
    g.cylinder("accent", [C[0], PEAK_H-0.2, -C[1]], 0.035, 2.8, segments=8)
    # notched faux-log corner ends on hexagon + wing ends
    for p in HEX + [wings["west"][3]["n1"], wings["west"][3]["s1"],
                    wings["east"][3]["n1"], wings["east"][3]["s1"]]:
        for i in range(6):
            h = FLOOR + 0.15 + i*0.52
            boxat(p, 0.55 if i % 2 else 0.30, 0.30 if i % 2 else 0.55, h, h+0.34, "wall")
    # ---- south deck: slabs + railing along south faces ----
    def deck(a, bb, inside):
        # outward normal away from inside point
        d = [bb[0]-a[0], bb[1]-a[1]]; L = math.hypot(*d); d = [d[0]/L, d[1]/L]
        n = [d[1], -d[0]]; mid = [(a[0]+bb[0])/2, (a[1]+bb[1])/2]
        if (mid[0]-inside[0])*n[0] + (mid[1]-inside[1])*n[1] < 0: n = [-n[0], -n[1]]
        wdt = 2.1
        a2, b2 = add(a, mul(n, wdt)), add(bb, mul(n, wdt))
        g.quad("wall", P(a, FLOOR), P(bb, FLOOR), P(b2, FLOOR), P(a2, FLOOR), u=4, v=1, normal=[0, 1, 0])
        B.c = tuple(inside); B.wall(a2, b2, FLOOR, "wall", 0.05, 0)  # skirt/fascia
        # railing: top rail segments + log columns
        steps = max(2, int(L/1.6))
        for i in range(steps+1):
            p = add(a2, mul([b2[0]-a2[0], b2[1]-a2[1]], i/steps))
            g.cylinder("wall", [p[0], FLOOR, -p[1]], 0.09, 0.95, segments=8)
        yaw = math.atan2(-d[1], d[0])
        boxat([(a2[0]+b2[0])/2, (a2[1]+b2[1])/2], L, 0.09, FLOOR+0.88, FLOOR+0.98, "wall", yaw)
        boxat([(a2[0]+b2[0])/2, (a2[1]+b2[1])/2], L, 0.07, FLOOR+0.45, FLOOR+0.53, "wall", yaw)
    dw, de = wings["west"], wings["east"]
    deck(dw[3]["s1"], dw[3]["s0"], dw[2](9, 0))
    deck(HEX[3], HEX[4], C); deck(HEX[4], HEX[5], C); deck(HEX[5], HEX[0], C)
    deck(de[3]["s0"], de[3]["s1"], de[2](9, 0))
    deck(de[3]["s1"], de[3]["n1"], de[2](9, 0))  # around east end
    # ---- fenestration (S7 counts) ----
    # hexagon north: main double doors
    door(HEX[2], HEX[1], 0.5, C, w=1.7)
    # hexagon south: ribbon of six twelve-light hopper sash
    rect(HEX[4], HEX[5], 0.5, 4.3, FLOOR+1.15, FLOOR+2.25, C, mull=5)
    # SW / SE hexagon faces: entry near wing junction + two paired windows
    for a, bb in ((HEX[3], HEX[4]), (HEX[5], HEX[0])):
        door(a, bb, 0.16, C, w=0.95)
        rect(a, bb, 0.52, 1.5, FLOOR+1.1, FLOOR+2.25, C, mull=1)
        rect(a, bb, 0.84, 1.5, FLOOR+1.1, FLOOR+2.25, C, mull=1)
    # east wing north: single entry near hexagon + 3 hopper windows
    en = (de[3]["n0"], de[3]["n1"]); emid = de[2](9, 0)
    door(en[0], en[1], 0.10, emid, w=0.95)
    for t in (0.38, 0.62, 0.86):
        rect(en[0], en[1], t, 1.15, FLOOR+1.2, FLOOR+2.3, emid, mull=2)
    # west wing north: 4 openings, westmost (far end) boarded
    wn = (dw[3]["n0"], dw[3]["n1"]); wmid = dw[2](9, 0)
    for t in (0.22, 0.46, 0.70):
        rect(wn[0], wn[1], t, 1.15, FLOOR+1.2, FLOOR+2.3, wmid, mull=2)
    rect(wn[0], wn[1], 0.93, 1.15, FLOOR+1.2, FLOOR+2.3, wmid, mat="trim", trim=False, mull=0)
    # east wing south: 3 windows + entry near east end
    es = (de[3]["s1"], de[3]["s0"])
    for t in (0.30, 0.52, 0.74):
        rect(es[0], es[1], t, 1.25, FLOOR+1.1, FLOOR+2.3, emid, mull=2)
    door(es[0], es[1], 0.10, emid, w=0.95)
    # west wing south: 3 casement windows
    ws = (dw[3]["s1"], dw[3]["s0"])
    for t in (0.28, 0.52, 0.76):
        rect(ws[0], ws[1], t, 1.25, FLOOR+1.1, FLOOR+2.3, wmid, mull=2)
    # east end central sliding window; west end blank (S7)
    rect(de[3]["n1"], de[3]["s1"], 0.5, 1.8, FLOOR+1.15, FLOOR+2.25, emid, mull=1)
    # brick chimney through east wing north slope + stove pipes south slopes
    ch = de[2](8.5, 1.6); boxat(ch, 0.75, 0.75, 4.6, 6.35, "wall")
    boxat(ch, 0.92, 0.92, 6.2, 6.35, "trim")
    for wg in (dw, de):
        sp = wg[2](11.5, -1.5)
        g.cylinder("accent", [sp[0], 4.7, -sp[1]], 0.09, 1.15, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hayward Lodge", GERS, B,
      [0.45, 0.32, 0.20, 1], [0.55, 0.22, 0.16, 1], [0.15, 0.18, 0.20, 1],
      4.0, PEAK_H,
      "Manual bespoke from S7 + Text-PDF site plan/photos pp.32-33,36-43 viewed (Photos PDF placeholder). "
      "Central hexagon (16ft sides, pyramidal red fish-scale roof, flagpole) + two 40ft gable wings WNW/ENE, faux-log siding, "
      "south deck w/ log-column railing wrapping east end, S7 window/door counts per elevation, brick chimney east wing, stove pipes. "
      "Eave ~4.0m, peak 7.1m by photo proportion (Overture 5.0/9.68 area-default rejected). OSM footprint is simplified chevron "
      "incl deck named Wood's Cabin; evidence form rooted inside, mismatch flagged. Ancillary contributing buildings not modeled. "
      "No generator, no photo textures.", texture="clapboard")
