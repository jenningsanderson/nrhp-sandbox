#!/usr/bin/env python3
"""MANUAL bespoke: Frank Wallin House (88001293), c.1897, 608 N. Seventh St,
Hamilton. Read physical description and Photos PDF p.1 (caption p.2: view
looking NE, so camera SW -- front bay faces west toward 7th St, porch and
cross-gable south faces visible). Evidence: one story wood frame, gable
front and cross gable, T-shape plan, broad addition projecting from back
with moderate-pitch gable, rubble stone foundation, broad wood water
table, drop-lap siding with vertical corner trim, angle bay projecting
toward 7th Street with double-hung side windows and fixed picture window
with colored glass transom, hip-roof open porch tucked into T with turned
spindle columns and bracketing, pairs of 1/1 double-hung windows,
horizontal slider in back portion, barge board beneath horizontal box
molded fascia, gable ends full eave returns, asphalt shingle roof with
metal ridge and ball motif, square brick chimney from centre of leg of T
with metal vent stack cap, ornamental louvered shutters beside double-hung
windows, flush wood front door with three step lites, concrete front
porch with two-riser step. Photo: white siding, dark roof, porch arches
with spindlework, paired shuttered window on cross-gable south wall, low
rear addition behind to the east.
FOOTPRINT: OSM polygon 14.7x10.1 m, 8 points, T-plan matches text (west
front wing + east cross block). Porch sits in the SW notch, largely
outside the polygon (porches commonly omitted); angle bay projects ~0.55 m
west of the polygon's straight west edge. Both flagged, minor. Broad rear
addition is not separable in the polygon (east block modelled as cross
gable; addition flagged). Overture height 4.59 m; eave 3.5 m, cross-gable
ridge 6.5 m by photo proportion (manifest total 6.56 m retained approx.).
Plan coords are footprint metres (x east, y north), centroid origin."""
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
 {'gersId':'ff7e35af-218d-4492-92be-4d8f202ddf97','version':2,
  'outline':[[-114.1649287,46.2523861],[-114.1650576,46.2523801],[-114.1650561,46.2523647],[-114.1651115,46.2523621],[-114.1651063,46.2523093],[-114.1650551,46.2523117],[-114.1650534,46.2522944],[-114.1649203,46.2523006],[-114.1649287,46.2523861]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001293", "ff7e35af-218d-4492-92be-4d8f202ddf97"
EAVE, RIDGE_X, RIDGE_W = 3.5, 6.5, 5.75

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # blocks from footprint corners (slight tilt retained in wall segments)
    # east cross block and west front wing (leg of T)
    cross = {"south": ((-3.45, -4.98), (6.79, -4.30)), "east": ((6.79, -4.30), (6.14, 5.16)),
             "north": ((6.14, 5.16), (-3.78, 4.49)), "west_s": ((-3.45, -4.98), (-3.58, -3.07)),
             "west_n": ((-3.78, 4.49), (-3.66, 2.79))}
    wing = {"south": ((-7.53, -3.33), (-3.58, -3.07)), "west": ((-7.93, 2.50), (-7.53, -3.33)),
            "north": ((-3.66, 2.79), (-7.93, 2.50))}
    for seg in list(cross.values()) + list(wing.values()):
        a, bb = list(seg[0]), list(seg[1])
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.52, "roof", 0.06)        # rubble stone foundation
        B.strip(a, bb, 0.52, 0.70, "trim", 0.11)     # broad water table
        B.strip(a, bb, 3.28, 3.5, "trim", 0.10)      # box molded fascia
    # vertical corner trim
    for x, y in [(-7.75, -3.3), (-7.9, 2.5), (6.75, -4.3), (6.15, 5.1), (-3.5, -4.95), (-3.75, 4.5)]:
        B.box("trim", x - 0.09, x + 0.09, y - 0.09, y + 0.09, 0.7, 3.3)
    # roofs: cross block ridge N-S, wing ridge E-W, overlapping at junction
    B.gable(-3.75, 6.6, -5.0, 5.05, EAVE, RIDGE_X, axis="y", over=0.32)
    B.gable(-7.85, -1.2, -3.25, 2.65, EAVE, RIDGE_W, axis="x", over=0.32)
    # eave returns + barge boards at south cross gable and west wing gable
    for x0, x1, y in [(-3.95, -2.6, -5.18), (4.6, 6.85, -4.62)]:
        B.box("trim", x0, x1, y - 0.07, y + 0.07, 3.42, 3.62)
    for y0, y1 in [(-3.5, -2.2), (1.6, 2.85)]:
        B.box("trim", -8.22, -8.08, y0, y1, 3.42, 3.62)
    # ball motif at gable peaks + ridge balls
    for x, y, h in [(1.42, -5.05, RIDGE_X), (1.42, 5.1, RIDGE_X), (-8.2, -0.3, RIDGE_W)]:
        g.sphere("trim", [x, h + 0.16, -y], 0.15, segments=10, rings=6)
        g.cylinder("trim", [x, h - 0.05, -y], 0.035, 0.22, segments=6)
    # square brick chimney, centre of leg of T, metal vent cap
    B.chimney(-4.6, -0.3, 4.6, 6.85, w=0.72, mat="accent")
    g.cylinder("accent", [-4.6, 6.85, 0.3], 0.13, 0.3, segments=8)
    # angle bay projecting west toward 7th St: picture + colored transom,
    # double-hung sides
    bay_f = ([-8.48, 0.55], [-8.48, -1.35])
    B.wall(bay_f[0], bay_f[1], 2.95, "wall", 0.55, 0)
    for a, bb in [([-7.85, 1.15], [-8.48, 0.55]), ([-8.48, -1.35], [-7.72, -1.95])]:
        B.wall(a, bb, 2.95, "wall", 0.55, 0)
        B.rect(a, bb, 0.5, 0.55, 1.0, 2.55, mullions=0)
    B.rect(bay_f[0], bay_f[1], 0.5, 1.35, 0.95, 2.35, mullions=0)       # fixed picture
    B.rect(bay_f[0], bay_f[1], 0.5, 1.35, 2.42, 2.8, mat="accent", trim=False, mullions=3)  # colored transom
    B.box("roof", -8.62, -7.6, -2.05, 1.25, 2.95, 3.12)                  # bay cap
    B.box("roof", -8.55, -7.7, -1.95, 1.15, 0, 0.55)                     # bay foundation
    # hip-roof open porch in SW notch: concrete floor, spindle columns, arches
    B.box("trim", -6.95, -3.45, -4.85, -3.15, 0, 0.48)                   # concrete porch
    B.box("trim", -5.85, -4.55, -5.25, -4.85, 0, 0.24)                   # two-riser step
    B.box("trim", -5.85, -4.55, -5.05, -4.85, 0.24, 0.48)
    B.hip(-6.95, -3.45, -4.85, -3.15, 3.02, 3.62, 0.85, over=0.22)
    cols = [(-6.75, -4.65), (-5.85, -4.65), (-4.95, -4.65), (-4.05, -4.65), (-6.75, -3.85)]
    for x, y in cols:
        B.column(x, y, 0.48, 3.02, r=0.075, mat="trim")
    # arched spindlework spandrels between south columns + west return
    def spandrel(a, bb):
        # arch band panel: trim outline with wall-coloured arch opening below
        B.poly(a, bb, 0.5, 0.86, [(-.5, 2.02), (-.5, 3.02), (.5, 3.02), (.5, 2.02),
                                  (.34, 2.02), (.34, 2.62), (0, 2.86), (-.34, 2.62), (-.34, 2.02)],
               "trim", 0.02)
        for t in (0.32, 0.5, 0.68):  # spindles
            B.rect(a, bb, t, 0.045, 2.62, 3.0, mat="trim", trim=False, mullions=0)
    for x0, x1 in [(-6.75, -5.85), (-5.85, -4.95), (-4.95, -4.05)]:
        spandrel([x0, -4.65], [x1, -4.65])
    spandrel([-6.75, -3.85], [-6.75, -4.65])
    # front door (flush wood, three step lites) on wing south wall into porch
    ws = [list(wing["south"][0]), list(wing["south"][1])]
    B.door(ws[0], ws[1], 0.72, w=0.95, h0=0.48, h1=2.55, transom=False)
    for i in range(3):
        B.rect(ws[0], ws[1], 0.72, 0.5 - i * 0.13, 2.02 + i * 0.17, 2.15 + i * 0.17,
               mat="accent", trim=False, mullions=0)
    # paired 1/1 windows with louvered shutters
    def paired(seg, t, w=0.72):
        a, bb = list(seg[0]), list(seg[1])
        n, L = B.outward(a, bb)
        for dt in (-0.42, 0.42):
            B.rect(a, bb, t + dt / L, w, 1.05, 2.7, mullions=0)
        for dt in (-1.12, 1.12):  # shutters
            B.rect(a, bb, t + dt / L, 0.5, 1.05, 2.7, mat="trim", trim=False, mullions=2)
    paired(cross["south"], 0.52)          # photo: pair on cross-gable south wall
    paired(wing["north"], 0.45)
    paired(cross["north"], 0.45)
    # single shuttered windows: wing south (west of porch), cross west-north
    def single(seg, t):
        a, bb = list(seg[0]), list(seg[1]); n, L = B.outward(a, bb)
        B.rect(a, bb, t, 0.78, 1.05, 2.7, mullions=0)
        for dt in (-0.68, 0.68):
            B.rect(a, bb, t + dt / L, 0.46, 1.05, 2.7, mat="trim", trim=False, mullions=2)
    single(wing["south"], 0.18)
    single(cross["west_n"], 0.5)
    single(cross["east"], 0.3)
    # horizontal slider in back (east) portion
    ea = [list(cross["east"][0]), list(cross["east"][1])]
    B.rect(ea[0], ea[1], 0.72, 1.5, 1.55, 2.35, mullions=1)
    # rear door north
    B.door(list(cross["north"][0]), list(cross["north"][1]), 0.78, w=0.95,
           h0=0.35, h1=2.45, transom=False)
    # gable vent discs
    B.disc(list(cross["south"][0]), list(cross["south"][1]), 0.5, 0.4, 4.6, "accent", 0.1, ring=True, seg=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wallin, Frank, House", GERS, B,
        [0.86, 0.84, 0.78, 1], [0.30, 0.29, 0.28, 1], [0.32, 0.20, 0.16, 1],
        EAVE, 6.85,
        "Manual bespoke from physical description + Photo p.1 viewed (looking NE). One-story T-plan gable-front/cross-gable: angle bay west toward 7th St with picture window/colored transom, hip-roof spindle porch in SW notch, paired 1/1 shuttered windows, drop-lap siding, rubble stone foundation/water table, eave returns, ball-motif ridge, square brick chimney centre of T leg. Eave 3.5m cross ridge 6.5m chimney 6.85m. Footprint OSM T-plan used; porch in notch largely outside polygon and angle bay projects 0.55m west (minor, flagged); broad rear addition not separable in polygon (flagged). No generator, no photo textures.",
        texture="clapboard")
