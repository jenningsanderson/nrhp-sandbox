#!/usr/bin/env python3
"""MANUAL bespoke model: Numa Ridge Fire Lookout (86000357), 1934.

Read nomination description + Section 7 addendum + Photos PDF pp.1,3
(exteriors; pp.5,7 interiors). Evidence: "two-story, square (14x14'),
log-framed interior building with a cedar-shingled pyramidal hip roof.
The structure has 1'x10\" lapboard siding and is set on a rubblestone
and concrete pad foundation. The lower level is solid with a single
board-and-batten entry. The upper level is reached by a 2x8\" plank
stairway. Double pane windows and a catwalk wrap around four sides of
the upper level." "standard, wood frame, 14x14-ft. house set on a
10-ft. tower with catwalk"; "large multi-light awning windows
dominated all four elevations"; "walls of windows dominate".
Photos: p.1 window-walled cabin, white catwalk railing, exterior
stair, diagonal braces under catwalk, stovepipe + lightning rod;
p.3 solid dark lapboard lower story, board-and-batten door, small
lower window, six window units on long cabin face, wide-eaved low
pyramidal roof, antenna.
FOOTPRINT: Overture rectangle 6.46 x 5.69 m (named Numa Ridge Fire
Lookout) is larger than the documented 14x14 ft (4.27 m) cabin -- it
matches cabin + catwalk platform. Cabin modeled 4.27 m square inset
within it; platform edges follow footprint. Heights from text/photo:
10 ft (3.05 m) lower tower story, cabin eave 5.75, pyramid apex 6.6
(manifest total 6.74 was area-default). No generic generator, no
photo textures. Plan x=east, y=north.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import io, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'0539ffa5-e94b-4847-ba18-63b9a6c2c56c','version':1,
  'outline':[[-114.179497,48.8837077],[-114.1794965,48.8836562],[-114.1794083,48.8836566],[-114.1794088,48.8837081],[-114.179497,48.8837077]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder, footprint, P, ROOT
from PIL import Image, ImageDraw

REF, GERS = "86000357", "0539ffa5-e94b-4847-ba18-63b9a6c2c56c"
LOWER = 3.05        # 10-ft tower / lower story
EAVE, APEX = 5.75, 6.6
CAB = 4.27 / 2      # 14x14 ft cabin half-width

def lapboard(color):
    img = Image.new("RGB", (128, 128), tuple(int(c * 255) for c in color[:3]))
    d = ImageDraw.Draw(img)
    dark = tuple(int(c * 255 * 0.7) for c in color[:3])
    for y in range(0, 128, 16):   # wide 1x10 lapboards
        d.line([(0, y), (128, y)], fill=dark, width=2)
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()

def build():
    pts, _ = footprint(GERS)   # platform extent ~6.46 x 5.69
    B = Builder(pts); g = B.g
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)

    def quad3(mat, a, ha, b, hb, c, hc, d, hd):
        g.quad(mat, P(a, ha), P(b, hb), P(c, hc), P(d, hd), u=3, v=2)
    def rail(a, b, h, mat="trim", thick=0.07):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        yaw = math.atan2(-(b[1] - a[1]), b[0] - a[0])
        g.box(mat, [(a[0] + b[0]) / 2, h, -(a[1] + b[1]) / 2],
              [L, thick, thick], yaw=yaw)
    def post(p, h0, h1, r=0.045, mat="trim"):
        g.cylinder(mat, [p[0], h0, -p[1]], r, h1 - h0, segments=8)

    # --- rubblestone/concrete pad + solid lower story (inset from platform) ---
    lx0, lx1, ly0, ly1 = -CAB - 0.35, CAB + 0.35, -CAB - 0.2, CAB + 0.2
    lower = [([lx0, ly0], [lx1, ly0]), ([lx1, ly0], [lx1, ly1]),
             ([lx1, ly1], [lx0, ly1]), ([lx0, ly1], [lx0, ly0])]
    for a, b in lower:
        B.wall(a, b, 0.4, "trim")                    # stone/concrete pad
        B.wall(a, b, LOWER, "accent", 0.4)           # dark lapboard, solid
    # board-and-batten entry (south) + small lower window (east, p.3)
    a, b = lower[0]
    B.door(a, b, 0.32, w=0.95, h0=0.25, h1=2.35)
    for s in (-0.3, 0.0, 0.3):
        B.rect(a, b, 0.32 + s / (lx1 - lx0), 0.06, 0.25, 2.35, "trim", 0.09)
    B.window(lower[1][0], lower[1][1], 0.5, 0.55, 1.7, 2.3, mullions=0)
    B.window(lower[2][0], lower[2][1], 0.65, 0.55, 1.7, 2.3, mullions=0)

    # --- catwalk platform on footprint extent + diagonal braces + railing ---
    quad3("accent", [x0, y0], LOWER, [x1, y0], LOWER, [x1, y1], LOWER, [x0, y1], LOWER)
    for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                 ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
        B.strip(a, b, LOWER - 0.28, LOWER, "accent", 0.0)   # platform fascia
        rail([a[0], a[1]], [b[0], b[1]], LOWER + 0.95)      # top rail (white, photos)
        rail([a[0], a[1]], [b[0], b[1]], LOWER + 0.5, thick=0.05)
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        for i in range(int(L / 0.85) + 1):
            t = i / max(1, int(L / 0.85))
            post([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t],
                 LOWER, LOWER + 0.95)
        for t in (0.12, 0.5, 0.88):                          # diagonal braces
            px, py = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            ix, iy = px * 0.72, py * 0.72
            rail([ix, iy], [px, py], LOWER - 0.55, mat="accent", thick=0.09)

    # --- upper cabin: walls of windows on all four sides ---
    cab = [([-CAB, -CAB], [CAB, -CAB]), ([CAB, -CAB], [CAB, CAB]),
           ([CAB, CAB], [-CAB, CAB]), ([-CAB, CAB], [-CAB, -CAB])]
    for fi, (a, b) in enumerate(cab):
        B.wall(a, b, LOWER + 0.75, "wall", LOWER)            # lapboard below windows
        B.wall(a, b, EAVE, "wall", EAVE - 0.35)              # lapboard above windows
        B.strip(a, b, EAVE - 0.35, EAVE, "trim", 0.1)
        # window bank: 5 units (p.1 front 4-5, p.3 side 6 incl. door bay)
        units = 5
        for i in range(units):
            t = (i + 0.5) / units
            if fi == 0 and i == 0:
                # cabin door with large light (p.5 interior) on south-west bay
                B.door(a, b, t, w=0.8, h0=LOWER + 0.05, h1=EAVE - 0.4,
                       transom_h=0.0)
                B.window(a, b, t, 0.55, EAVE - 1.5, EAVE - 0.55, mullions=0)
            else:
                B.window(a, b, t, 0.72, LOWER + 0.8, EAVE - 0.42, mullions=0)
                B.rect(a, b, t, 0.72, (LOWER + EAVE) / 2 + 0.15,
                       (LOWER + EAVE) / 2 + 0.22, "trim", 0.09)  # awning sash bar

    # --- cedar-shingled pyramidal hip roof, wide eaves ---
    ov = CAB + 0.85
    apex = [0, 0]
    for a, b in [([-ov, -ov], [ov, -ov]), ([ov, -ov], [ov, ov]),
                 ([ov, ov], [-ov, ov]), ([-ov, ov], [-ov, -ov])]:
        g.triangle("roof", P(a, EAVE), P(b, EAVE), P(apex, APEX))
        rail(a, b, EAVE - 0.04, mat="trim", thick=0.09)      # eave fascia
    # stovepipe + lightning rod (p.1) + antenna mast (p.3)
    post([1.15, 0.7], APEX - 0.35, APEX + 0.75, r=0.09, mat="accent")
    post([0, 0], APEX - 0.05, APEX + 0.85, r=0.025, mat="accent")
    post([CAB + 0.55, CAB + 0.3], LOWER, EAVE + 0.7, r=0.03, mat="accent")
    rail([CAB + 0.15, CAB + 0.3], [CAB + 0.95, CAB + 0.3], EAVE + 0.55,
         mat="accent", thick=0.04)

    # --- exterior plank stair to catwalk, east side (pp.1,3) ---
    sx = x1 + 0.05
    for i in range(11):
        hh = LOWER * (i + 1) / 11
        yy = y1 - 0.4 - i * 0.42
        g.box("accent", [sx + 0.35, hh - 0.05, -yy], [0.85, 0.09, 0.4])
    # stair stringers (sloped rails approximated by stepped segments)
    for i in range(10):
        y_a = y1 - 0.4 - i * 0.42; y_b = y1 - 0.4 - (i + 1) * 0.42
        rail([sx + 0.02, y_a], [sx + 0.02, y_b], LOWER * (i + 1) / 11 - 0.18,
             mat="accent", thick=0.12)
        rail([sx + 0.72, y_a], [sx + 0.72, y_b], LOWER * (i + 1) / 11 - 0.18,
             mat="accent", thick=0.12)
    for i in range(4):  # handrail posts following stair slope
        yy = y1 - 0.6 - i * 1.25
        hh = LOWER * (1 - i * 1.25 / 4.6)
        post([sx + 0.72, yy], max(0.1, hh - 0.15), hh + 0.85)
    return B

def main():
    B = build()
    bm.facade_texture = lapboard
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Numa Ridge Fire Lookout", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "Lookout cabin and catwalk",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.78, 0.74, 0.66, 1],   # weathered lapboard cabin
             "roofColor": [0.42, 0.36, 0.30, 1],   # cedar shingle pyramid
             "accentColor": [0.30, 0.26, 0.22, 1], # dark lower lapboard/glazing
             "eaveHeightM": EAVE, "totalHeightM": APEX + 0.85,
             "heightNote": "Manual bespoke model from nomination description/Section 7 + Photos pp.1,3 viewed (5,7 interior). Documented 14x14ft cabin on 10ft tower: lower solid lapboard story with board-and-batten entry, catwalk wrapping four sides with railing/braces, window-walled cabin, cedar pyramidal hip roof wide eaves, exterior plank stair, stovepipe/lightning rod. Overture footprint 6.46x5.69m = cabin+catwalk platform (cabin inset 4.27m square); heights text/photo, manifest area-default total superseded. No generic generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
