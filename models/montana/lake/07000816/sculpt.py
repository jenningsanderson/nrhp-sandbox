#!/usr/bin/env python3
"""MANUAL bespoke: Big Arm School (07000816), c.1917 one-room school.
Read S7 + nomination photos in Text PDF pp.20 east, 21 north, 22 west,
23 south (Photos PDF is NPS not-digitized placeholder). Evidence:
one-story wood-frame 36x24 ft, faces east, front-gable metal roof,
gable returns, wood-shingle gable ends, wide frieze, narrow clapboard,
1975 enclosed front gabled porch in wide clapboard over original east
entry (centered door, 2/2 window each side, steps beneath), north
ribbon: pair + triple + pair of vertically-divided 2/2 windows (seven;
photo p.21 shows them boarded/covered in 2007), modern door into porch
from north, south elevation no openings (p.23 blank), west door on
south side (p.22 boarded door south-of-center, shingle gable), brick
chimney in materials list (not visible in photos; small stack modeled
near west ridge, flagged), two outhouses north NOT modeled (separate
contributing resources). Photos: steep roof, eave ~wall height, peak
about twice eave; porch lower gable, blank east face, door on its
north side.
FOOTPRINT FLAG (MAJOR): ML polygon 22.85x14.48 m is merged/oversized
vs 36x24 ft (10.97x7.32 m) school. Its east lobe (x2.2..12.9,
y-2.3..6.0) matches school+porch; model anchored there, western merged
lobe left empty. Heights eave 3.5 / peak 6.6 m by photo proportion;
manifest area-default 5.0/7.91 rejected as too tall, flagged.
Plan: x east (front +x), y north. Main x2.4..11.0? No: porch eastmost,
so main x0.6..11.0 is too long; main 2.4..11.0 would be 8.6. Instead
main x1.9..12.9 minus porch: see constants (main 10.97 long ending at
porch). Anchored so porch east face at footprint east edge x=12.85.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'40419e2e-1048-44d5-a399-656e099e8b48','version':4,
  'outline':[[-114.2958399,47.7966824],[-114.2956989,47.7966812],[-114.2956975,47.796756],[-114.2960006,47.7967585],[-114.296003,47.7966288],[-114.2958409,47.7966275],[-114.2958399,47.7966824]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "07000816", "40419e2e-1048-44d5-a399-656e099e8b48"
# main 36 ft E-W x 24 ft N-S; porch 1.9 m deep at east, narrower
MX0, MX1 = -0.95, 10.02          # 10.97 m main
MY0, MY1 = -1.71, 5.61           # 7.32 m, centered on east lobe
PX1 = 11.92                      # porch east face (inside footprint edge)
PY0, PY1 = -0.55, 4.45           # porch width 5.0 m
EAVE, PEAK = 3.5, 6.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"east": ([MX1, MY0], [MX1, MY1]), "north": ([MX1, MY1], [MX0, MY1]),
             "west": ([MX0, MY1], [MX0, MY0]), "south": ([MX0, MY0], [MX1, MY0])}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall")
        B.strip(a, bb, 0, 0.42, "trim", 0.05)          # rock/cement foundation
        B.strip(a, bb, EAVE-0.34, EAVE, "trim", 0.07)  # wide frieze board
    # front-gable roof, ridge E-W, shingle gable ends, gable returns
    B.gable(MX0, MX1, MY0, MY1, EAVE, PEAK, axis="x", mat="roof",
            over=0.42, gable_mat="accent")
    for gx in (MX0, MX1):
        for gy in (MY0, MY1):  # gable returns: short eave stubs
            B.box("trim", gx-0.45, gx+0.45, gy-0.09, gy+0.09, EAVE-0.28, EAVE-0.08)
    # east original fenestration (partly behind porch): door + 2/2 each side
    e = faces["east"]
    B.door(e[0], e[1], 0.5, w=1.0, h0=0.42, h1=2.55, transom=True)
    for t in (0.18, 0.82):
        B.rect(e[0], e[1], t, 0.92, 1.15, 2.75, mat="accent", mullions=1)
    B.steps(e[0], e[1], 0.5, w=1.8, top=0.42, n=3)
    # enclosed porch: blank east gable face, door on north side
    pf = {"east": ([PX1, PY0], [PX1, PY1]), "north": ([PX1, PY1], [MX1, PY1]),
          "south": ([MX1, PY0], [PX1, PY0])}
    for a, bb in pf.values():
        B.wall(a, bb, 2.55, "wall")
        B.strip(a, bb, 0, 0.35, "trim", 0.05)
    B.gable(MX1-0.1, PX1, PY0, PY1, 2.55, 4.05, axis="x", mat="roof",
            over=0.3, gable_mat="wall")
    B.door(pf["north"][0], pf["north"][1], 0.5, w=0.95, h0=0.1, h1=2.2,
           transom=False)
    B.steps(pf["north"][0], pf["north"][1], 0.5, w=1.5, top=0.3, n=2)
    # north ribbon: pair + triple + pair = seven 2/2 windows
    n = faces["north"]
    for x in (8.9, 8.05, 6.35, 5.5, 4.65, 2.95, 2.1):
        t = (MX1 - x) / (MX1 - MX0)
        B.rect(n[0], n[1], t, 0.78, 1.2, 2.85, mat="accent", mullions=1)
    # south: no openings (photo p.23). West: door south side, boarded look
    w = faces["west"]
    B.door(w[0], w[1], 0.72, w=0.95, h0=0.25, h1=2.35, transom=False)
    B.steps(w[0], w[1], 0.72, w=1.4, top=0.25, n=2)
    # brick chimney (materials list; position inferred near west ridge)
    B.chimney(0.6, (MY0+MY1)/2, PEAK-1.2, PEAK+0.55, w=0.62, mat="accent")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Big Arm School", GERS, B,
        [0.78, 0.74, 0.66, 1], [0.55, 0.55, 0.56, 1], [0.45, 0.38, 0.30, 1],
        EAVE, PEAK+0.55,
        "Manual bespoke from S7+Text-PDF photos pp.20-23 viewed (Photos PDF not-digitized placeholder). 36x24ft front-gable clapboard school, shingle gables+returns, enclosed east porch with north door, north seven-window ribbon, blank south, west door. Eave 3.5/peak 6.6m photo proportion (manifest 5.0/7.91 rejected, flagged). ML footprint merged 22.85x14.48m; model anchored on east lobe, west lobe empty (major mismatch). Outhouses not modeled. No generator, no photo textures.",
        texture="clapboard")
