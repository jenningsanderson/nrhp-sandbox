#!/usr/bin/env python3
"""Harris Mill (07000761), Coventry, Kent County, RI.
Evidence: Harris Mill Main Mill (1850): 3.5-story, 172ft N-S x 48ft E-W, 21 bays, parged rubblestone, granite lintels/sills, diamond anchor washers, moderate gable roof with full-length clerestory monitor (asphalt shingles), 4.5-story west stair tower with shallow pyramidal roof (former belfry gone), east toilet tower.
Evidence: South elevation granite '1850' date block; 16/12 sash; fire escape south. Photos PDF is placeholder (no photos); text only.
Evidence: Complex of 10 connected contributing buildings - MAIN MILL (1850) ONLY modelled, north addition/spinning/weave/boiler etc. flagged unmodelled; chosen footprint merges whole complex.
Match: Chosen a0294b44 score 138.0 dist 0.0 point-in-footprint, polygon-overlap 0.95, name 'Harris Mill Lofts' name-sim 0.79; no rival. Identity: convergent; footprint merged complex, main building only.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 72 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 judge fix (candidate; see README stage-5 note)."""
import math, sys
from pathlib import Path
REF="07000761"; NAME="Harris Mill"; GERS="a0294b44-4e87-4d0a-a701-4345277fecb6"
ANG=72; EAVE=11.5; TOTAL=30.5
WALL=[0.7, 0.64, 0.55]; ROOF=[0.18, 0.17, 0.16]; ACCENT=[0.48, 0.27, 0.19]; TEXTURE="stucco"
ANCHOR=(-71.53590473333334, 41.725320555555555)
FOOTPRINTS=[
 {'gersId': 'a0294b44-4e87-4d0a-a701-4345277fecb6', 'version': 1, 'outline': [[-71.5351598, 41.7255003], [-71.5353641, 41.7252363], [-71.5355942, 41.7253355], [-71.5355769, 41.7253577], [-71.5356411, 41.7253854], [-71.5356266, 41.7254043], [-71.5357469, 41.7254562], [-71.5357772, 41.7254171], [-71.5359159, 41.7254769], [-71.5360084, 41.7253574], [-71.5360693, 41.7253837], [-71.5359349, 41.7255573], [-71.5360048, 41.7255874], [-71.5360284, 41.7255976], [-71.5361283, 41.7254686], [-71.5361929, 41.7254964], [-71.5359016, 41.7258728], [-71.5361367, 41.7259742], [-71.5363123, 41.7257473], [-71.5362633, 41.7257262], [-71.5362809, 41.7257035], [-71.5362437, 41.7256874], [-71.5363441, 41.7255577], [-71.5364173, 41.7255893], [-71.536469, 41.7255225], [-71.5364047, 41.7254948], [-71.5365508, 41.725306], [-71.5363897, 41.7252366], [-71.5364531, 41.7251548], [-71.5361243, 41.7250131], [-71.5359955, 41.7251796], [-71.5359196, 41.7251469], [-71.5358754, 41.725204], [-71.5357196, 41.7251368], [-71.5357501, 41.7250975], [-71.5355824, 41.7250253], [-71.5355648, 41.725048], [-71.5355246, 41.7250307], [-71.5356166, 41.7249119], [-71.5356749, 41.724937], [-71.5358302, 41.7247364], [-71.5357538, 41.7247034], [-71.5357217, 41.724745], [-71.5353507, 41.7245851], [-71.5347719, 41.7253331], [-71.5351598, 41.7255003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000002e00000092c8e30e40e251c07dde9e31dddc4440f53cc96743e251c09f2f078bd4dc4440593be52c47e251c05c902dcbd7dc44408e7f55e446e251c06eb36785d8dc44402fb99bf147e251c079ffc46dd9dc44408877cab447e251c05b70500cdadc4440bd9b5dad49e251c019d7aebfdbdc444051fc732c4ae251c0c63ab077dadc444003fa33724ce251c071c0536ddcdc444067182df64de251c0af74e382d8dc4440eff89bf54ee251c09746825fd9dc44403e12e5c14ce251c0e16fc50fdfdc4440f09f13e74de251c0e1b1440ce0dc44408bee0f4a4ee251c02e07d561e0dc444072bd12ed4fe251c030a3b327dcdc44403c7606fc50e251c0d0aee710dddc4440f17739364ce251c029876066e9dc4440dd2b4e1050e251c0b15efbb8ecdc4440533cd3f052e251c085549b49e5dc4440e2e24d2352e251c0d86c9b98e4dc44400bbe1f6d52e251c0df8b2fdae3dc4440e88b18d151e251c0440f2153e3dc4440c339347653e251c0356e2013dfdc44408d203aa954e251c0ede9341ce0dc44405794128255e251c08e01d9ebdddc4440edfa607454e251c083b57b03dddc444021a92ad956e251c0dacbb6d3d6dc444052da763554e251c05e6e8b8dd4dc44409f15623f55e251c0ca445bdfd1dc4440d1c54bdc4fe251c0f6d5b03acddc444067d311c04de251c0f9dc64afd2dc444044d2b8814ce251c0dc25169dd1dc4440c76e55c84be251c0d576137cd3dc4440e074dc3a49e251c024905c48d1dc44400a95c9ba49e251c0a774b0fecfdc44400b1467fb46e251c0e42208a1cddc4440e23895b146e251c0de03745fcedc444006cdf80846e251c0498c54cecddc4440760cd98a47e251c0997dc3e9c9dc44407032607f48e251c0865451bccadc4440634dc00a4be251c0421c9029c4dc44404b6d4eca49e251c06726bd14c3dc44407b50ab4349e251c04278b471c4dc44400119952f43e251c09ed55d34bfdc44407754ebb339e251c0689a0bb7d7dc444092c8e30e40e251c07dde9e31dddc4440",-71.53590473333334,41.725320555555555)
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
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.45)
    floors = ((1.2, 3.4), (4.4, 6.6), (7.6, 9.8))
    # stage-5 largest first: connected complex masses filling the merged
    # footprint (North Addition, Spinning Mill, brick Weave Shed, boiler/
    # engine/picker/waste/pump houses); Main Mill kept dimensionally exact.
    segwalls(s, -30, 22, 32, 47, 0, 11.5)               # Main Mill 52x15m
    s.roof_gable(-30, 22, 32, 47, 11.5, 14.2, axis="u")
    segwalls(s, -28, 20, 36.5, 42.5, 13.4, 14.8)        # clerestory monitor
    s.roof_gable(-28, 20, 36.5, 42.5, 14.8, 15.5, axis="u")
    segwalls(s, -6, 2, 47, 52, 0, 14.8)                 # west stair tower
    s.pyramid(-2, 49.5, 4.4, 2.9, 14.8, 16.5)
    block(s, -5, 1, 28.5, 32, 11.5)                     # east toilet tower
    block(s, 22, 50, 30, 52.5, 11.0, cornice="trim")    # North Addition 91x71ft
    block(s, 20, 24, 47, 51, 14.0)                      # freight elevator tower
    block(s, -4, 20, -18, 32, 8.0, cornice="trim")      # Spinning Mill 175x75ft
    block(s, -58, 30, -72, -34, 11.0, mat="accent")     # Weave Shed 322x122ft brick
    block(s, 18, 46, 22, 30, 7.0)                       # Boiler House No.4 91x27ft
    segwalls(s, 20, 44, 22.5, 25.5, 7.45, 8.9, mat="trim")  # its box monitor
    flatroof(s, 20, 44, 22.5, 25.5, 8.9, t=0.25)
    s.cyl(32, 26, 1.6, 0, 30.5, mat="accent", seg=14)   # 100ft chimney
    s.cyl(32, 26, 1.85, 28.6, 29.8, mat="accent", seg=14)
    segwalls(s, -16, 18, 24, 32, 0, 7.5)                # Boiler No.5 + Engine House
    s.roof_gable(-16, 18, 24, 32, 7.5, 9.0, axis="u")
    segwalls(s, -38, -18, 8, 32, 0, 7.0)                # Picker + Waste Houses
    s.roof_gable(-38, -18, 8, 32, 7.0, 8.6, axis="v")
    block(s, -10, -2, -24, -18, 4.0)                    # Pump Room 24x16ft
    # openings: Main Mill 21 bays both long faces, segmented panels
    for k in range(21):
        u = -27.5 + k * 2.45
        for h0, h1 in floors:
            if not (-7 < u < 3):
                winp(s, "u", 47, u, 1.15, h0, h1, 0.09)
            winp(s, "u", 32, u, 1.15, h0, h1, -0.09)
    for k in range(19):  # monitor sash, evenly spaced (no clamped duplicates)
        u = -26.2 + k * 2.45
        winp(s, "u", 42.5, u, 1.7, 13.55, 14.65, 0.09)
        winp(s, "u", 36.5, u, 1.7, 13.55, 14.65, -0.09)
    for v in (35, 39.5, 44):  # south gable elevation + attic
        for h0, h1 in floors:
            winp(s, "v", -30, v, 1.15, h0, h1, -0.09)
    winp(s, "v", -30, 39.5, 1.0, 11.8, 13.2, -0.09)
    _panels(s, "v", -30, 39.5, 2.6, 10.05, 10.75, "trim", -0.12)  # 1850 block
    # south double-switchback fire escape, centre bays
    for h in (3.9, 7.1):
        s.box(-31.7, -30.1, 36.8, 42.2, h, h + 0.18, mat="roof")
        s.box(-31.7, -31.5, 36.8, 42.2, h + 0.85, h + 1.0, mat="roof")
    for i in range(6):
        s.box(-31.6, -30.2, 37.2 + i * 0.8, 37.9 + i * 0.8,
              4.1 + i * 0.5, 4.3 + i * 0.5, mat="roof")
        s.box(-31.6, -30.2, 41.2 - i * 0.8, 41.9 - i * 0.8,
              7.3 + i * 0.5, 7.5 + i * 0.5, mat="roof")
    winp(s, "u", 52, -2, 1.6, 0.1, 3.2, 0.09)           # stair tower door
    for h0, h1 in ((4.4, 6.6), (7.6, 9.8), (11.0, 13.2)):
        winp(s, "u", 52, -2, 1.4, h0, h1, 0.09)
        winp(s, "v", -6, 49.5, 1.1, h0, h1, -0.09)
    for u in (-3.8, -0.2):  # toilet tower tall narrow windows, east face
        for h0, h1 in floors:
            winp(s, "u", 28.5, u, 0.8, h0, h1 + 0.4, -0.09)
    for h0, h1 in floors:
        winp(s, "v", -5, 30.2, 0.8, h0, h1 + 0.4, -0.09)
    # complex fenestration, regular rhythms
    for k in range(9):
        u = 25 + k * 2.75
        for h0, h1 in floors:
            winp(s, "u", 52.5, u, 1.5, h0, h1, 0.09)
    for k in range(5):
        v = 34 + k * 3.75
        for h0, h1 in floors:
            winp(s, "v", 50, v, 1.5, h0, h1, 0.09)
    for k in range(13):
        v = -14.5 + k * 3.5
        for h0, h1 in floors[:2]:
            winp(s, "v", -4, v, 1.6, h0, h1, -0.09, arch=True)
            winp(s, "v", 20, v, 1.6, h0, h1, 0.09, arch=True)
    for k in range(31):  # Weave Shed east elevation, 35-bay rhythm (31 shown)
        u = -55 + k * 2.8
        for h0, h1 in floors:
            winp(s, "u", -72, u, 1.6, h0, h1, -0.09, arch=True)
    for k in range(8):
        v = -67 + k * 4.3
        for h0, h1 in floors:
            winp(s, "v", 30, v, 1.6, h0, h1, 0.09, arch=True)
            winp(s, "v", -58, v, 1.6, h0, h1, -0.09, arch=True)
    for k in range(9):
        u = 21 + k * 2.9
        winp(s, "u", 22, u, 1.4, 3.8, 6.2, -0.09, arch=True)  # Boiler No.4
    for k in range(8):
        u = -13 + k * 4.0
        winp(s, "u", 24, u, 1.4, 3.6, 6.0, -0.09, arch=True)  # Engine House
    for k in range(6):
        v = 11 + k * 3.6
        winp(s, "v", -38, v, 1.3, 1.2, 3.4, -0.09)
        winp(s, "v", -38, v, 1.3, 4.2, 6.2, -0.09)
    # features: segmented bands (no triangular band face), anchors, cornice
    band2(s, -30, 22, 32, 47, 10.9, 11.5, "trim", 0.12)
    for h in (3.9, 7.1):
        band2(s, -30, 22, 32, 47, h, h + 0.25, "trim", 0.08)
        anchors(s, "u", 47, [-26.3 + k * 2.45 for k in range(20)], h + 0.55, 0.1)
        anchors(s, "u", 32, [-26.3 + k * 2.45 for k in range(20)], h + 0.55, -0.1)
    band2(s, -58, 30, -72, -34, 10.45, 11.0, "trim", 0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.5m (3.5 stories)/monitor ridge 15.5m, stair tower 16.5m, boiler chimney 100ft=30.5m; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
