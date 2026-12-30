#!/usr/bin/env python3
"""MANUAL bespoke model: Norwegian Evangelical Lutheran Church (94000905).

Read Section 7 + Photos PDF pp.1,3,5,7,9,11,13,15,17,19,21,23.
Evidence: "Gothic Revival-style wood frame church originally had a 65'
steeple. This was gone by 1941. The entrance is through the central
tower. The church has narrow windows with Gothic-style pointed arches.
The roof is covered with composition shingles, and the exterior walls
are sheathed in clapboard. The six-pointed star in a recessed circle
over the entrance is original." "A low flat-roofed concrete addition
at the rear of the church that was added in 1970 replaced an earlier
addition." Photos: p.11 west front, flat-topped central tower (steeple
gone), star circle over gabled entry, wide steps, dark basement;
p.13 side: six lancets, six basement windows, brick chimney on ridge;
p.15 rear gable + low flat addition; p.7 opposite side lancets.
FOOTPRINT: manifest GERS polygon (24 x 9.3 m main rectangle, axis
13.3 deg) is the CHURCH only. The listing also includes the 1905
two-story Colonial Revival parsonage (truncated pyramidal roof, front
gabled wall dormer with decorative shingle work, covered entry, bay
windows south+north, central brick chimney; pp.1,3,5,19,21) and the
1896 1.5-story side-gabled carriage house (p.17) -- neither is in this
footprint, so neither is fabricated here; coordinator needs separate
footprints/GERS for them. The polygon also has an unexplained NW lobe
(u<-5.5, v>4.3 local) not modeled as a building part -- flagged.
Heights: Overture ML height 5.07 m is below the nave eave; eave 5.7 /
ridge 9.4 / tower 11.15 (manifest total) from photo proportions.
Local frame u=east along nave, v=north; plan x=east,y=north.
No generic generator, no photo textures.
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
 {'gersId':'9ef2d611-4979-4a81-8272-40bb54c57cfc','version':2,
  'outline':[[-114.3203353,48.193749],[-114.3202975,48.1936444],[-114.3199826,48.1936945],[-114.3200123,48.1937764],[-114.3202482,48.1937386],[-114.3202573,48.1937612],[-114.3203353,48.193749]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder, footprint, P, ROOT
from PIL import Image, ImageDraw

REF, GERS = "94000905", "9ef2d611-4979-4a81-8272-40bb54c57cfc"
ANG = math.radians(13.3)
U, V = (math.cos(ANG), math.sin(ANG)), (-math.sin(ANG), math.cos(ANG))
EAVE, RIDGE, TOWER = 5.7, 9.4, 11.15
VC = -0.35  # nave centerline v (footprint v -5.0..4.3)

def clapboard(color):
    img = Image.new("RGB", (128, 128), tuple(int(c * 255) for c in color[:3]))
    d = ImageDraw.Draw(img)
    dark = tuple(int(c * 255 * 0.78) for c in color[:3])
    for y in range(0, 128, 9):
        d.line([(0, y), (128, y)], fill=dark, width=2)
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def L(u, v):  # local -> plan
        return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    def quad3(mat, a, ha, b, hb, c, hc, d, hd):
        g.quad(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc), P(L(*d), hd), u=3, v=2)
    def tri3(mat, a, ha, b, hb, c, hc):
        g.triangle(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc))
    def face(u0, v0, u1, v1):  # local segment as plan segment
        return L(u0, v0), L(u1, v1)
    def lancet(a, b, t, w=0.85, h0=2.5, h1=5.15):
        """Pointed-arch Gothic window with trim + mullion."""
        def outline(wid, hh0, hh1):
            spring = hh1 - wid * 0.85
            return [(-0.5, hh0), (0.5, hh0), (0.5, spring), (0.28, hh1 - wid * 0.28),
                    (0.0, hh1), (-0.28, hh1 - wid * 0.28), (-0.5, spring)]
        B.poly_on_face(a, b, t, w + 0.26, outline(w + 0.26, h0 - 0.05, h1 + 0.12), "trim", 0.055)
        B.poly_on_face(a, b, t, w, outline(w, h0, h1), "accent", 0.075)
        B.rect(a, b, t, 0.07, h0, h1 - w * 0.45, "trim", 0.09)
        B.rect(a, b, t, w + 0.24, h0 - 0.15, h0 - 0.03, "trim", 0.09)

    # --- nave massing u -8..9.5, v VC+-4.65; dark basement, clapboard above ---
    u0, u1, vs, vn = -8.0, 9.5, VC - 4.65, VC + 4.65
    sides = [face(u0, vs, u1, vs), face(u1, vs, u1, vn),
             face(u1, vn, u0, vn), face(u0, vn, u0, vs)]
    for a, b in sides:
        B.wall(a, b, 1.15, "accent")                 # dark painted basement (photos)
        B.strip(a, b, 1.15, 1.32, "trim", 0.08)      # watertable
        B.wall(a, b, EAVE, "wall", 1.32)
        B.strip(a, b, EAVE - 0.18, EAVE, "trim", 0.16)  # eaves frieze
    # gable ends (west behind tower, east rear blank per p.15)
    tri3("wall", (u0, vs), EAVE, (u0, vn), EAVE, (u0, VC), RIDGE)
    tri3("wall", (u1, vn), EAVE, (u1, vs), EAVE, (u1, VC), RIDGE)
    # steep composition-shingle roof, slight overhang
    ov = 0.35
    quad3("roof", (u0 - 0.2, vs - ov), EAVE, (u1 + 0.2, vs - ov), EAVE,
          (u1 + 0.2, VC), RIDGE, (u0 - 0.2, VC), RIDGE)
    quad3("roof", (u1 + 0.2, vn + ov), EAVE, (u0 - 0.2, vn + ov), EAVE,
          (u0 - 0.2, VC), RIDGE, (u1 + 0.2, VC), RIDGE)
    # brick chimney on ridge (p.13), trim material reads as masonry vs white walls
    ch = L(3.6, VC)
    g.box("trim", [ch[0], RIDGE + 0.55, -ch[1]], [0.75, 2.3, 0.75],
          yaw=math.atan2(-U[1], U[0]))
    g.box("accent", [ch[0], RIDGE + 1.75, -ch[1]], [0.95, 0.14, 0.95],
          yaw=math.atan2(-U[1], U[0]))

    # --- side lancets x6 + basement windows x6 (pp.7,13,15) ---
    for a, b in (sides[0], sides[2]):
        for i in range(6):
            t = 0.10 + i * 0.16
            lancet(a, b, t)
            B.window(a, b, t, 0.95, 0.25, 0.95, mullions=1)
    # rear gable: one small lancet high (inferred; p.15 gable largely blank)
    lancet(sides[1][0], sides[1][1], 0.5, w=0.7, h0=6.4, h1=8.3)

    # --- central tower, west front: flat top (steeple gone by 1941) ---
    tu0, tu1, tvs, tvn = -11.3, -7.9, VC - 2.15, VC + 2.15
    tfaces = [face(tu0, tvs, tu1, tvs), face(tu1, tvs, tu1, tvn),
              face(tu1, tvn, tu0, tvn), face(tu0, tvn, tu0, tvs)]
    for a, b in tfaces:
        B.wall(a, b, 1.15, "accent")
        B.wall(a, b, TOWER - 0.35, "wall", 1.15)
        B.strip(a, b, TOWER - 0.35, TOWER - 0.12, "trim", 0.18)  # tower cornice
        B.strip(a, b, TOWER - 0.12, TOWER, "roof", 0.10)         # flat cap
    quad3("roof", (tu0, tvs), TOWER - 0.05, (tu1, tvs), TOWER - 0.05,
          (tu1, tvn), TOWER - 0.05, (tu0, tvn), TOWER - 0.05)
    # lancets on tower sides (p.13) + narrow slit high on front (p.11)
    lancet(tfaces[0][0], tfaces[0][1], 0.45, w=0.75, h0=2.6, h1=5.0)
    lancet(tfaces[2][0], tfaces[2][1], 0.55, w=0.75, h0=2.6, h1=5.0)
    a, b = tfaces[3]
    B.window(a, b, 0.5, 0.45, 8.6, 10.2, mullions=0)
    # six-pointed star in recessed circle over entrance (original)
    B.disc(a, b, 0.5, 1.7, 7.35, "trim", 0.07, seg=24)
    B.disc(a, b, 0.5, 1.45, 7.35, "accent", 0.10, seg=24)
    star = []
    for i in range(12):
        r = 0.62 if i % 2 == 0 else 0.30
        ang = math.pi / 2 + i * math.pi / 6
        star.append((r * math.cos(ang) / 1.24, 7.35 + r * math.sin(ang)))
    B.poly_on_face(a, b, 0.5, 1.24, star, "trim", 0.13)
    # gabled entry porch + double door + wide steps descending west (p.11)
    B.door(a, b, 0.5, w=1.9, h0=1.15, h1=3.9, transom_h=0.0)
    quad3("roof", (tu0 - 0.55, VC - 2.5), 4.35, (tu0 - 0.55, VC), 5.85,
          (tu0 + 0.5, VC), 5.85, (tu0 + 0.5, VC - 2.5), 4.35)
    quad3("roof", (tu0 - 0.55, VC + 2.5), 4.35, (tu0 + 0.5, VC + 2.5), 4.35,
          (tu0 + 0.5, VC), 5.85, (tu0 - 0.55, VC), 5.85)
    tri3("wall", (tu0 - 0.5, VC - 2.45), 4.4, (tu0 - 0.5, VC + 2.45), 4.4,
         (tu0 - 0.5, VC), 5.8)
    B.steps(a, b, 0.5, w=3.4, top=1.15, nsteps=5)

    # --- low flat-roofed concrete rear addition, 1970 (p.15), east end ---
    au0, au1, avs, avn = 9.5, 12.55, VC - 4.3, VC + 1.6
    afaces = [face(au0, avs, au1, avs), face(au1, avs, au1, avn),
              face(au1, avn, au0, avn)]
    for a, b in afaces:
        B.wall(a, b, 2.55, "accent")                 # dark concrete lower (photo)
        B.strip(a, b, 2.55, 2.95, "trim", 0.07)      # light band under flat roof
        B.strip(a, b, 2.95, 3.15, "roof", 0.16)
    quad3("roof", (au0, avs), 3.12, (au1, avs), 3.12, (au1, avn), 3.12, (au0, avn), 3.12)
    B.window(afaces[0][0], afaces[0][1], 0.35, 1.1, 0.7, 2.1, mullions=1)
    B.window(afaces[0][0], afaces[0][1], 0.75, 1.1, 0.7, 2.1, mullions=1)
    B.door(afaces[1][0], afaces[1][1], 0.5, w=1.0, h0=0.1, h1=2.3)
    B.window(afaces[2][0], afaces[2][1], 0.5, 1.1, 0.7, 2.1, mullions=1)
    return B

def main():
    B = build()
    bm.facade_texture = clapboard
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Norwegian Evangelical Lutheran Church and Parsonage",
             "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "Church west front and sides; parsonage separate",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 11,
             "wallColor": [0.83, 0.81, 0.75, 1],   # white clapboard (photos)
             "roofColor": [0.22, 0.21, 0.20, 1],   # composition shingles
             "accentColor": [0.16, 0.15, 0.14, 1], # dark basement/glazing
             "eaveHeightM": EAVE, "totalHeightM": TOWER,
             "heightNote": "Manual bespoke CHURCH model from Section 7 + Photos pp.7,9,11,13,15,23 viewed. Footprint GERS is church only (24x9.3m); parsonage (pp.1,3,5,19,21) and carriage house (p.17) are NOT in this footprint and were not fabricated - separate footprints needed. NW polygon lobe unexplained, not modeled. Flat-topped central tower (65ft steeple gone by 1941), six-pointed star in recessed circle, six lancets/side, dark basement, 1970 low flat rear addition. Eave 5.7/ridge 9.4/tower 11.15m by photo (Overture ML 5.07 below eave). No generic generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
