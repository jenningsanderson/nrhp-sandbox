#!/usr/bin/env python3
"""Royal Mill Complex (04000377), West Warwick, Kent County, RI.
Evidence: Royal Mill (1890/1920): 5-story, 450-ft long, 50-ft wide, coursed rubble granite, flat asphalt/gravel roof, stepped brick cornice; facade 17 bays + north tower + 36 bays + south clock tower.
Evidence: Two square crenellated towers, quoined corners, granite ashlar belt course, entrance + 3 stories rectangular windows + 5th-story round-arch window; south tower clock extension, 'Royal Mills' panel. 6/9 sash, rock-faced granite lintels/sills. Photo 1 viewed: twin stone towers over long mill, Providence St frontage.
Evidence: Complex (7 contributing buildings: middle/south extensions, boiler house+190ft chimney, office, weave shed across river, waste house, storehouse) - MAIN MILL ONLY modelled, rest flagged unmodelled; chosen footprint merges complex masses.
Match: Chosen 0d785502 score 66.9 dist 20.4m area 4777m2 name 'Royal Mills', polygon-overlap 1.00, margin over 6a227446 (54.1, adjacent complex mass). Identity: convergent name+polygon; footprint merged/complex, main building only.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 46 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement,
stage-5 judge fix (candidate; see README stage-5 note)."""
import math, sys
from pathlib import Path
REF="04000377"; NAME="Royal Mill Complex"; GERS="0d785502-d564-4826-977b-ea3b63cba01f"
ANG=46; EAVE=17.5; TOTAL=58.0
WALL=[0.58, 0.53, 0.47]; ROOF=[0.2, 0.19, 0.18]; ACCENT=[0.48, 0.28, 0.2]; TEXTURE="stone"
ANCHOR=(-71.5160009586207, 41.71371906896552)
FOOTPRINTS=[
 {'gersId': '0d785502-d564-4826-977b-ea3b63cba01f', 'version': 3, 'outline': [[-71.5165192, 41.7131939], [-71.5167546, 41.713038], [-71.5167932, 41.7130124], [-71.5166688, 41.7129199], [-71.5158656, 41.7134394], [-71.5159616, 41.713522], [-71.5160984, 41.7134335], [-71.516212, 41.7135313], [-71.5159593, 41.7136745], [-71.5160154, 41.7137252], [-71.5158381, 41.7138405], [-71.5157936, 41.7138015], [-71.5157367, 41.7138384], [-71.5157799, 41.7138787], [-71.5152866, 41.7142018], [-71.5152749, 41.7142095], [-71.5151813, 41.7141305], [-71.5150233, 41.7142353], [-71.5152381, 41.7144223], [-71.515629, 41.7141678], [-71.5156763, 41.7142055], [-71.5157532, 41.7141519], [-71.5157029, 41.7141117], [-71.5164902, 41.7136097], [-71.5165328, 41.7136484], [-71.5166084, 41.713602], [-71.5165426, 41.7135422], [-71.516439, 41.7134528], [-71.5166528, 41.7133124], [-71.5165192, 41.7131939]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001e00000064f08ba60ee151c0751a0ef049db4440afc3e28112e151c0126745d444db4440e432c92313e151c03cd285fd43db444045b7031a11e151c0749593f540db4440694826f103e151c0c45675fb51db44407a7fcd8305e151c0fe7c5bb054db4440266195c107e151c0772ff7c951db444060730e9e09e151c010165ffe54db44404be4277a05e151c09dbe9eaf59db4440dfce746506e151c0602aec585bdb4440f861ce7d03e151c0b80721205fdb44401cdf28c302e151c0fa2af9d85ddb444035f680d401e151c08250830e5fdb4440c99bb28902e151c0cfe7926060db44404ac4a574fae051c046dfeef66adb4440c7fc9243fae051c00b7f86376bdb4440b0c0fcbaf8e051c0bf49d3a068db4440648b4924f6e051c00a93f30f6cdb4440ce4939a9f9e051c03d049f3072db4440a1f7c61000e151c09a6db8d969db4440a0f42ad700e151c0c98ff8156bdb4440acb3b51902e151c02970575469db4440f37cbc4601e151c071981e0368db4440176de92c0ee151c0dfcd099057db4440ecd396df0ee151c0de6badd458db4440b0b5ad1c10e151c01b2e724f57db4440697fb1080fe151c06fa8ce5955db444041d829560de151c0ac9edd6b52db4440c2d8e7d610e151c067ea1ad24ddb444064f08ba60ee151c0751a0ef049db4440",-71.5160009586207,41.71371906896552)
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
    floors = ((1.2, 3.6), (4.6, 7.0), (8.0, 10.4), (11.4, 13.8), (14.8, 17.0))
    # stage-5 largest first: attached complex masses filling the merged
    # footprint (middle extension, northern ell, south extension, boiler
    # house + 190ft chimney, office); main mill kept dimensionally exact.
    block(s, -85, 52, -18, -3, 17.5)                    # main 137x15m
    block(s, -44, 24, -3, 16, 17.5, cornice="accent")   # middle extension 1a
    block(s, 24, 50, -3, 13, 14.0, cornice="accent")    # northern ell 90x60ft
    block(s, -101, -84, -19, 0, 10.5, cornice="trim")   # south extension 2
    block(s, -84, -62, -3, 9, 10.5, cornice="trim")
    block(s, -43, -34, 16, 25, 12.0, cornice="accent")  # boiler house 3
    s.cyl(-38.5, 21, 1.9, 0, 58.0, mat="accent", seg=14)  # 190ft chimney
    s.cyl(-38.5, 21, 2.25, 55.5, 57.0, mat="accent", seg=14)  # machicolation
    segwalls(s, -29, -17, -30, -18, 0, 6.8)             # office 40ft square
    s.roof_hip(-29, -17, -30, -18, 6.8, 9.2, inset=3.0)
    segwalls(s, 6, 14, -21, -10, 0, 22.5)               # north tower, raised
    segwalls(s, -84, -76, -21, -10, 0, 24.2)            # south clock tower
    # openings: full 53 bays = 17 north of north tower + 36 south of it
    bays = [16.2 + k * 2.24 for k in range(17)] + [-74.2 + k * 2.28 for k in range(36)]
    for u in bays:
        for h0, h1 in floors:
            winp(s, "u", -18, u, 1.25, h0, h1, -0.09)
            winp(s, "u", -3, u, 1.25, h0, h1, 0.09)
    for cu, top in ((10, 22.5), (-80, 24.2)):  # tower entrances/windows
        winp(s, "u", -21, cu, 1.8, 0.1, 3.6, -0.09)
        for h0, h1 in floors[1:4]:
            winp(s, "u", -21, cu, 1.4, h0, h1, -0.09)
        winp(s, "u", -21, cu, 1.7, 15.2, 18.6, -0.09, arch=True)
        band2(s, cu - 4, cu + 4, -21, -10, 14.4, 15.0, "trim", 0.14)  # belt
        for du in (-3.4, -1.7, 0, 1.7, 3.4):  # crenellations wrap all sides
            s.box(cu + du - 0.55, cu + du + 0.55, -21.25, -20.75, top, top + 1.0, mat="wall")
            s.box(cu + du - 0.55, cu + du + 0.55, -10.25, -9.75, top, top + 1.0, mat="wall")
        for dv in (-18.3, -15.5, -12.7):
            s.box(cu - 4.25, cu - 3.75, dv - 0.55, dv + 0.55, top, top + 1.0, mat="wall")
            s.box(cu + 3.75, cu + 4.25, dv - 0.55, dv + 0.55, top, top + 1.0, mat="wall")
        for qx in (cu - 4, cu + 4):
            for qy in (-21, -10):
                quoins(s, qx, qy, top)
    _panels(s, "u", -21, -80, 1.7, 19.9, 21.6, "trim", -0.07)   # clock
    _panels(s, "u", -21, -80, 1.45, 20.05, 21.45, "roof", -0.11)
    _panels(s, "u", -21, -80, 0.09, 20.75, 21.4, "trim", -0.14)
    _panels(s, "u", -21, -80, 0.62, 20.7, 20.8, "trim", -0.14)
    for u in (8.2, 11.8):  # inset 1855 / 1919 date panels (plain)
        _panels(s, "u", -21, u, 1.9, 12.55, 13.35, "trim", -0.09)
    _panels(s, "u", -21, -80, 5.0, 12.9, 13.5, "trim", -0.09)  # Royal Mills panel
    # extension fenestration, regular rhythms on exposed faces
    for k in range(22):
        u = -41 + k * 3.0
        for h0, h1 in floors:
            winp(s, "u", 16, u, 1.4, h0, h1, 0.09)
    for k in range(8):
        u = 27 + k * 3.0
        for h0, h1 in floors[:4]:
            winp(s, "u", 13, u, 1.4, h0, h1, 0.09)
    for k in range(5):
        v = -16 + k * 3.4
        for h0, h1 in floors[:3]:
            winp(s, "v", -101, v, 1.4, h0, h1, -0.09)
    for k in range(7):
        u = -81 + k * 3.0
        for h0, h1 in floors[:3]:
            winp(s, "u", 9, u, 1.4, h0, h1, 0.09)
    for k in range(3):
        u = -41 + k * 3.0
        for h0, h1 in ((1.4, 3.8), (5.2, 7.6), (8.8, 11.2)):
            winp(s, "u", 25, u, 1.3, h0, h1, 0.09, arch=True)
    for u in (-26.5, -23, -19.5):  # office 3 bays + oculus
        winp(s, "u", -30, u, 1.3, 1.2, 3.4, -0.09)
        winp(s, "u", -30, u, 1.3, 4.2, 6.2, -0.09)
    _panels(s, "u", -30, -23, 1.1, 7.3, 8.4, "trim", -0.3)
    _panels(s, "u", -30, -23, 0.85, 7.45, 8.25, "roof", -0.36)
    band2(s, -29, -17, -30, -18, 6.25, 6.8, "trim", 0.14)  # bracketed cornice
    # stepped brick cornice + quoins on main mill
    band2(s, -85, 52, -18, -3, 16.9, 17.5, "accent", 0.15)
    band2(s, -85, 52, -18, -3, 16.55, 16.9, "trim", 0.09)
    for qx, qy in ((-85, -18), (52, -18), (52, -3), (-44, 16), (24, 16)):
        quoins(s, qx, qy, 17.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 17.5m (5 stories)/tower 24.2m; boiler chimney 190ft=58m per text; Overture height 16.27m corroborates eave/tower mid-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
