#!/usr/bin/env python3
"""MANUAL bespoke: Randall, Harry E., House (86000583), Great Falls, 1890/1901.
Read nomination text + Photos PDF pp.1-8 (SW, W, SE, N elevations).
Evidence: irregular 2-story wood-frame Queen Anne on sandstone foundation;
originally square hip-roofed, south- and west-facing gables; 1901 hexagonal
bell-shaped turret SW corner w/ lightning-rod finial, 5 1/1 windows, patterned
shingles, denticulated cornice; south entry below turret, oval leaded window;
elliptical bay (west) central fixed+transom flanked 1/1, pent roof between
floors; gable-fronted 2nd story recessed balcony elliptical arch, spindlework,
paired windows; wraparound porch east+part west, fluted Ionic columns, dentils,
square balusters, lattice to ground, paired columns+pedimented entry; gable
dormer semi-circular leaded window; south 2-story gable: bay large pane flanked
1/1 below, 1/1+vent above; SE clipped corner large pane+transom; east rear
entrance; north rear oriel + paired 1/1 + attic fixed; 2 corbeled brick chimneys.
Footprint (OSM) 17.8x17m incl. porch + north rear block: main walls inset
2.2m for porch S/E/W, rear block to north edge. Eave 6.7m (2 tall stories;
ML 5.38 rejected), turret finial 11.9m = manifest total.
Local: u=x east, v=y north. Front = south (v-)."""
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
 {'gersId':'159088eb-9158-4e70-846d-1877ac721a21','version':2,
  'outline':[[-111.289898,47.509961],[-111.289897,47.509997],[-111.290071,47.51],[-111.290072,47.509967],[-111.290099,47.509967],[-111.290103,47.50985],[-111.289869,47.509847],[-111.289866,47.509961],[-111.289898,47.509961]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000583", "159088eb-9158-4e70-846d-1877ac721a21"
def T(u, v): return [u, v]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    EAVE = 6.7
    # --- main block walls x-6.6..6.6, y-5.8..4.8 ; rear block y4.8..8.7
    for seg, h in [(S(-6.6,-5.8,6.6,-5.8),EAVE),(S(6.6,-5.8,6.6,4.8),EAVE),
                   (S(-6.6,4.8,-6.6,-5.8),EAVE),
                   (S(6.6,4.8,6.6,8.7),6.3),(S(6.6,8.7,-6.5,8.7),6.3),
                   (S(-6.5,8.7,-6.5,4.8),6.3)]:
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.05)       # sandstone foundation
        B.strip(seg[0], seg[1], h-0.35, h, "trim", 0.12)    # cornice
    # pent roof band between floors (south+east, dentils)
    for seg in [S(-6.6,-5.8,6.6,-5.8), S(6.6,-5.8,6.6,4.8)]:
        B.strip(seg[0], seg[1], 3.45, 3.75, "roof", 0.28)
    # --- main hip roof + rear shallow hip
    B.hip(-6.6, 6.6, -5.8, 4.8, EAVE, 9.9, 3.4, mat="roof", over=0.45)
    B.hip(-6.5, 6.6, 4.8, 8.7, 6.3, 8.3, 1.8, mat="roof", over=0.35)
    # south cross-gable (x0.6..5.6, face y-6.15, peak 9.4)
    for seg in [S(0.6,-6.15,5.6,-6.15), S(5.6,-6.15,5.6,-3.4), S(0.6,-3.4,0.6,-6.15)]:
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
    B.gable(0.6, 5.6, -6.15, -2.6, EAVE, 9.4, axis="y", mat="roof", over=0.4, gable_mat="wall")
    # west cross-gable (y-1.6..3.4, face x-6.95, peak 9.4) w/ recessed balcony
    for seg in [S(-6.95,3.4,-6.95,-1.6), S(-6.95,-1.6,-4.2,-1.6), S(-4.2,3.4,-6.95,3.4)]:
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
    B.gable(-6.95, -3.6, -1.6, 3.4, EAVE, 9.4, axis="x", mat="roof", over=0.4, gable_mat="wall")
    # dormer on south hip slope, semi-circular leaded window
    B.box("wall", -2.2, -0.6, -5.2, -4.2, 7.0, 8.1)
    B.gable(-2.2, -0.6, -5.2, -4.0, 8.1, 8.75, axis="y", mat="roof", over=0.18, gable_mat="wall")
    seg = S(-2.2,-5.2,-0.6,-5.2); B.disc(seg[0], seg[1], 0.5, 0.75, 7.62, "accent", 0.08, ring=True)
    # chimneys: 2 corbeled brick toward centre
    for x, y in [(-1.2, 0.6), (2.4, 1.4)]:
        B.chimney(x, y, 8.6, 10.7, w=0.75, mat="roof")
    # --- hexagonal turret SW corner (-6.6,-5.8), bell roof + finial
    cx, cy, r = -6.6, -5.8, 1.95
    hexpts = [[cx + r*math.cos(math.radians(30+60*i)), cy + r*math.sin(math.radians(30+60*i))] for i in range(6)]
    for i in range(6):
        a, bb = hexpts[i], hexpts[(i+1) % 6]
        B.wall(a, bb, 7.15, "wall", 0, 0)
        B.strip(a, bb, 6.55, 6.85, "trim", 0.14)            # denticulated cornice band
        B.strip(a, bb, 5.95, 6.55, "roof", 0.06)            # patterned shingle band
        if i in (2, 3, 4, 5, 0):                            # five 1/1 windows (upper)
            B.rect(a, bb, 0.5, 0.85, 3.9, 5.85, mullions=0)
        if i in (3, 4):
            B.rect(a, bb, 0.5, 0.8, 0.9, 2.7, mullions=0)
    # bell-shaped roof: 3 stacked hexagonal frustums + finial rod
    stages = [(7.15, 2.2), (8.0, 1.98), (9.0, 1.48), (10.0, 0.82), (10.9, 0.32), (11.3, 0.1)]
    for (h0, r0), (h1, r1) in zip(stages, stages[1:]):
        for i in range(6):
            a0 = math.radians(30+60*i); a1 = math.radians(30+60*(i+1))
            B.roof_quad("roof", ([cx+r0*math.cos(a0), cy+r0*math.sin(a0)], h0),
                        ([cx+r0*math.cos(a1), cy+r0*math.sin(a1)], h0),
                        ([cx+r1*math.cos(a1), cy+r1*math.sin(a1)], h1),
                        ([cx+r1*math.cos(a0), cy+r1*math.sin(a0)], h1))
    g.cylinder("accent", [cx, 11.2, -cy], 0.045, 0.7, segments=6)
    g.box("accent", [cx, 11.62, -cy], [0.34, 0.05, 0.05])
    # --- wraparound porch: deck, columns, roof, railing (S, E, part W, curve at turret)
    # deck slabs
    B.box("trim", -8.9, 8.9, -8.15, -5.7, 0, 0.55)          # south
    B.box("trim", 6.5, 8.9, -5.7, 4.6, 0, 0.55)             # east
    B.box("trim", -8.9, -6.5, -5.7, -0.6, 0, 0.55)          # west part
    # porch roof slabs (slight slope via roof_quad strips)
    def porch_roof(u0, v0, u1, v1, inner):
        # inner edge higher (3.75), outer 3.3
        if inner == "n": a,b,c,d = ([u0,v0],3.3),([u1,v0],3.3),([u1,v1],3.75),([u0,v1],3.75)
        elif inner == "w": a,b,c,d = ([u1,v0],3.3),([u1,v1],3.3),([u0,v1],3.75),([u0,v0],3.75)
        else: a,b,c,d = ([u0,v1],3.3),([u0,v0],3.3),([u1,v0],3.75),([u1,v1],3.75)
        B.roof_quad("roof", a, b, c, d)
        # fascia
    porch_roof(-9.05, -8.3, 9.05, -5.6, "n")
    porch_roof(6.5, -8.3, 9.05, 4.7, "w")
    porch_roof(-9.05, -8.3, -6.5, -0.5, "e")
    # Ionic columns + railing along south/east/west outer edges
    def colonnade(pts_line, rail=True):
        for (x, y) in pts_line:
            B.column(x, y, 0.55, 3.32, r=0.11, mat="trim")
        if rail:
            for (x0,y0),(x1,y1) in zip(pts_line, pts_line[1:]):
                seg = S(x0,y0,x1,y1)
                B.strip(seg[0], seg[1], 1.28, 1.38, "trim", 0)
                B.strip(seg[0], seg[1], 0.92, 1.0, "trim", 0)
                L = math.hypot(x1-x0, y1-y0); nb = max(2, int(L/1.15))
                for k in range(1, nb):
                    bx, by = x0+(x1-x0)*k/nb, y0+(y1-y0)*k/nb
                    B.column(bx, by, 0.55, 1.3, r=0.04, mat="trim", square=True)
    south_cols = [(x, -7.95) for x in (-8.55,-6.2,-3.9,-1.6,0.7,3.1,5.5,7.9,8.7)]
    east_cols = [(8.7, y) for y in (-5.6,-3.2,-0.8,1.6,4.0)]
    west_cols = [(-8.7, y) for y in (-5.6,-3.4,-1.2)]
    colonnade(south_cols); colonnade(east_cols); colonnade(west_cols)
    # pedimented entry at south x=-2.75 (paired columns, dentil pediment) + steps
    for dx in (-0.95, -0.65, 0.65, 0.95):
        B.column(-2.75+dx, -8.15, 0.55, 3.45, r=0.11, mat="trim")
    seg = S(-4.15,-8.3,-1.35,-8.3)
    g.triangle("trim", P([-4.15,-8.3],3.45), P([-1.35,-8.3],3.45), P([-2.75,-8.3],4.25))
    B.roof_quad("roof", ([-4.15,-8.3],3.45), ([-2.75,-8.3],4.25), ([-2.75,-6.9],4.05), ([-4.15,-6.9],3.4))
    B.roof_quad("roof", ([-2.75,-8.3],4.25), ([-1.35,-8.3],3.45), ([-1.35,-6.9],3.4), ([-2.75,-6.9],4.05))
    B.steps(S(-6.6,-5.8,6.6,-5.8)[0], S(-6.6,-5.8,6.6,-5.8)[1], (-2.75+6.6)/13.2, w=2.2, top=0.55, n=3)
    # --- fenestration
    south = S(-6.6,-5.8,6.6,-5.8)
    def at_s(x): return (x+6.6)/13.2
    B.door(south[0], south[1], at_s(-2.75), w=1.25, h0=0.55, h1=2.95, double=True, transom=True)
    # oval leaded window west of entry
    B.poly(south[0], south[1], at_s(-4.6), 0.8,
           [(0.5*math.cos(2*math.pi*i/14), 1.95+0.62*math.sin(2*math.pi*i/14)) for i in range(14)], "accent", 0.08)
    B.rect(south[0], south[1], at_s(-0.4), 1.0, 0.95, 2.75)          # 1/1 ground
    B.rect(south[0], south[1], at_s(-3.4), 1.0, 4.15, 6.05)
    B.rect(south[0], south[1], at_s(-0.6), 1.0, 4.15, 6.05)
    # south gable bay: large pane flanked 1/1, upper 1/1 + vent
    gseg = S(0.6,-6.15,5.6,-6.15)
    B.rect(gseg[0], gseg[1], 0.5, 1.9, 0.85, 2.95, mullions=0)
    B.rect(gseg[0], gseg[1], 0.16, 0.85, 0.95, 2.8); B.rect(gseg[0], gseg[1], 0.84, 0.85, 0.95, 2.8)
    B.rect(gseg[0], gseg[1], 0.5, 1.0, 4.15, 6.05)
    B.disc(gseg[0], gseg[1], 0.5, 0.5, 7.85, "accent", 0.08, ring=True)  # gable vent (on wall plane approx)
    # west: elliptical bay below, recessed balcony arch above
    west = S(-6.95,3.4,-6.95,-1.6)
    # bay: half-ellipse prism x-7.9..-6.9, y-0.4..2.2
    bay = [[-6.9+ -1.0*math.sin(math.pi*i/6), 0.9+1.3*math.cos(math.pi*i/6)] for i in range(7)]
    for a, bb in zip(bay, bay[1:]):
        B.wall(a, bb, 3.35, "wall", 0.35, 0)
    for a, bb in [(bay[1],bay[2]),(bay[2],bay[3]),(bay[3],bay[4]),(bay[4],bay[5])]:
        B.rect(a, bb, 0.5, 0.75, 0.95, 2.9, mullions=0)
    B.strip(bay[0], bay[-1], 3.35, 3.6, "roof", 0.0)
    # balcony: elliptical arch opening + railing + paired windows behind
    B.poly(west[0], west[1], 0.5, 3.1,
           [(-0.5,3.85),(0.5,3.85),(0.5,5.6)]+[(0.5*math.cos(math.pi*i/8),5.6+1.05*math.sin(math.pi*i/8)) for i in range(1,9)],
           "accent", 0.06)
    B.rect(west[0], west[1], 0.42, 0.85, 4.15, 6.0); B.rect(west[0], west[1], 0.58, 0.85, 4.15, 6.0)
    B.strip(west[0], west[1], 4.55, 4.68, "trim", 0.30)               # balcony rail
    west2 = S(-6.6,4.8,-6.6,-5.8)
    B.rect(west2[0], west2[1], 0.12, 0.9, 4.15, 6.05)
    B.rect(west2[0], west2[1], 0.88, 0.9, 0.95, 2.75)
    # east: clipped-corner effect via angled window panel at SE, 1/1s, rear entry
    east = S(6.6,-5.8,6.6,4.8)
    def at_e(y): return (y+5.8)/10.6
    B.rect(east[0], east[1], at_e(-4.4), 1.7, 0.85, 3.0, mullions=0)  # large pane SE
    for y in (-4.4, -1.2, 2.2):
        B.rect(east[0], east[1], at_e(y), 1.0, 4.15, 6.05)
    B.rect(east[0], east[1], at_e(-0.8), 1.0, 0.95, 2.75)
    B.door(east[0], east[1], at_e(3.4), w=1.05, h0=0.55, h1=2.8, transom=True)
    B.rect(east[0], east[1], at_e(4.35), 0.85, 0.95, 2.6)
    # north rear: oriel bay centre, paired above, attic pair; side windows
    north = S(6.6,8.7,-6.5,8.7)
    B.box("wall", -1.5, 1.5, 8.7, 9.35, 0.7, 3.1)
    B.hip(-1.5, 1.5, 8.7, 9.35, 3.1, 3.55, 0.5, mat="roof", over=0.15)
    oseg = S(1.5,9.35,-1.5,9.35)
    for t in (0.22, 0.5, 0.78): B.rect(oseg[0], oseg[1], t, 0.8, 1.05, 2.75)
    for t in (0.42, 0.58): B.rect(north[0], north[1], t, 0.9, 4.0, 5.8)
    for t in (0.45, 0.55): B.rect(north[0], north[1], t, 0.65, 6.55, 7.25, mullions=0)
    B.rect(north[0], north[1], 0.82, 0.9, 1.0, 2.7); B.rect(north[0], north[1], 0.15, 0.9, 4.0, 5.8)
    B.door(north[0], north[1], 0.22, w=1.0, h0=0.4, h1=2.6, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Randall, Harry E., House", GERS, B,
      [0.86,0.82,0.72,1], [0.32,0.30,0.29,1], [0.16,0.22,0.24,1], 6.7, 11.9,
      "Manual bespoke from nomination text + Photos pp.1-8 viewed (SW/W/SE/N). Queen Anne clapboard, hip roof + S/W cross-gables, hexagonal bell turret SW w/ finial 11.9m, wraparound Ionic porch, elliptical west bay + recessed balcony arch, south gable bay, north oriel, 2 brick chimneys. Eave 6.7m by 2-story proportion (ML 5.38 rejected, flagged); footprint incl porch, walls inset. No generator, no photo textures.",
      texture="clapboard")
