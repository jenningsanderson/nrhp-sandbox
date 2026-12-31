#!/usr/bin/env python3
"""Pawtuxet Valley Dyeing Company (05001296), Coventry, Kent County, RI.
Evidence: Pawtuxet Valley Dyeing Co Mill: connected single/multi-story rubblestone, brick and frame buildings, irregular footprint, flat built-up roofs, segmental-arch brick windows (1911-22 vocabulary). Photos PDF is placeholder (no photos); text only.
Evidence: Pearce Brothers Woolen Mill (pre-1859) north end: 2-story, 84x40ft, parged rubblestone, granite quoins/lintels, 12 north bays, diamond anchor washers. Finishing Room (1921) south leg: 1-story, 165x45ft, brick, flat roof, Howard Ave elevation. Boiler house/chimney historically 70ft iron stack (gone).
Evidence: Complex of 3 contributing buildings + dam/tailrace - MAIN MILL only (Pearce + Finishing masses), pump houses/dam unmodelled.
Match: REASSIGNED: top candidate b927219a score 68.9 area 270m2 rejected as small fragment/pump-house-scale piece, not the sprawling main Mill; chosen ab99515e score 67.2 dist 2.8m area 3490m2 polygon-overlap 1.00, size/plan convergence with described irregular Mill (current name Hop's Athletic Performance). Identity: reassigned with evidence, complex merged footprint.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 18 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 judge fix (candidate; see README stage-5 note)."""
import math, sys
from pathlib import Path
REF="05001296"; NAME="Pawtuxet Valley Dyeing Company"; GERS="ab99515e-5182-4e5e-a396-0c74d3ce7107"
ANG=18; EAVE=7.6; TOTAL=9.0
WALL=[0.72, 0.66, 0.57]; ROOF=[0.18, 0.17, 0.16]; ACCENT=[0.48, 0.27, 0.19]; TEXTURE="stucco"
ANCHOR=(-71.53720095294118, 41.723529776470585)
FOOTPRINTS=[
 {'gersId': 'ab99515e-5182-4e5e-a396-0c74d3ce7107', 'version': 3, 'outline': [[-71.5370082, 41.7239683], [-71.5370556, 41.723938], [-71.5376265, 41.7235899], [-71.5376469, 41.7235727], [-71.5375256, 41.7234679], [-71.5374294, 41.7235164], [-71.5374064, 41.7234992], [-71.5373577, 41.7235306], [-71.5373008, 41.7234922], [-71.5374186, 41.7233972], [-71.5373021, 41.7233325], [-71.5371938, 41.7234255], [-71.5370732, 41.7233426], [-71.5369486, 41.7232374], [-71.5366426, 41.7234042], [-71.5368498, 41.723571], [-71.5366304, 41.7237206], [-71.5370082, 41.7239683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000012000000c42ba4575ee251c09deb45feaadc44408e88731e5fe251c0732a1900aadc4440a1bdfa7868e251c0a31b06989edc4440ee128bce68e251c0a363bd079edc4440d130c6d166e251c0581a9d989adc44402b3a483e65e251c0510f762f9cdc44404f2ad0dd64e251c051572d9f9bdc44403ef08c1164e251c0df5394a69cdc44405607e52263e251c09ff474649bdc4440c6d0fb1065e251c04d028a4798dc44409ee4582863e251c024d1cb2896dc44404ba71a6261e251c0d5cbef3499dc4440b76345685fe251c0dd66857d96dc44408328a95d5de251c03e1f0a0b93dc4440fc28345a58e251c0ff64428298dc44404e7743bf5be251c0c1aa7af99ddc44408682082758e251c083386ae0a2dc4440c42ba4575ee251c09deb45feaadc4440",-71.53720095294118,41.723529776470585)
T,_th=uv_transform(ANG)

# --- stage-5 helpers: segmented walls/bands and explicit-offset window
# panels, so long facades survive painter-sorted rendering (judge
# regression note: single-quad walls swallowed facade windows). ---
def _panels(s, axis, fixed, c, w, h0, h1, mat, off):
    if axis == "u":
        a, b = (c - w / 2, fixed + off), (c + w / 2, fixed + off)
    else:
        a, b = (fixed + off, c - w / 2), (fixed + off, c + w / 2)
    s.B.g.quad(mat, P(s.T(*a), h0), P(s.T(*b), h0), P(s.T(*b), h1),
               P(s.T(*a), h1), u=1, v=1)

def winp(s, axis, fixed, c, w, h0, h1, off, mat="roof", arch=False):
    sgn = 1 if off >= 0 else -1
    _panels(s, axis, fixed, c, w + 0.26, h0 - 0.1, h1 + 0.1, "trim", off * 0.55)
    _panels(s, axis, fixed, c, w, h0, h1, mat, off)
    if arch:  # stepped segmental-arch head
        _panels(s, axis, fixed, c, w * 0.72, h1, h1 + w * 0.2, mat, off)
        _panels(s, axis, fixed, c, w * 0.4, h1 + w * 0.2, h1 + w * 0.32, mat, off)
    _panels(s, axis, fixed, c, 0.07, h0, h1, "trim", off + sgn * 0.035)
    _panels(s, axis, fixed, c, w + 0.34, h0 - 0.22, h0 - 0.1, "trim", off * 0.8)

def segwalls(s, u0, u1, v0, v1, h0, h1, mat="wall", step=2.6):
    sides = [((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)),
             ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0))]
    nz = max(1, math.ceil((h1 - h0) / 3.4))
    for a, b in sides:
        n = max(1, math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
        for i in range(n):
            p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
            q = (a[0] + (b[0] - a[0]) * (i + 1) / n,
                 a[1] + (b[1] - a[1]) * (i + 1) / n)
            for j in range(nz):
                s.seg(p, q, h0 + (h1 - h0) * j / nz,
                      h0 + (h1 - h0) * (j + 1) / nz, mat)

def flatroof(s, u0, u1, v0, v1, h, mat="roof", t=0.45):
    if u1 - u0 >= v1 - v0:
        n = max(1, math.ceil((u1 - u0) / 3.0))
        for i in range(n):
            s.box(u0 + (u1 - u0) * i / n - 0.05, u0 + (u1 - u0) * (i + 1) / n + 0.05,
                  v0 - 0.25, v1 + 0.25, h, h + t, mat=mat)
    else:
        n = max(1, math.ceil((v1 - v0) / 3.0))
        for i in range(n):
            s.box(u0 - 0.25, u1 + 0.25, v0 + (v1 - v0) * i / n - 0.05,
                  v0 + (v1 - v0) * (i + 1) / n + 0.05, h, h + t, mat=mat)

def band2(s, u0, u1, v0, v1, h0, h1, mat="trim", off=0.1):
    for axis, fixed, c0, c1, sgn in (("u", v0, u0, u1, -1), ("u", v1, u0, u1, 1),
                                      ("v", u0, v0, v1, -1), ("v", u1, v0, v1, 1)):
        n = max(1, math.ceil((c1 - c0) / 2.6))
        for i in range(n):
            _panels(s, axis, fixed, c0 + (c1 - c0) * (i + 0.5) / n,
                    (c1 - c0) / n + 0.02, h0, h1, mat, sgn * off)

def block(s, u0, u1, v0, v1, h, mat="wall", cornice=None):
    segwalls(s, u0, u1, v0, v1, 0, h, mat)
    flatroof(s, u0, u1, v0, v1, h)
    if cornice:
        band2(s, u0, u1, v0, v1, h - 0.55, h, cornice, 0.12)

def quoins(s, u, v, h):
    z = 0.4
    while z < h - 0.4:
        s.box(u - 0.32, u + 0.32, v - 0.32, v + 0.32, z, z + 0.55, mat="trim")
        z += 1.1

def anchors(s, axis, fixed, centres, h, off):
    for c in centres:  # diamond anchor washers, as small trim squares
        _panels(s, axis, fixed, c, 0.34, h - 0.17, h + 0.17, "trim", off)

def panel_seg(s, a, b, h0, h1, mat, offv=(0.0, 0.0)):
    a2 = (a[0] + offv[0], a[1] + offv[1]); b2 = (b[0] + offv[0], b[1] + offv[1])
    s.B.g.quad(mat, P(s.T(*a2), h0), P(s.T(*b2), h0), P(s.T(*b2), h1),
               P(s.T(*a2), h1), u=1, v=1)

def win_seg(s, centre, dirv, w, h0, h1, offv, mat="roof", arch=False):
    def seg(ww, hh0, hh1, mm, oo):
        a = (centre[0] - dirv[0] * ww / 2, centre[1] - dirv[1] * ww / 2)
        b = (centre[0] + dirv[0] * ww / 2, centre[1] + dirv[1] * ww / 2)
        panel_seg(s, a, b, hh0, hh1, mm, oo)
    seg(w + 0.26, h0 - 0.1, h1 + 0.1, "trim", (offv[0] * 0.55, offv[1] * 0.55))
    seg(w, h0, h1, mat, offv)
    if arch:
        seg(w * 0.72, h1, h1 + w * 0.2, mat, offv)
        seg(w * 0.4, h1 + w * 0.2, h1 + w * 0.32, mat, offv)
    seg(0.07, h0, h1, "trim", (offv[0] * 1.35, offv[1] * 1.35))

def rrect(s, cx, cy, ax, ay, L, W, h0, h1, mat="wall", cap="roof"):
    """Rotated rectangle (skew/V-plan masses): segmented walls + cap strips."""
    bx, by = -ay, ax
    cs = [(cx + ax * L / 2 * su + bx * W / 2 * sv,
           cy + ay * L / 2 * su + by * W / 2 * sv)
          for su, sv in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    nz = max(1, math.ceil((h1 - h0) / 3.4))
    for i in range(4):
        a, b = cs[i], cs[(i + 1) % 4]
        n = max(1, math.ceil(math.hypot(b[0] - a[0], b[1] - a[1]) / 2.6))
        for k in range(n):
            p = (a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n)
            q = (a[0] + (b[0] - a[0]) * (k + 1) / n,
                 a[1] + (b[1] - a[1]) * (k + 1) / n)
            for j in range(nz):
                s.seg(p, q, h0 + (h1 - h0) * j / nz,
                      h0 + (h1 - h0) * (j + 1) / nz, mat)
    if cap:
        n = max(1, math.ceil(L / 3.0))
        for k in range(n):
            t0, t1 = -L / 2 + L * k / n, -L / 2 + L * (k + 1) / n
            pts = [(cx + ax * t + bx * W / 2 * sv, cy + ay * t + by * W / 2 * sv)
                   for t, sv in ((t0, -1), (t1, -1), (t1, 1), (t0, 1))]
            s.B.g.quad(cap, *[P(s.T(*p), h1 + 0.25) for p in pts], u=1, v=1)
    return cs

def build():
    s = UVSculptor(PTS, T, _th)
    # stage-5 largest first: rebuilt to text dimensions (Pearce 84x40ft,
    # Finishing 165x45ft at its V skew with 80%-length 6ft box monitor);
    # invented chimney deleted (70ft iron stack gone); materials split
    # parged-rubblestone (wall) vs brick (accent), glass dark (roof).
    block(s, 0, 25.6, 18, 30.2, 7.6, cornice="trim")     # Pearce 25.6x12.2m
    block(s, 25.6, 43, 15, 27, 7.0)                      # east addition
    block(s, -6, 0, 15, 26, 7.0)                         # west addition 20x36ft
    block(s, -2, 38, 10, 17.5, 5.6)                      # south addition 175x25ft
    block(s, -8, 4, 2, 13, 6.2, mat="accent")            # boiler house 40x36ft
    # Finishing Room: east leg of the V, length axis at skew (0.722,-0.692)
    rrect(s, 11, -11, 0.722, -0.692, 50.3, 13.7, 0, 4.8, mat="accent")
    rrect(s, 11, -11, 0.722, -0.692, 40.2, 6.0, 4.8, 6.63, mat="trim")
    for t in range(-18, 19, 3):  # monitor glazing, both long sides
        for sgn in (-1, 1):
            c = (11 + 0.722 * t + 0.692 * 3.0 * sgn,
                 -11 - 0.692 * t + 0.722 * 3.0 * sgn)
            win_seg(s, c, (0.722, -0.692), 1.9, 5.15, 6.35,
                    (0.692 * 0.1 * sgn, 0.722 * 0.1 * sgn))
    for t in range(-24, 25, 3):  # exposed rafter tails under eaves
        for sgn in (-1, 1):
            cx = 11 + 0.722 * t + 0.692 * 7.0 * sgn
            cy = -11 - 0.692 * t + 0.722 * 7.0 * sgn
            s.box(cx - 0.1, cx + 0.1, cy - 0.1, cy + 0.1, 4.35, 4.8, mat="trim")
    # Howard Ave short elevation: 4 segmental-arch bays + date plaque
    end = (11 + 0.722 * 25.15, -11 - 0.692 * 25.15)
    for off in (-4.8, -1.6, 1.6, 4.8):
        c = (end[0] + 0.692 * off, end[1] + 0.722 * off)
        win_seg(s, c, (0.692, 0.722), 2.0, 0.8, 3.6, (0.072, -0.069), arch=True)
    plaque = (end[0], end[1])
    panel_seg(s, (plaque[0] - 0.692 * 1.3, plaque[1] - 0.722 * 1.3),
              (plaque[0] + 0.692 * 1.3, plaque[1] + 0.722 * 1.3),
              4.0, 4.55, "trim", (0.072, -0.069))
    # Skein Dye House: west leg of the V, 125ft long, monitor 80% length
    rrect(s, -13, 0, 0.28, -0.96, 38.0, 18.0, 0, 4.8, mat="accent")
    rrect(s, -13, 0, 0.28, -0.96, 30.4, 7.0, 4.8, 6.4, mat="trim")
    for t in range(-14, 15, 3):
        for sgn in (-1, 1):
            c = (-13 + 0.28 * t + 0.96 * 3.5 * sgn, -0.96 * t - 0.28 * 3.5 * sgn)
            win_seg(s, c, (0.28, -0.96), 1.9, 5.1, 6.1,
                    (0.096 * sgn, -0.028 * sgn))
    for t in range(-16, 17, 4):  # Skein west-wall segmental-arch bays
        c = (-13 + 0.28 * t - 0.96 * 9.0, -0.96 * t + 0.28 * 9.0)
        win_seg(s, c, (0.28, -0.96), 1.8, 1.0, 3.8, (-0.096, 0.028), arch=True)
    # Old Office at V vertex, 60x53ft two-storey, 5-bay Howard elevation
    block(s, -6, 12, -36, -20, 7.0, mat="accent", cornice="trim")
    for k in range(5):
        u = -3.6 + k * 3.6
        winp(s, "u", -36, u, 1.7, 0.9, 3.2, -0.09, arch=True)
        winp(s, "u", -36, u, 1.7, 4.2, 6.4, -0.09)
    _panels(s, "u", -36, 3.6, 2.6, 3.45, 3.95, "trim", -0.1)  # 1921 lintel
    # New Warehouse (non-contributing, parallelogram plan) fills east lobe
    rrect(s, 36, 2, 0.24, 0.97, 38.0, 15.0, 0, 7.5, mat="trim")
    for t in range(-15, 16, 5):
        c = (36 + 0.24 * t + 0.97 * 7.5, 2 + 0.97 * t - 0.24 * 7.5)
        win_seg(s, c, (0.24, 0.97), 1.8, 1.2, 3.2, (0.097, -0.024))
        win_seg(s, c, (0.24, 0.97), 1.8, 4.4, 6.4, (0.097, -0.024))
    # Pearce north elevation: 12 regular bays x2, diamond anchors, quoins
    for k in range(12):
        u = 1.6 + k * 2.05
        winp(s, "u", 30.2, u, 1.15, 1.2, 3.2, 0.09)
        winp(s, "u", 30.2, u, 1.15, 4.4, 6.8, 0.09)
    anchors(s, "u", 30.2, [2.6 + k * 2.05 for k in range(11)], 3.8, 0.1)
    for qx, qy in ((0, 30.2), (25.6, 30.2)):
        quoins(s, qx, qy, 7.6)
    for k in range(6):
        u = 28 + k * 2.8
        winp(s, "u", 27, u, 1.2, 1.2, 3.0, 0.09)
        winp(s, "u", 27, u, 1.2, 4.2, 6.2, 0.09)
    for k in range(10):
        u = 0.5 + k * 4.0
        winp(s, "u", 10, u, 1.4, 1.2, 3.6, -0.09)
    for k in range(3):
        u = -5.5 + k * 3.5
        winp(s, "u", 13, u, 1.3, 3.6, 5.4, 0.09, arch=True)
    winp(s, "u", 15, -3, 1.8, 0.1, 3.0, -0.09)  # west addition door
    band2(s, 0, 25.6, 18, 30.2, 3.7, 3.95, "trim", 0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m (2-story Pearce block)/monitor 6.9m; Overture height 6.19m corroborates low mill masses. No photos (placeholder PDF).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
