#!/usr/bin/env python3
"""MANUAL bespoke: Montana National Bank (100007494), Billings, 1918,
George Prinz; 1952 remodel/expansion Orr Pickering.
NPS Text+Photos PDFs = 'Unknown Asset' (not digitized, listed 2022);
sculpted from Historic Montana 3430 (6 images viewed incl. 1918, 1937
Rothstein facade, 2026 views) + text, labeled secondary. Evidence:
3-story Neoclassical Revival, light buff brick, Ionic columns flanking
recessed central bay on Broadway (SW) facade, lattice-grille panels
flanking columns (tall ground + upper), grouped windows in central bay
(2 levels over entrance), frieze lettering (omitted, blank panel),
stepped dentilled cornice, balustraded parapet, stone base; SE elevation
(2nd Ave N) tall ground-floor windows, paired upper windows; NE portion
is lower, plainer 1952 expansion. Footprint Overture: 42m long (NE, az56)
x 15.1m at SW facade, NW wall steps in 3.1m after 6.9m (notch), expansion
depth 12.2m. Principal facade = SW short edge (Broadway), not longest.
Heights by photo proportion vs 15.1m facade: cornice 11.4, parapet 12.8
original; expansion parapet 10.6. Manifest area-default 5.0m rejected.
Local: u NE along 2nd Ave (-20.3 SW .. 21.8 NE), v SE (-8.9 NW .. 6.4 SE).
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
 {'gersId':'b2a9c7d4-6a1c-4db4-a5f7-5a668b92ca16','version':1,
  'outline':[[-108.5065909,45.783249],[-108.5066135,45.7832725],[-108.5066878,45.7832377],[-108.5065786,45.7831244],[-108.5065041,45.7831591],[-108.5061277,45.7833358],[-108.5062142,45.7834255],[-108.5065909,45.783249]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100007494", "b2a9c7d4-6a1c-4db4-a5f7-5a668b92ca16"
A = math.radians(56); EU = (math.sin(A), math.cos(A)); EV = (math.cos(A), -math.sin(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
CORNICE, PARAPET, EXP_PAR = 11.4, 12.8, 10.6
SPLIT = 1.0  # original/1952 expansion junction along u (photo-estimated)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # polygon walls in uv: facade SW, SE long, NE end, NW long, notch, NW stub
    facade = S(-20.3, 6.3, -20.3, -8.9)          # Broadway, v SE->NW
    se_orig = S(-20.3, 6.35, SPLIT, 6.35); se_exp = S(SPLIT, 6.35, 21.8, 6.35)
    ne = S(21.8, 6.4, 21.8, -5.6)
    nw_exp = S(21.8, -5.6, SPLIT, -5.7); nw_orig = S(SPLIT, -5.7, -13.4, -5.8)
    notch = S(-13.4, -5.8, -13.4, -8.9); nw_stub = S(-13.4, -8.9, -20.3, -8.9)
    B.wall(facade[0], facade[1], CORNICE + 0.28, "wall")  # open balustrade above
    B.wall(se_orig[0], se_orig[1], CORNICE + 0.28, "wall")
    B.wall(se_exp[0], se_exp[1], EXP_PAR, "wall")
    B.wall(ne[0], ne[1], EXP_PAR, "wall")
    for seg, h in [(nw_exp, EXP_PAR), (nw_orig, PARAPET), (notch, PARAPET), (nw_stub, PARAPET)]:
        B.wall(seg[0], seg[1], h, "wall")
    # flat roofs behind parapets
    for (u0, u1, v0, v1, h) in [(-20.3, SPLIT, -8.9, 6.35, 12.15), (SPLIT, 21.8, -5.7, 6.35, 10.0)]:
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad("roof", P(a, h), P(bb, h), P(c, h), P(d, h), u=6, v=3, normal=[0, 1, 0])
    # stone base + stringcourses all street faces
    for seg in [facade, se_orig, se_exp]:
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.08)
        B.strip(seg[0], seg[1], 4.55, 4.8, "trim", 0.05)
    # dentilled cornice + frieze (blank lettering panel) on original block
    for seg in [facade, se_orig]:
        B.strip(seg[0], seg[1], 10.55, 11.05, "trim", 0.07)   # frieze
        B.strip(seg[0], seg[1], 11.05, CORNICE, "trim", 0.22) # cornice bed
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for i in range(int(L / 0.55)):
            B.rect(seg[0], seg[1], (i + 0.5) / int(L / 0.55), 0.22, 11.08, 11.36,
                   mat="wall", trim=False, mullions=0)          # dentils
        B.strip(seg[0], seg[1], CORNICE, CORNICE + 0.28, "trim", 0.30)
    # balustraded parapet: rail + balusters, facade + SE original
    for seg in [facade, se_orig]:
        B.strip(seg[0], seg[1], PARAPET - 0.22, PARAPET, "trim", 0.05)
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for i in range(int(L / 0.45)):
            B.rect(seg[0], seg[1], (i + 0.5) / int(L / 0.45), 0.13, CORNICE + 0.35, PARAPET - 0.22,
                   mat="trim", trim=False, mullions=0)
    # expansion: plain cornice strip
    for seg in [se_exp, ne]:
        B.strip(seg[0], seg[1], EXP_PAR - 0.45, EXP_PAR, "trim", 0.14)
    for seg in [facade, se_orig]:  # parapet end piers
        for t in (0.02, 0.98):
            B.rect(seg[0], seg[1], t, 0.9, CORNICE + 0.28, PARAPET, mat="wall", trim=False, mullions=0)
    # --- Broadway facade: recessed central bay, Ionic columns, grilles ---
    def at_fac(v): return (6.3 - v) / 15.2
    # recess panel (darker stone) between columns
    B.rect(facade[0], facade[1], 0.5, 6.6, 0.4, 10.5, mat="trim", trim=False, mullions=0)
    for v in (-4.6, 2.8):  # Ionic columns (fluted shafts + capitals)
        c = T(-20.75, v)
        B.column(c[0], c[1], 1.05, 10.35, r=0.56, mat="trim")
    # central bay windows: grouped, two levels; entrance below
    for h0, h1 in [(5.3, 7.3), (8.0, 10.2)]:
        B.rect(facade[0], facade[1], 0.5, 3.0, h0, h1, mullions=2)
        for v in (-3.35, 1.55):
            B.rect(facade[0], facade[1], at_fac(v), 0.95, h0, h1, mullions=0)
    B.door(facade[0], facade[1], 0.5, w=2.6, h0=0.25, h1=3.9, double=True, transom=True)
    for v in (-3.35, 1.55):  # narrow grilles flanking door
        B.rect(facade[0], facade[1], at_fac(v), 0.8, 1.2, 4.3, mat="accent", trim=True, mullions=2)
    # lattice-grille panels outside columns (tall + upper), both sides
    for v in (-7.3, 5.5):
        B.rect(facade[0], facade[1], at_fac(v), 1.35, 1.2, 6.9, mat="accent", trim=True, mullions=3)
        B.rect(facade[0], facade[1], at_fac(v), 1.35, 7.9, 10.2, mat="accent", trim=True, mullions=3)
        for hh in (2.6, 4.0, 5.4, 9.05):  # lattice horizontal bars
            B.rect(facade[0], facade[1], at_fac(v), 1.35, hh, hh + 0.09, mat="trim", trim=False, mullions=0)
    # --- SE elevation (2nd Ave): tall ground windows, paired upper ---
    def at_se(u, u0, u1): return (u - u0) / (u1 - u0)
    for u in (-17.5, -13.5, -9.5, -5.5, -1.5):
        B.rect(se_orig[0], se_orig[1], at_se(u, -20.3, SPLIT), 1.5, 1.25, 6.6, mullions=1)
        B.rect(se_orig[0], se_orig[1], at_se(u, -20.3, SPLIT), 1.5, 7.9, 10.1, mullions=1)
    for u in (4.5, 8.5, 12.5, 16.5, 20.0):  # expansion: taller grouped glazing
        B.rect(se_exp[0], se_exp[1], at_se(u, SPLIT, 21.8), 2.2, 1.1, 5.6, mullions=2)
        B.rect(se_exp[0], se_exp[1], at_se(u, SPLIT, 21.8), 2.2, 6.6, 9.4, mullions=2)
    # NE end + NW rear: regular windows (rear inferred)
    for t in (0.3, 0.7):
        B.rect(ne[0], ne[1], t, 1.5, 1.4, 5.4, mullions=1)
        B.rect(ne[0], ne[1], t, 1.5, 6.6, 9.4, mullions=1)
    for seg, n, hh in [(nw_orig, 4, 10.1), (nw_exp, 6, 9.4)]:
        for i in range(n):
            t = (i + 0.5) / n
            B.rect(seg[0], seg[1], t, 1.4, 1.6, 4.2, mullions=1)
            B.rect(seg[0], seg[1], t, 1.4, 6.2, hh - 0.6, mullions=1)
    B.door(nw_exp[0], nw_exp[1], 0.85, w=1.2, h0=0.15, h1=2.8, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Montana National Bank", GERS, B,
      [0.78, 0.72, 0.62, 1], [0.42, 0.41, 0.39, 1], [0.22, 0.24, 0.27, 1], CORNICE, PARAPET,
      "Manual bespoke; NPS Text/Photos PDFs not digitized (Unknown Asset) - sculpted from Historic Montana 3430 images 1918/1937/2026 + text (secondary, labeled). 3-story Neoclassical buff brick, Ionic columns + lattice grilles on Broadway facade, dentilled cornice 11.4m, balustraded parapet 12.8m (manifest 5.0m area-default rejected, flagged), tall 2nd Ave windows, lower plainer 1952 expansion NE parapet 10.6m (junction estimated). Footprint 42x15.1m Overture w/ NW notch. No generator, no photo textures.",
      texture="ashlar")
