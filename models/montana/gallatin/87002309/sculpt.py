#!/usr/bin/env python3
"""MANUAL bespoke: Gallatin County High School / Willson School (87002309).
Read nomination Physical Description + Photos pp.1,3,5 viewed (captions
pp.2,4,6: looking west 1902+1936; looking south 1936 facade; looking
north 1914 addition).
Evidence: single complex of four sections abutting: 1902 Romanesque/
Classical Revival brick on high cut-sandstone foundation, symmetrical
north (W Main) facade, central projecting bay 2.5 stories, pedimented
dormer with fanlight in hipped roof, rectangular 1st / arched 2nd /
square half-story windows (infilled), flanking wings brick corner
pilasters + pedimented roofs, central entrance infilled steps removed;
1914 Classical addition south, central arched entrance south facade,
stepped stair windows either side; 1937 Art Deco/Streamline Moderne west,
symmetrical Main facade, projecting 3-story center bay, curved 2-story
wings, 3 bays of 2 stories either side, inset entrance, large window
bank 2nd level + smaller curved-top bank 3rd, horizontal 6-light metal
sash pairs in curved wings, single in outer bays; large poured-concrete
gymnasium SW corner, contributing.
Photos confirm all above; 1936 center bay tall rounded-corner pavilion
with vertical window bank + stepped parapet crest; 1914 south front
stepped parapet, tall narrow center windows over arched door.
Footprint (Overture 116x64m) is whole complex incl gym - fits as complex
envelope; internal section boundaries interpreted from footprint notches
+ text (flagged). Heights: Overture 14.2m = total (1937 center/1902
ridge); eaves ~10.5-10.8 by 2.5-3 story proportion.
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
 {'gersId':'54e62ea1-d303-422b-a54c-755b79a343b1','version':1,
  'outline':[[-111.043589,45.6784576],[-111.04295,45.6784596],[-111.042951,45.6785494],[-111.042822,45.6785498],[-111.042821,45.6784714],[-111.042719,45.6784717],[-111.042719,45.6785272],[-111.042554,45.6785277],[-111.042555,45.678579],[-111.042481,45.6785792],[-111.042482,45.6787532],[-111.04233,45.6787536],[-111.042331,45.6788117],[-111.0421,45.6788124],[-111.042101,45.6789901],[-111.042427,45.6789892],[-111.04244,45.6790099],[-111.042462,45.6790268],[-111.042496,45.6790384],[-111.042786,45.6790382],[-111.042818,45.6790267],[-111.042844,45.6790108],[-111.042861,45.6789922],[-111.043079,45.6789915],[-111.043078,45.6788164],[-111.042955,45.6788168],[-111.042953,45.6785859],[-111.043184,45.6785852],[-111.043184,45.678688],[-111.043591,45.6786867],[-111.043589,45.6784576]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87002309", "54e62ea1-d303-422b-a54c-755b79a343b1"
EAVE, TOTAL = 10.8, 14.2

def block(B, x0, x1, y0, y1, h, mat="wall", base=1.0):
    B.c = ((x0+x1)/2, (y0+y1)/2)
    f = {"S": ([x0,y0],[x1,y0]), "E": ([x1,y0],[x1,y1]),
         "N": ([x1,y1],[x0,y1]), "W": ([x0,y1],[x0,y0])}
    for a, b in f.values():
        B.wall(a, b, h, mat)
        if base: B.strip(a, b, 0, base, "trim", 0.07)
    return f

def parapet(B, f, h, mat="wall"):
    for a, b in f.values():
        B.strip(a, b, h, h+0.45, mat, 0.12)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # ---------- gymnasium SW, poured concrete ----------
    f = block(B, -60, -10, -31.7, -6.4, 9.0, mat="trim", base=0)
    B.box("roof", -60.2, -9.8, -31.9, -6.2, 9.0, 9.35)
    B.c = (-35, -19)
    for t in (0.12,0.28,0.44,0.60,0.76,0.90):
        B.rect(f["S"][0], f["S"][1], t, 2.6, 5.2, 8.1, mullions=2)
        B.rect(f["S"][0], f["S"][1], t, 0.7, 0, 9.0, mat="trim", trim=False, mullions=0)
    for t in (0.25, 0.5, 0.75):
        B.rect(f["W"][0], f["W"][1], t, 2.6, 5.6, 8.0, mullions=2)
    B.door(f["S"][0], f["S"][1], 0.5, w=1.8, h0=0.1, h1=2.8, double=True, transom=False)
    # ---------- middle connector ----------
    f = block(B, -28, 21, -17.6, 8.0, 8.6)
    B.box("roof", -28.2, 21.2, -17.8, 8.2, 8.6, 8.9)
    B.c = (-3, -5)
    for t in (0.1,0.25,0.4,0.55,0.7,0.85):
        B.rect(f["S"][0], f["S"][1], t, 1.5, 1.8, 4.2, mullions=1)
        B.rect(f["S"][0], f["S"][1], t, 1.5, 5.2, 7.6, mullions=1)
    # ---------- 1914 Classical addition, south facade ----------
    f = block(B, 21, 38, -10, 7.5, 10.2)
    B.box("roof", 20.8, 38.2, -10.2, 7.7, 10.2, 10.5)
    parapet(B, f, 10.2)
    B.c = (29.5, -1)
    seg = f["S"]  # south face x21->38
    B.arch(seg[0], seg[1], 0.5, 2.4, 0.1, 4.4)                    # central arched entrance
    B.steps(seg[0], seg[1], 0.5, w=3.2, top=0.45, n=3)
    for t in (0.42, 0.5, 0.58):                                   # tall narrow center windows (photo)
        B.rect(seg[0], seg[1], t, 0.75, 5.6, 9.3, mullions=0)
    for t in (0.14, 0.28, 0.72, 0.86):
        B.rect(seg[0], seg[1], t, 1.5, 1.9, 4.4, mullions=1)
        B.rect(seg[0], seg[1], t, 1.5, 5.8, 8.6, mullions=1)
    for t in (0.35, 0.65):                                        # stepped stair windows
        for i, h in enumerate((2.2, 3.6, 5.0)):
            B.rect(seg[0], seg[1], t + (i-1)*0.035, 0.55, h, h+1.1, mullions=0)
    # stepped parapet crest south
    for x, w, h in [(29.5,7,11.5),(29.5,4.5,12.1)]:
        B.box("wall", x-w/2, x+w/2, -10.35, -9.65, 10.2, h)
    # ---------- 1937 Art Deco block ----------
    f = block(B, -20, 30, 8.0, 27.3, EAVE)
    B.box("roof", -20.2, 30.2, 7.8, 27.5, EAVE, EAVE+0.3)
    parapet(B, f, EAVE)
    B.c = (5, 17)
    seg = f["N"]  # north face x30 -> -20
    # west flank: 3 bays x 2 stories, single 6-light windows
    for x in (-17.5, -13.5, -9.5):
        t = (30 - x) / 50
        B.rect(seg[0], seg[1], t, 2.0, 1.9, 4.6, mullions=2)
        B.rect(seg[0], seg[1], t, 2.0, 6.2, 8.9, mullions=2)
        B.rect(seg[0], seg[1], t, 0.55, 1.0, 10.4, mat="wall", trim=False, mullions=0)
    for h in (5.3, 9.6):
        B.strip(seg[0], seg[1], h, h+0.3, "trim", 0.09)
    # curved 2-story wings: segmented arc walls bulging north to y32.3
    for x0, x1 in [(-3, 7), (17, 27)]:
        arc = []
        for i in range(7):
            u = i/6; x = x0 + (x1-x0)*u
            y = 27.3 + 5.0*math.sin(math.pi*(0.15+0.7*u)) - 1.1
            arc.append([x, y])
        B.c = (12, 17)
        for a, bb in zip(arc, arc[1:]):
            B.wall(a, bb, 9.4, "wall"); B.strip(a, bb, 9.4, 9.85, "wall", 0.12)
            B.strip(a, bb, 0, 1.0, "trim", 0.07)
        for a, bb in zip(arc[1:-1], arc[2:]):
            B.rect(a, bb, 0.5, 1.35, 2.2, 4.3, mullions=1)   # horizontal sash pairs
            B.rect(a, bb, 0.5, 1.35, 6.2, 8.3, mullions=1)
    # projecting 3-story center bay
    fc = block(B, 7, 17, 26.0, 32.5, 13.6)
    B.box("roof", 6.8, 17.2, 25.8, 32.7, 13.6, 13.9)
    parapet(B, fc, 13.6)
    B.box("wall", 9.5, 14.5, 32.15, 32.85, 13.6, TOTAL)       # stepped crest
    B.c = (12, 29)
    seg = fc["N"]
    B.door(seg[0], seg[1], 0.5, w=2.6, h0=0.1, h1=3.4, double=True, transom=True)
    B.steps(seg[0], seg[1], 0.5, w=4.0, top=0.4, n=3)
    B.rect(seg[0], seg[1], 0.5, 5.2, 5.2, 9.2, mullions=3)    # large 2nd-level bank
    B.arch(seg[0], seg[1], 0.5, 3.6, 10.2, 13.0)              # curved-top 3rd bank
    for t in (0.14, 0.86):
        B.rect(seg[0], seg[1], t, 0.8, 2.0, 12.6, mullions=0) # vertical Deco strips
    # west + south windows 1937
    B.c = (5, 17)
    for t in (0.25, 0.5, 0.75):
        B.rect(f["W"][0], f["W"][1], t, 1.8, 2.0, 4.6, mullions=1)
        B.rect(f["W"][0], f["W"][1], t, 1.8, 6.2, 8.9, mullions=1)
    # ---------- 1902 Romanesque/Classical block, east ----------
    f = block(B, 30, 56, 7.5, 27.2, 10.5, base=1.4)           # high sandstone foundation
    B.hip(30, 56, 7.5, 27.2, 10.5, 13.9, inset=7.5, mat="roof", over=0.4)
    # central projecting bay north
    fb = block(B, 39, 47, 26.0, 28.6, 11.6, base=1.4)
    B.c = (43, 20); seg = fb["N"]
    B.rect(seg[0], seg[1], 0.5, 2.2, 0.2, 3.6, mat="trim", mullions=0)  # infilled entrance
    B.arch(seg[0], seg[1], 0.5, 2.8, 4.6, 8.2)
    for t in (0.3, 0.5, 0.7):
        B.rect(seg[0], seg[1], t, 0.9, 9.0, 10.6, mullions=0) # half-story squares
    # pedimented dormer with fanlight on north roof slope
    B.box("wall", 40.8, 45.2, 24.4, 27.5, 10.4, 12.9)
    B.gable(40.8, 45.2, 24.4, 27.5, 12.9, 14.1, axis="y", mat="roof", over=0.3)
    B.c = (43, 20)
    B.disc([45.2,27.5],[40.8,27.5], 0.5, 1.7, 12.1, mat="accent", ring=True)
    B.rect([45.2,27.5],[40.8,27.5], 0.5, 1.8, 10.5, 11.2, mullions=1)
    # north facade flanking wings: rect / arched / square rows + pilasters
    B.c = (43, 17); seg = f["N"]  # x56 -> 30
    for x in (33, 36.5, 49.5, 53):
        t = (56 - x) / 26
        B.rect(seg[0], seg[1], t, 1.6, 2.2, 4.8, mullions=1)
        B.arch(seg[0], seg[1], t, 1.6, 5.8, 8.8)
        B.rect(seg[0], seg[1], t, 1.0, 9.2, 10.2, mullions=0)
    for x in (30.6, 38.4, 47.6, 55.4):                        # brick corner pilasters
        t = (56 - x) / 26
        B.rect(seg[0], seg[1], t, 0.85, 1.4, 10.5, mat="wall", trim=False, mullions=0)
    # pedimented pavilion gables over flanking wings
    for x in (34.8, 51.2):
        g.triangle("wall", P([x-4.2,27.35],10.5), P([x+4.2,27.35],10.5), P([x,27.35],12.3))
        B.disc([x+2,27.4],[x-2,27.4], 0.5, 0.9, 11.2, mat="accent", ring=False)
    # east + south windows 1902
    for name in ("E", "S"):
        seg = f[name]
        for t in (0.2, 0.4, 0.6, 0.8):
            B.rect(seg[0], seg[1], t, 1.6, 2.2, 4.8, mullions=1)
            B.arch(seg[0], seg[1], t, 1.6, 5.8, 8.8)
    B.chimney(52, 12, 11.5, 14.0, w=1.0)
    B.chimney(-14, 14, 10.8, 13.2, w=1.0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gallatin County High School", GERS, B,
        [0.50,0.31,0.24,1], [0.34,0.32,0.30,1], [0.20,0.26,0.32,1],
        EAVE, TOTAL,
        "Manual bespoke from nomination Physical Description + Photos pp.1,3,5 viewed. Four-section complex: 1902 brick Romanesque/Classical east (hipped roof, pedimented fanlight dormer, arched 2nd windows, infilled entrance, sandstone foundation), 1914 south addition arched entrance + stepped stair windows, 1937 Art Deco center bay 14.2m with curved wings + window banks, concrete gym SW. Eave 10.8m total 14.2m (Overture). No generator, no photo textures.",
        texture="brick")
