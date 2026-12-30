#!/usr/bin/env python3
"""MANUAL bespoke model: Fergus County High School (85001409).

Read nomination physical description (.cache-nrhp-text/85001409.txt;
inventory form, no Section 7) + viewed Photos PDF pp.1,3. NOT generic;
no photo textures.
Evidence: complex covers one city block (auditorium, gymnasium, heating
plant, main 2-story classroom area) integrated as large flat-roof
2-story rectangular mass, brow of hill overlooking Sixth Avenue South,
common-bond dark brick (Lewistown Brick & Tile) on cut sandstone/concrete
foundation, symmetrical entrance facade: center 3 bays, two-story
pilasters, large arched opening first floor each bay, sloped coping
suggestive of pediment above, bricked-in two-story end bays with pilasters
around bricked arch, field of double-hung windows serving classrooms both
floors, entablature all around (projected terra-cotta cornice, brick
frieze with square terra-cotta accents, narrow terra-cotta string
course), Doric capitals at giant-order pilasters, cartouches below
entablature in bricked end bays front/back, brick parapet with terra-
cotta coping, articulated corners, one-story cut-stone lower entrance
with incised lintel, classroom windows wood 1/1 ganged 3-4, soldier
brick heads first floor / terra-cotta heads second, sandstone sills,
archivolts soldier-over-rowlock, fanlight over northwest entrance doors,
large concrete chimney between gymnasium and classroom buildings.
MATCH CONFLICT (labeled, coordinator review): manifest GERS
2199c384... is a 13x14 m house-class diamond ~100 m from the school
complex and cannot be this building. Model uses Overture cache building
67446062-d961-41e6-bc69-90399d5e176b (OSM w192633856, 76 m NW facade,
height 8.77 m) - the block-scale complex at 412 6th Ave S. NW facade =
entrance facade ('northwest entrance doors', photo p.1).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'2199c384-9af2-4eea-8226-d04ffadd5f39','version':2,
  'outline':[[-109.42652,47.06024],[-109.426398,47.060323],[-109.42653,47.060414],[-109.426652,47.060331],[-109.42652,47.06024]]},
 {'gersId':'67446062-d961-41e6-bc69-90399d5e176b','version':2,
  'outline':[[-109.4275252,47.061039],[-109.4275939,47.0609931],[-109.427511,47.0609356],[-109.4274418,47.0609818],[-109.427157,47.0607839],[-109.4268679,47.0609771],[-109.4270562,47.0611079],[-109.4269685,47.0611664],[-109.4267717,47.0610297],[-109.4264289,47.0612587],[-109.4269461,47.061618],[-109.4276662,47.0611369],[-109.4275252,47.061039]]},
]
footprints.use(FOOTPRINTS)

REF = "85001409"
GERS_MANIFEST = "2199c384-9af2-4eea-8226-d04ffadd5f39"
GERS_USED = "67446062-d961-41e6-bc69-90399d5e176b"
H = 8.8            # parapet, Overture height 8.77 for corrected building
FOUND = 1.3        # cut sandstone foundation (photo p.3)

def build():
    pts, _ = footprint(GERS_USED)
    B = Builder(pts)
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        B.wall(a, b, FOUND, "roof", 0.0, 0.05)          # sandstone foundation
        B.wall(a, b, H, "wall", FOUND, 0.0)
        # entablature: string course, frieze, terra-cotta cornice, coping
        B.strip(a, b, 7.48, 7.62, "trim", 0.10)
        B.strip(a, b, 7.62, 7.98, "wall", 0.12)
        B.strip(a, b, 7.98, 8.28, "trim", 0.26)
        B.strip(a, b, H - 0.13, H, "trim", 0.14)
        # square terra-cotta frieze accents
        import math
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        count = max(1, int(L / 3.4))
        for k in range(count):
            B.rect(a, b, (k + 0.5) / count, 0.42, 7.70, 7.92, "trim", 0.16)
    B.roof_slab(pts, H - 0.35)

    def ganged(a, b, t, count=4):
        """Classroom windows ganged 3-4, both floors (text)."""
        w = count * 1.18
        B.window(a, b, t, w, 1.70, 4.30, mullions=count - 1)
        B.window(a, b, t, w, 4.95, 7.30, mullions=count - 1)
        B.rect(a, b, t, w + 0.2, 4.33, 4.49, "wall", 0.09)   # soldier head
        B.rect(a, b, t, w + 0.2, 7.33, 7.46, "trim", 0.09)   # terra-cotta head
    def end_bay(a, b, t):
        """Bricked-in two-story end bay: pilasters, bricked arch, cartouche."""
        import math
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        for dt in (-2.3 / L, 2.3 / L):
            B.pilaster(a, b, t + dt, 0.75, FOUND, 7.48, off=0.17)
        B.arch(a, b, t, 2.6, 1.6, 6.7, mat="wall")            # bricked arch
        B.disc(a, b, t, 0.85, 7.05, "trim", 0.12)             # cartouche

    # --- NW entrance facade: edge 10, 76 m (photo p.1) ---
    a, b = pts[10], pts[11]
    end_bay(a, b, 0.045); end_bay(a, b, 0.955)
    for t in (0.135, 0.225, 0.315, 0.685, 0.775, 0.865):
        ganged(a, b, t, 4)
    # center 3 arched bays, giant pilasters, pediment coping
    for t in (0.395, 0.465, 0.535, 0.605):
        B.pilaster(a, b, t, 0.8, FOUND, 7.48, off=0.19)
    for t in (0.43, 0.50, 0.57):
        B.arch(a, b, t, 2.7, 1.55, 4.65, mullion=True)
        B.window(a, b, t, 3.4, 5.05, 7.15, mullions=3)
    B.poly_on_face(a, b, 0.5, 17.5,
                   [(-0.5, H), (0.5, H), (0.0, H + 1.05)], "wall", 0.10)
    B.poly_on_face(a, b, 0.5, 17.9,
                   [(-0.5, H - 0.05), (0.5, H - 0.05), (0.0, H + 1.12)],
                   "trim", 0.05)
    # one-story cut-stone entrance box, incised lintel, fanlight doors
    import math
    nn, L = B.outward(a, b)
    mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
    d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
    yaw = math.atan2(-d[1], d[0])
    ec = [mid[0] + nn[0] * 1.7, mid[1] + nn[1] * 1.7]
    B.box_at(ec, [7.6, 3.55, 3.8], 1.78, mat="roof", yaw=yaw)     # stone box
    B.box_at(ec, [8.0, 0.28, 4.15], 3.68, mat="trim", yaw=yaw)   # coping
    ea = [ec[0] - d[0] * 3.8 + nn[0] * 1.92, ec[1] - d[1] * 3.8 + nn[1] * 1.92]
    eb = [ec[0] + d[0] * 3.8 + nn[0] * 1.92, ec[1] + d[1] * 3.8 + nn[1] * 1.92]
    B.door(ea, eb, 0.5, w=1.8, h0=0.18, h1=2.45, transom_h=0.5)
    B.rect(ea, eb, 0.5, 4.6, 2.95, 3.28, "trim", 0.08)           # lintel band
    B.steps(ea, eb, 0.5, w=3.0, top=0.18, nsteps=1)

    for t in (0.14, 0.23, 0.32, 0.68, 0.77, 0.86):
        B.window(a, b, t, 1.6, 0.35, 1.05, mullions=1)
    # --- NE end facade edge 9 (photo p.3 right): end arch + groups ---
    a, b = pts[9], pts[10]
    end_bay(a, b, 0.92)
    for t in (0.16, 0.38, 0.60):
        ganged(a, b, t, 4)
    # --- SW end + protrusion edges 11,0,1,2 ---
    ganged(pts[11], pts[0], 0.5, 3)
    B.window(pts[0], pts[1], 0.5, 1.4, 5.05, 7.15)
    ganged(pts[1], pts[2], 0.5, 3)
    B.window(pts[2], pts[3], 0.5, 1.4, 1.85, 3.95)
    # --- SW back facade edge 3: groups + end bay ---
    a, b = pts[3], pts[4]
    end_bay(a, b, 0.08)
    for t in (0.34, 0.58, 0.82):
        ganged(a, b, t, 4)
    # --- SE back edges 4 and 8: groups + bricked arches ---
    a, b = pts[4], pts[5]
    for t in (0.22, 0.50, 0.78):
        ganged(a, b, t, 4)
    a, b = pts[8], pts[9]
    end_bay(a, b, 0.90)
    for t in (0.18, 0.42, 0.66):
        ganged(a, b, t, 4)
    # --- notch / interstice edges 5,6,7: plainer windows ---
    for i in (5, 7):
        a, b = pts[i], pts[(i + 1) % n]
        for t in (0.28, 0.62):
            ganged(a, b, t, 3)
    B.window(pts[6], pts[7], 0.5, 1.6, 5.05, 7.15)
    # large concrete chimney in interstice (text)
    ch = [(pts[6][0] + pts[7][0]) / 2, (pts[6][1] + pts[7][1]) / 2 - 2.5]
    B.box_at(ch, [2.2, 11.2, 2.2], 5.6, mat="roof")
    B.box_at(ch, [2.6, 0.4, 2.6], 11.35, mat="trim")
    return B

def main():
    model = {"slug": REF, "name": "Fergus County High School",
             "nrhpRef": REF, "buildingId": GERS_USED, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.34, 0.20, 0.16, 1],    # impervious dark brick
             "roofColor": [0.42, 0.39, 0.35, 1],    # flat roof / stone-concrete base
             "accentColor": [0.20, 0.24, 0.28, 1],
             "eaveHeightM": 8.28, "totalHeightM": H + 1.05,
             "heightNote": "Manual model from nomination text+photos; manifest GERS footprint is a house-class diamond, model uses corrected Overture complex 67446062 (76m NW facade, height 8.77m), parapet 8.8m, pediment coping 9.65m."}
    return write_model(model, build())

if __name__ == "__main__":
    main()
