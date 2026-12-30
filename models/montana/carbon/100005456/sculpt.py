#!/usr/bin/env python3
"""MANUAL bespoke: Sage Creek Ranger Station (100005456), Pryor Mts, Bridger vicinity, listed 2020-08-17.
NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked
2026-12-17 sequentially); property is federal (Custer Gallatin NF) and absent
from Montana SHPO ArcGIS nomination layer. Sculpted from Forest Service /
Recreation.gov description + Recreation.gov cabin photograph viewed.
Evidence: built 1892 as line cabin, Pryor Mountain Ranger District office
from 1908, character reminiscent of 1920s when north wing + kitchen added to
original squared building; sawn-log construction (FS log-preservation
manual). Photo: dark-brown horizontal logs with white chinking, white window
trim, low-pitch dark shingle gable roofs, inset front porch with white
square posts on concrete base between two wings, paired window in one gable
end, small window in other, screen doors/windows opening on porch, metal
stovepipe chimney, ADA ramp (modern, omitted). Outhouse in photo is a
separate resource, not modeled.
Footprint ML L-shape 12.4x13.8m: south range + north-east wing, NW notch;
model follows that L (south range = original + porch frontage facing south,
NE wing = 1920s north wing), porch recessed into south face between wing
ends as photographed - ML polygon does not show porch inset, flagged.
Heights by photo proportion: eave 2.9m, ridge 4.7m; manifest area-default
5.0/7.14m rejected as too tall for single-story log cabin (flagged).
Local: u W->E, v S->N. South range u[-6.5,5.7] v[-6.2,1.5];
north wing u[-3.4,5.2] v[1.5,7.3]."""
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
 {'gersId':'f7f67866-252d-4927-86a9-334f62e96d54','version':4,
  'outline':[[-108.5576612,45.2085389],[-108.5576581,45.2084899],[-108.5577023,45.2084885],[-108.5576979,45.2084176],[-108.5575439,45.2084224],[-108.5575514,45.2085423],[-108.5576612,45.2085389]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005456", "f7f67866-252d-4927-86a9-334f62e96d54"
def T(u, v): return [u, v]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 2.9, 4.7
def log_walls(B, segs, eave=EAVE):
    for seg in segs:
        B.wall(seg[0], seg[1], eave, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)      # concrete base
        # white chinking lines between log courses
        h = 0.72
        while h < eave - 0.1:
            B.strip(seg[0], seg[1], h, h+0.055, "trim", 0.035)
            h += 0.36
def gable_roof(B, u0, u1, v0, v1, eave, ridge, axis="u"):
    g = B.g; ov = 0.38
    if axis == "u":   # ridge along u, gables at u ends
        rv = (v0+v1)/2
        B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                    (T(u1+ov, rv), ridge), (T(u0-ov, rv), ridge))
        B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                    (T(u0-ov, rv), ridge), (T(u1+ov, rv), ridge))
        for u in (u0, u1):
            g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, rv), ridge))
    else:             # ridge along v, gables at v ends
        ru = (u0+u1)/2
        B.roof_quad("roof", (T(u1+ov, v0-ov), eave), (T(u1+ov, v1+ov), eave),
                    (T(ru, v1+ov), ridge), (T(ru, v0-ov), ridge))
        B.roof_quad("roof", (T(u0-ov, v1+ov), eave), (T(u0-ov, v0-ov), eave),
                    (T(ru, v0-ov), ridge), (T(ru, v1+ov), ridge))
        for v in (v0, v1):
            g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(ru, v), ridge))
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # south range walls (front wall recessed behind porch between u[-4.2,3.4])
    log_walls(B, [S(-6.5, -6.2, -4.2, -6.2), S(3.4, -6.2, 5.7, -6.2),   # wing fronts
                  S(5.7, -6.2, 5.7, 1.5), S(5.7, 1.5, -6.5, 1.5),       # east + north (partly internal)
                  S(-6.5, 1.5, -6.5, -6.2)])                            # west gable end wall
    # recessed porch back wall + porch side cheeks
    log_walls(B, [S(-4.2, -4.55, 3.4, -4.55),
                  S(-4.2, -6.2, -4.2, -4.55), S(3.4, -4.55, 3.4, -6.2)])
    # north wing walls
    log_walls(B, [S(-3.4, 1.5, -3.4, 7.3), S(-3.4, 7.3, 5.2, 7.3),
                  S(5.2, 7.3, 5.2, 1.5)])
    gable_roof(B, -6.5, 5.7, -6.2, 1.5, EAVE, RIDGE, axis="u")          # south range
    gable_roof(B, -3.4, 5.2, 1.5, 7.3, EAVE-0.15, RIDGE-0.35, axis="v") # north wing
    # porch: concrete deck/base, white posts, porch roof under main eave
    g.box("trim", [-0.4, 0.28, 5.38], [7.9, 0.56, 1.75])
    for i in range(6):
        u = -4.0 + i*1.45
        B.column(u, -6.05, 0.55, 2.62, r=0.09, square=True)
    B.roof_quad("roof", (T(-4.45, -6.55), 2.62), (T(3.65, -6.55), 2.62),
                (T(3.65, -4.4), 3.05), (T(-4.45, -4.4), 3.05))
    # porch back wall: screen door + windows (photo)
    pw = S(-4.2, -4.55, 3.4, -4.55)
    def atp(u): return (u+4.2)/7.6
    B.door(pw[0], pw[1], atp(-1.6), w=0.95, h0=0.55, h1=2.5, transom=False)
    B.door(pw[0], pw[1], atp(1.15), w=0.95, h0=0.55, h1=2.5, transom=False)
    for u in (-3.3, -0.2, 2.5):
        B.rect(pw[0], pw[1], atp(u), 0.95, 1.15, 2.45, mullions=1)
    # wing fronts: paired window west (photo left), small window east
    wf = S(-6.5, -6.2, -4.2, -6.2)
    B.rect(wf[0], wf[1], 0.5, 1.25, 1.25, 2.25, mullions=1)
    ef = S(3.4, -6.2, 5.7, -6.2)
    B.rect(ef[0], ef[1], 0.5, 0.8, 1.45, 2.2, mullions=0)
    # west + east gable-end windows, north wing windows (partly inferred)
    wend = S(-6.5, 1.5, -6.5, -6.2)
    B.rect(wend[0], wend[1], 0.5, 1.0, 1.2, 2.25, mullions=1)
    eend = S(5.7, -6.2, 5.7, 1.5)
    B.rect(eend[0], eend[1], 0.45, 0.95, 1.2, 2.25, mullions=1)
    nw_w = S(-3.4, 1.5, -3.4, 7.3)
    B.rect(nw_w[0], nw_w[1], 0.55, 0.95, 1.2, 2.25, mullions=1)
    nw_n = S(-3.4, 7.3, 5.2, 7.3)
    for t in (0.3, 0.7):
        B.rect(nw_n[0], nw_n[1], t, 0.95, 1.2, 2.25, mullions=1)
    nw_e = S(5.2, 7.3, 5.2, 1.5)
    B.rect(nw_e[0], nw_e[1], 0.5, 0.95, 1.2, 2.25, mullions=1)
    B.door(nw_e[0], nw_e[1], 0.85, w=0.9, h0=0.15, h1=2.25, transom=False)
    # metal stovepipe chimney with cone cap near ridge (photo)
    g.cylinder("accent", [1.8, RIDGE-0.35, 2.35], 0.16, 1.05, segments=10)
    g.cone("accent", [1.8, RIDGE+0.42, 2.35], 0.36, 0.38, segments=10)
    # log corner notching suggestion: short trim-end boxes at main corners
    for u, v in [(-6.5, -6.2), (5.7, -6.2), (-6.5, 1.5), (5.2, 7.3), (-3.4, 7.3)]:
        g.box("wall", [u, EAVE/2, -v], [0.34, EAVE, 0.34])
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Sage Creek Ranger Station", GERS, B,
      [0.30, 0.19, 0.13, 1], [0.23, 0.21, 0.20, 1], [0.35, 0.36, 0.38, 1],
      EAVE, RIDGE+0.61,
      "Manual bespoke from Forest Service/Recreation.gov description + Recreation.gov cabin photo viewed; NPS Text/Photos PDFs are Unknown-Asset placeholders, no nomination text read, flagged. 1892 sawn-log cabin, 1920s north wing, dark logs/white chinking, low-pitch gable roofs, inset south porch with white posts on concrete base between wings, stovepipe chimney; outhouse separate, not modeled. Eave 2.9/ridge 4.7m by photo proportion; manifest area-default 5.0/7.14m rejected. ML L-footprint followed; porch inset not in polygon. No generator, no photo textures.",
      texture="clapboard")
