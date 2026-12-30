#!/usr/bin/env python3
"""MANUAL bespoke: First National Bank of Ekalaka and Rickard Hardware Store
Building (15000815), 1940 Streamline Moderne. Read S7 in full. Photos PDF is
NPS placeholder ("not yet been digitized", 1p) -- sculpted from TEXT ONLY,
labeled as such; no photo viewpoint exists to match.
Evidence (S7): one-story, faces southeast on Main St (text calls facade
"south", NE side "east", NW "north", SW "west"); west half bank, east half
hardware; structural clay tile block, white stucco (scored grid on west +
west 2/3 of south, unscored east storefront), glass block + black ceramic
tile framing entries/windows, concrete foundation, main rectangular block +
east storefront extension ~24ft north, almost flat roof slight north pitch,
parapet S/W/E with slight step inward at top, black paint parapet top, no
parapet north (gutters). South 3-bay: three broad slightly recessed openings
street level to ~3/4 height, middle bay off-center west = picture window in
glass-block surround, flanking entries, double row black tile at bottom
broken by doors; west entry inset single-light wood door, black tile sides/
double row top, glass block fills opening, letters above door; east entry
recessed arcaded, 1-light/1-panel door flanked by large canted aluminum
plate-glass windows, black tile border, shallow Moderne overhang curved
corners + stainless band, transom 4 rows glass block w/ lettering, tops align.
West: entry off-center north, single-light door, small flat metal awning on
chains, five tall windows (2 N of entry, 3 S) 15 rows x 7 glass blocks to
3/4 height, 4 small vents near top; extension west 1 fixed window offset S +
2 vents. East: 1 fixed window in addition, smaller high fixed window N end
of main, 2 vents. North main: no fenestration, 1 vent, gutter/drainpipe W;
extension north: single 1-light metal door, gutter/drainpipe.
Footprint (OSM, rot 41deg): main 13.8 wide (u NE) x 18.0 deep (v NW),
east extension 6.3 wide x 7.0 north -- matches S7 24ft extension. Height:
no Overture height; 4.3m parapet from 3/4-height openings over 2.2m doors.
Local: u=NE along facade, v=NW depth; facade v=-10.9, rear main v=7.15.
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
 {'gersId':'b1a01b05-cb7c-4f76-9ed9-07c0d90a1024','version':1,
  'outline':[[-104.5485375,45.8903632],[-104.5484345,45.8902805],[-104.5484053,45.8902981],[-104.5483351,45.8903405],[-104.5482997,45.8903619],[-104.5484661,45.8904955],[-104.5485122,45.8905324],[-104.5485734,45.8904955],[-104.5485139,45.8904477],[-104.5485874,45.8904033],[-104.5485375,45.8903632]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "15000815", "b1a01b05-cb7c-4f76-9ed9-07c0d90a1024"
ANG = math.radians(41)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
H = 4.3
OUT = [(-7.46,1.28),(-7.43,-10.85),(6.35,-10.92),(6.31,8.69),(6.29,14.11),
       (0.04,14.14),(0.05,7.13),(-7.47,7.16)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    for i in range(len(OUT)):
        a, bb = S(*OUT[i], *OUT[(i+1) % len(OUT)])
        B.wall(a, bb, 0.3, "roof", 0, 0.03)            # concrete foundation
        B.wall(a, bb, H, "wall", 0.3, 0)               # white stucco
        B.strip(a, bb, H-0.22, H, "accent", 0.07)      # black-painted parapet top
        B.strip(a, bb, H-0.42, H-0.22, "trim", 0.04)   # parapet step inward
    # almost-flat roof, slight north pitch: main + extension slabs below parapet
    for (u0, u1, v0, v1) in [(-7.3,6.2,-10.75,7.0),(0.2,6.15,7.0,14.0)]:
        B.roof_quad("roof", (T(u0,v0),4.12), (T(u1,v0),4.12), (T(u1,v1),3.92), (T(u0,v1),3.92))
    def glassblock(seg, t, w, h0=0.35, h1=3.25, cols=5):
        # pale glass-block panel (trim) w/ dark grid + black tile border
        B.poly(seg[0], seg[1], t, w+0.22, [(-.5,h0-0.12),(.5,h0-0.12),(.5,h1+0.12),(-.5,h1+0.12)], "accent", 0.05)
        B.poly(seg[0], seg[1], t, w, [(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)], "trim", 0.075)
        n, L = B.outward(seg[0], seg[1])
        for k in range(1, cols):
            tt = t + (k/cols - 0.5) * w / L
            B.poly(seg[0], seg[1], tt, 0.045, [(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)], "accent", 0.09)
        for hh in [h0 + (h1-h0)*k/6 for k in range(1, 6)]:
            B.poly(seg[0], seg[1], t, w, [(-.5,hh-0.025),(.5,hh-0.025),(.5,hh+0.025),(-.5,hh+0.025)], "accent", 0.09)
    def vent(seg, t, h=3.75):
        B.poly(seg[0], seg[1], t, 0.55, [(-.5,h),(.5,h),(.5,h+0.32),(-.5,h+0.32)], "accent", 0.06)
    # ---- SOUTH facade (v=-10.9): scored stucco grid west 2/3
    south = S(-7.43,-10.88, 6.35,-10.88)
    for uu in range(-7, 2):
        tt = (uu + 7.43) / 13.78
        B.poly(south[0], south[1], tt, 0.05, [(-.5,0.3),(.5,0.3),(.5,4.05),(-.5,4.05)], "trim", 0.03)
    for hh in (1.25, 2.2, 3.15, 4.05):
        B.poly(south[0], south[1], 0.32, 8.8, [(-.5,hh-0.03),(.5,hh-0.03),(.5,hh+0.03),(-.5,hh+0.03)], "trim", 0.03)
    # double row black tile at bottom of openings, broken by doors (segments)
    for (u0, u1) in [(-6.6,-5.25),(-3.95,-2.5),(-1.9,0.35),(1.55,2.75),(4.45,5.65)]:
        seg = S(u0,-10.88,u1,-10.88)
        B.poly(seg[0], seg[1], 0.5, u1-u0, [(-.5,0.12),(.5,0.12),(.5,0.42),(-.5,0.42)], "accent", 0.06)
    # west entry: glass block fills opening, inset door, black tile surround
    glassblock(south, (-4.6+7.43)/13.78, 2.7, cols=6)
    B.poly(south[0], south[1], (-4.6+7.43)/13.78, 1.25, [(-.5,0.08),(.5,0.08),(.5,2.4),(-.5,2.4)], "trim", 0.11)
    B.poly(south[0], south[1], (-4.6+7.43)/13.78, 1.05, [(-.5,0.12),(.5,0.12),(.5,2.32),(-.5,2.32)], "accent", 0.13)
    # middle picture window off-center west, glass-block surround, tops align 3.25
    glassblock(south, (-0.8+7.43)/13.78, 2.5, cols=6)
    B.rect(south[0], south[1], (-0.8+7.43)/13.78, 1.7, 0.75, 2.85, mat="accent", trim=False, mullions=1)
    # east entry: canted plate-glass flanking recessed door + glass transom
    B.rect(south[0], south[1], (3.6+7.43)/13.78, 1.05, 0.12, 2.32, mat="accent", trim=True, mullions=0)
    for uu in (2.35, 4.85):  # canted plate glass, brought to facade plane (recess cannot cut wall)
        B.rect(south[0], south[1], (uu+7.43)/13.78, 1.15, 0.42, 2.85, mat="accent", trim=True, mullions=1)
    glassblock(south, (3.6+7.43)/13.78, 3.7, h0=3.02, h1=3.62, cols=8)  # 4-row transom
    # Moderne overhang, curved (chamfered) corners + stainless band, over east entry
    ov = [(1.55,-11.55),(5.65,-11.55),(5.95,-11.25),(5.95,-10.75),(1.25,-10.75),(1.25,-11.25)]
    for i in range(len(ov)):
        a, bb = S(*ov[i], *ov[(i+1) % len(ov)])
        B.wall(a, bb, 3.02, "accent", 2.82, 0)
    for i in range(1, len(ov)-1):
        g.triangle("trim", P(T(*ov[0]),3.04), P(T(*ov[i]),3.04), P(T(*ov[i+1]),3.04))
    # ---- WEST elevation (u=-7.46): scored grid, 5 glass-block windows, door, awning, vents
    west = S(-7.46,-10.85, -7.46,7.16)
    for vv in range(-10, 8, 2):
        tt = (vv + 10.85) / 18.01
        B.poly(west[0], west[1], tt, 0.05, [(-.5,0.3),(.5,0.3),(.5,4.05),(-.5,4.05)], "trim", 0.03)
    for vv in (-8.5,-5.5,-2.5,3.2,5.8):
        glassblock(west, (vv+10.85)/18.01, 1.45, cols=4)
    B.rect(west[0], west[1], (0.8+10.85)/18.01, 1.0, 0.12, 2.3, mat="accent", trim=True, mullions=0)
    # flat metal awning on chains over west door
    B.roof_quad("roof", (T(-8.35,0.05),2.62), (T(-8.35,1.55),2.62), (T(-7.4,1.55),2.78), (T(-7.4,0.05),2.78))
    for vv in (0.15, 1.45):
        p1, p2 = T(-8.3, vv), T(-7.45, vv)
        g.box("accent", [(p1[0]+p2[0])/2, 3.05, -(p1[1]+p2[1])/2], [0.95, 0.04, 0.04], yaw=math.radians(-41+90))
    for vv in (-7.0,-3.5,0.0,4.5):
        vent(west, (vv+10.85)/18.01)
    # extension west (u=0.05): 1 fixed window offset south + 2 vents
    extw = S(0.05,7.13, 0.05,14.14); B.c = T(3.2,10.6)
    B.rect(extw[0], extw[1], 0.28, 1.1, 1.1, 2.6, mullions=1)
    vent(extw, 0.82); vent(extw, 0.08)
    B.c = (0, 0)
    # ---- EAST elevation (u=6.32)
    east = S(6.35,-10.92, 6.29,14.11)
    B.rect(east[0], east[1], (10.5+10.92)/25.03, 1.2, 1.1, 2.6, mullions=1)      # addition window
    B.rect(east[0], east[1], (-8.0+10.92)/25.03, 0.95, 2.35, 3.25, mullions=0)   # small high main window
    vent(east, (-4.0+10.92)/25.03); vent(east, (0.5+10.92)/25.03)
    # ---- NORTH: main blank + vent; extension door
    north = S(0.05,7.13, -7.47,7.16)
    vent(north, 0.5)
    extn = S(6.29,14.11, 0.04,14.14)
    B.rect(extn[0], extn[1], 0.5, 1.0, 0.12, 2.3, mat="accent", trim=True, mullions=0)
    # gutters/drainpipes north (thin accent cylinders at west ends)
    for (uu, vv) in [(-7.2,7.35),(0.3,14.35)]:
        p = T(uu, vv); g.cylinder("accent", [p[0], 0, -p[1]], 0.07, 3.95, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "First National Bank of Ekalaka and Rickard Hardware Store Building", GERS, B,
        [0.93,0.92,0.89,1], [0.32,0.32,0.33,1], [0.08,0.08,0.09,1], H, H,
        "Manual bespoke from S7 TEXT ONLY (Photos PDF is NPS not-yet-digitized placeholder, labeled). White scored stucco Streamline Moderne, parapet 4.3m estimated from 3/4-height openings (no Overture height), glass block + black tile, canted east entry + curved-corner overhang, east extension 7.0m north per footprint/S7 24ft. Lettering not modeled as text. No generator, no photo textures.",
        texture="stucco")
