#!/usr/bin/env python3
"""MANUAL bespoke: St. James Episcopal Church and Rectory (87001841), Bozeman.
Read inventory description + Photos pp.1,3 (captions 2,4; Apr 1987).
Church (1889-90, George Hancock): cruciform plan, bell tower SE corner with
arched entrance at base, pair of 8-panel doors in Gothic arch, fixed stained
glass in Gothic arched openings E/W, rose window centre of south gable,
stone buttresses between window sets E/W, tall arched belfry openings, cut
sandstone bearing walls on cut stone foundation, sandstone coping, steeply
pitched gable grey asphalt shingles, black shingle witch's-cap tower roof,
main roof axis parallels S. Tracy Ave (N-S). Newspaper quoted in nomination:
80 ft long x 30 ft wide (24.4 x 9.1 m), main gables 40 ft (12.19 m), copper
cross top 80 ft (24.38 m) from sidewalk. 1940 Chapel of the Resurrection,
one-story cut stone, NW corner, Gothic leaded windows, brick north wall.
Rectory (1883, west lot): detached 1.5-story brick covered stucco c.1930,
irregular, half-hexagonal bay front (south), tri-gable sidehall plan,
Colonial Revival door surrounds, 4-over-6 / 9-over-1 double-hung with arched
trim, gable roof brown asphalt, overhanging eaves, two brick chimneys.
Photo p.1 looking NW: tower+spire foreground SE, rose window south gable,
buttressed east nave. p.3 rectory looking N: steep front gable, paired tall
upper windows, arched door surround east, bay west behind tree.
FOOTPRINT FLAG (merged): OSM polygon 42.6 x 33.1 m merges church, rectory,
chapel AND a north connector band (later parish hall / rectory garage-
apartment, non-contributing in nomination) - north band centre/west is left
empty, only the two contributing buildings + described chapel are modeled.
Heights: nave eave 6.4 m (photo proportion), gable ridge 12.19 m and tower
cross 24.38 m from text; Overture ML height 3.99 m rejected (flagged).
Plan: x east, y north, footprint centroid origin. Church east, rectory west.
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
 {'gersId':'fb40bf3a-8638-4e0b-8042-7ff16b1a601e','version':2,
  'outline':[[-111.0374211,45.6773745],[-111.0372614,45.6773734],[-111.037258,45.6776042],[-111.0374086,45.6776053],[-111.0374077,45.6776696],[-111.0378019,45.6776724],[-111.0378057,45.6774062],[-111.0376587,45.6774052],[-111.0376563,45.6775681],[-111.0374183,45.6775664],[-111.0374211,45.6773745]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001841", "fb40bf3a-8638-4e0b-8042-7ff16b1a601e"
EAVE, RIDGE, CROSS = 6.4, 12.19, 24.38

def seg(x0, y0, x1, y1): return [x0, y0], [x1, y1]

def box(B, x0, x1, y0, y1, h0, h1, mat):
    B.box(mat, x0, x1, y0, y1, h0, h1)

def cross_at(B, x, y, h, s=1.0):
    box(B, x-0.07*s, x+0.07*s, y-0.07*s, y+0.07*s, h, h+1.15*s, "trim")
    box(B, x-0.34*s, x+0.34*s, y-0.07*s, y+0.07*s, h+0.68*s, h+0.84*s, "trim")

def gable_ns(B, x0, x1, y0, y1, eave, top, over=0.35, mat="roof", gmat="wall"):
    """Ridge N-S, gables south/north."""
    xm = (x0+x1)/2
    B.roof_quad(mat, ([x1+over, y0-over], eave), ([x1+over, y1+over], eave), ([xm, y1+over], top), ([xm, y0-over], top))
    B.roof_quad(mat, ([x0-over, y1+over], eave), ([x0-over, y0-over], eave), ([xm, y0-over], top), ([xm, y1+over], top))
    for y in (y0, y1):
        B.g.triangle(gmat, P([x0, y], eave), P([x1, y], eave), P([xm, y], top))

def gable_ew(B, x0, x1, y0, y1, eave, top, over=0.35, mat="roof", gmat="wall"):
    ym = (y0+y1)/2
    B.roof_quad(mat, ([x0-over, y0-over], eave), ([x1+over, y0-over], eave), ([x1+over, ym], top), ([x0-over, ym], top))
    B.roof_quad(mat, ([x1+over, y1+over], eave), ([x0-over, y1+over], eave), ([x0-over, ym], top), ([x1+over, ym], top))
    for x in (x0, x1):
        B.g.triangle(gmat, P([x, y0], eave), P([x, y1], eave), P([x, ym], top))

def block(B, x0, x1, y0, y1, h, mat="wall", h0=0.0):
    B.c = ((x0+x1)/2, (y0+y1)/2)
    faces = {"south": seg(x0, y0, x1, y0), "east": seg(x1, y0, x1, y1),
             "north": seg(x1, y1, x0, y1), "west": seg(x0, y1, x0, y0)}
    for a, bb in faces.values():
        B.wall(a, bb, h, mat, h0, 0)
    return faces

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # ================= CHURCH NAVE =================
    NX0, NX1, NY0, NY1 = 11.5, 20.7, -18.4, 6.0     # 9.2 x 24.4 m (30x80 ft)
    nf = block(B, NX0, NX1, NY0, NY1, EAVE)
    for a, bb in nf.values():
        B.strip(a, bb, 0, 0.85, "trim", 0.09)        # cut stone foundation
        B.strip(a, bb, EAVE-0.32, EAVE, "trim", 0.13)  # stone coping/cornice
    gable_ns(B, NX0, NX1, NY0, NY1, EAVE, RIDGE)
    cross_at(B, (NX0+NX1)/2, NY0, RIDGE-0.1, 0.9)
    cross_at(B, (NX0+NX1)/2, NY1, RIDGE-0.1, 0.9)
    # south facade: rose window in gable, tall gothic window below, door west
    sf = nf["south"]; xm = (NX0+NX1)/2
    def st(x): return (x-NX0)/(NX1-NX0)
    B.disc(sf[0], sf[1], st(xm), 2.5, 9.3, "accent", 0.10, ring=True, seg=20)
    for ang in (0, 45, 90, 135):                     # rose spokes
        dx, dy = 1.05*math.cos(math.radians(ang)), 1.05*math.sin(math.radians(ang))
        B.poly(sf[0], sf[1], st(xm), 2.2, [(-dx/2.2, 9.3-dy), (dx/2.2, 9.3+dy),
               (dx/2.2+0.03, 9.3+dy), (-dx/2.2+0.03, 9.3-dy)], "trim", 0.13)
    B.gothic(sf[0], sf[1], st(xm-1.6), 1.5, 2.2, 6.1)
    B.gothic(sf[0], sf[1], st(xm+2.6), 1.1, 2.2, 5.6)
    # east + west nave: gothic windows between stone buttresses
    for name, sgn in (("east", 1), ("west", -1)):
        a, bb = nf[name]
        def yt(y, name=name): return (y-NY0)/(NY1-NY0) if name == "east" else (NY1-y)/(NY1-NY0)
        for y in (-13.2, -9.6, -6.0, 4.2):
            B.gothic(a, bb, yt(y), 1.35, 2.1, 5.9)
        for y in (-15.2, -11.4, -7.8, -4.2, 1.8, 5.6):   # stepped buttresses
            x = NX1 if sgn > 0 else NX0
            box(B, min(x, x+sgn*0.75), max(x, x+sgn*0.75), y-0.42, y+0.42, 0, 3.4, "wall")
            box(B, min(x, x+sgn*0.5), max(x, x+sgn*0.5), y-0.36, y+0.36, 3.4, 5.6, "wall")
            box(B, min(x, x+sgn*0.52), max(x, x+sgn*0.52), y-0.40, y+0.40, 5.6, 5.82, "wall")
    # north gable window
    nfb = nf["north"]
    B.gothic(nfb[0], nfb[1], 0.5, 1.6, 2.4, 6.1)
    B.disc(nfb[0], nfb[1], 0.5, 1.3, 9.2, "accent", 0.10, ring=True, seg=16)
    # ================= TRANSEPT (cruciform) =================
    TX0, TX1, TY0, TY1, TE, TR = 9.6, 21.5, -3.4, 2.2, 6.1, 10.6
    tf = block(B, TX0, TX1, TY0, TY1, TE)
    for a, bb in tf.values():
        B.strip(a, bb, 0, 0.85, "trim", 0.09)
    gable_ew(B, TX0, TX1, TY0, TY1, TE, TR)
    cross_at(B, TX1, (TY0+TY1)/2, TR-0.1, 0.8)
    cross_at(B, TX0, (TY0+TY1)/2, TR-0.1, 0.8)
    B.gothic(tf["east"][0], tf["east"][1], 0.5, 2.0, 2.0, 6.0)
    B.disc(tf["east"][0], tf["east"][1], 0.5, 1.2, 8.3, "accent", 0.10, ring=True, seg=16)
    B.gothic(tf["west"][0], tf["west"][1], 0.5, 2.0, 2.0, 6.0)
    B.disc(tf["west"][0], tf["west"][1], 0.5, 1.2, 8.3, "accent", 0.10, ring=True, seg=16)
    # ================= BELL TOWER, SE corner =================
    BX0, BX1, BY0, BY1, BH = 17.7, 21.6, -18.6, -14.7, 15.6
    bf = block(B, BX0, BX1, BY0, BY1, BH)
    for a, bb in bf.values():
        B.strip(a, bb, 0, 0.85, "trim", 0.10)
        B.strip(a, bb, 6.2, 6.5, "trim", 0.12)       # string courses
        B.strip(a, bb, 11.2, 11.5, "trim", 0.12)
        B.strip(a, bb, BH-0.45, BH, "trim", 0.16)    # cornice under cap
    # corner buttresses, stepped
    for x, y in [(BX0, BY0), (BX1, BY0), (BX1, BY1)]:
        box(B, x-0.42, x+0.42, y-0.42, y+0.42, 0, 5.0, "wall")
        box(B, x-0.32, x+0.32, y-0.32, y+0.32, 5.0, 9.5, "wall")
    # arched entrance at base, south (pair of doors in gothic arch) + east door
    B.gothic(bf["south"][0], bf["south"][1], 0.5, 1.9, 0.1, 3.9, mat="accent")
    B.steps(bf["south"][0], bf["south"][1], 0.5, w=2.6, top=0.35, n=2)
    B.gothic(bf["east"][0], bf["east"][1], 0.5, 1.3, 0.1, 3.4, mat="accent")
    # small slit windows up the tower, tall paired belfry arches
    for name in ("south", "east", "west", "north"):
        a, bb = bf[name]
        B.gothic(a, bb, 0.5, 0.62, 7.4, 9.6)
        for t in (0.32, 0.68):
            B.gothic(a, bb, t, 0.85, 12.0, 15.0)
    # witch's-cap spire: square pyramid, black shingles, cross to 24.38 m
    apex = [(BX0+BX1)/2, (BY0+BY1)/2]
    corners = [(BX0-0.28, BY0-0.28), (BX1+0.28, BY0-0.28), (BX1+0.28, BY1+0.28), (BX0-0.28, BY1+0.28)]
    for i in range(4):
        c0, c1 = corners[i], corners[(i+1) % 4]
        g.triangle("accent", P(list(c0), BH), P(list(c1), BH), P(apex, 23.25))
    cross_at(B, apex[0], apex[1], 23.25, 1.0)        # top ~24.4 m = 80 ft
    # ================= CHAPEL (1940, NW of church) =================
    CX0, CX1, CY0, CY1, CE, CR = 4.2, 10.4, 3.2, 10.5, 3.7, 5.9
    cf = block(B, CX0, CX1, CY0, CY1, CE)
    for a, bb in cf.values():
        B.strip(a, bb, 0, 0.6, "trim", 0.08)
    gable_ew(B, CX0, CX1, CY0, CY1, CE, CR)
    for t in (0.28, 0.55, 0.82):
        B.gothic(cf["south"][0], cf["south"][1], t, 0.95, 1.3, 3.35)
    B.gothic(cf["west"][0], cf["west"][1], 0.5, 1.3, 1.3, 3.4)
    B.disc(cf["west"][0], cf["west"][1], 0.5, 0.85, 4.6, "accent", 0.10, ring=True, seg=14)
    # ================= RECTORY (1883, stucco) =================
    # main block, front gable south, ridge N-S
    RX0, RX1, RY0, RY1, RE, RR = -16.6, -10.0, -14.8, -4.4, 4.7, 8.3
    rf = block(B, RX0, RX1, RY0, RY1, RE, mat="trim")
    for a, bb in rf.values():
        B.strip(a, bb, 0, 0.55, "wall", 0.07)
    gable_ns(B, RX0, RX1, RY0, RY1, RE, RR, over=0.5, mat="accent", gmat="trim")
    # west ell, ridge E-W (tri-gable)
    EX0, EX1, EY0, EY1, EE, ER = -20.5, -16.4, -13.6, -5.4, 4.3, 7.1
    ef = block(B, EX0, EX1, EY0, EY1, EE, mat="trim")
    gable_ew(B, EX0, EX1, EY0, EY1, EE, ER, over=0.5, mat="accent", gmat="trim")
    # half-hexagonal bay on south front
    bay = [(-15.9, RY0), (-15.3, RY0-1.05), (-13.3, RY0-1.05), (-12.7, RY0)]
    B.c = (-14.3, RY0-0.4)
    for i in range(3):
        B.wall(list(bay[i]), list(bay[i+1]), 3.45, "trim", 0, 0)
    for i in range(3):
        B.roof_quad("accent", (list(bay[i]), 3.45), (list(bay[i+1]), 3.45),
                    ([-14.3, RY0+0.15], 4.15), ([-14.3, RY0+0.15], 4.15))
    B.rect(list(bay[1]), list(bay[2]), 0.5, 1.25, 1.15, 2.95, mullions=1)
    B.rect(list(bay[0]), list(bay[1]), 0.5, 0.62, 1.15, 2.95, mullions=0)
    B.rect(list(bay[2]), list(bay[3]), 0.5, 0.62, 1.15, 2.95, mullions=0)
    # rectory south front: paired tall upper windows in gable, arched door east
    B.c = ((RX0+RX1)/2, (RY0+RY1)/2)
    sf2 = rf["south"]
    def rt(x): return (x-RX0)/(RX1-RX0)
    for x in (-14.0, -12.6):
        B.rect(sf2[0], sf2[1], rt(x), 0.82, 5.15, 7.05, mullions=0)
    B.arch(sf2[0], sf2[1], rt(-10.95), 1.15, 0.55, 3.15, mat="accent")
    B.steps(sf2[0], sf2[1], rt(-10.95), w=1.8, top=0.55, n=3)
    B.rect(sf2[0], sf2[1], rt(-11.9), 0.85, 1.25, 3.05, mullions=0)
    # rectory east + ell south/west windows, arched trim
    for y in (-11.5, -8.0):
        B.arch(rf["east"][0], rf["east"][1], (y-RY0)/(RY1-RY0), 0.9, 1.25, 3.15)
        B.arch(rf["east"][0], rf["east"][1], (y-RY0)/(RY1-RY0), 0.8, 3.55, 4.95)
    for x in (-19.3, -17.8):
        B.arch(ef["south"][0], ef["south"][1], (x-EX0)/(EX1-EX0), 0.9, 1.25, 3.1)
    for y in (-11.8, -8.2):
        B.arch(ef["west"][0], ef["west"][1], (EY1-y)/(EY1-EY0), 0.9, 1.25, 3.1)
    B.arch(rf["north"][0], rf["north"][1], 0.4, 0.9, 1.25, 3.1)
    # two brick chimneys
    box(B, -14.05, -13.35, -7.6, -6.9, RR-1.2, RR+0.95, "wall")
    box(B, -18.75, -18.05, -9.85, -9.15, ER-1.0, ER+0.9, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. James Episcopal Church and Rectory", GERS, B,
        [0.62, 0.54, 0.42, 1], [0.38, 0.38, 0.40, 1], [0.12, 0.12, 0.14, 1],
        EAVE, CROSS,
        "Manual bespoke from description+Photos pp.1,3 viewed. Cut-sandstone cruciform "
        "church 24.4x9.1m, nave eave 6.4m, gable 12.19m (40ft), SE bell tower witch's-cap "
        "spire cross 24.38m (80ft) per text, rose window, buttresses, 1940 NW chapel; "
        "stucco tri-gable rectory west with half-hex bay. Merged OSM footprint incl. "
        "north parish-hall band left empty (flagged); ML height 3.99m rejected. "
        "No generator, no photo textures.",
        texture="ashlar")
