#!/usr/bin/env python3
"""MANUAL bespoke model: Porter Flats Apartments, Helena (92001761), 1884.

Read Section 7 + Photos PDF pp.1,3,5,7,9,11,13,15. Evidence:
"three-story building with common red brick veneer ... coursed stone
foundation ... full daylight basement. A hipped roof, with gables that
project over two matched octagonal bays ... central entry recessed
between the octagonal bays ... wooden balconies are located on the
second and third levels above the entry porch"; nine concrete stairs;
main door "flanking sidelights and a narrow rectangular transom";
apartment doors onto porch/balconies, tall with arched windows,
transoms, scroll/rosette carving over basement transoms; front tall
double-hung windows, bay front windows paired, "low-relief projecting
segmental arches with drip moldings", heavy wooden sills, scroll/
rosette above heads; "wide eaves with regularly-placed brackets ...
scroll-cut rafter tails. Other large, decorative curvilinear brackets
support the projecting gables"; roof-connecting wooden addition after
1920; sides: paired middle windows, "Three windows on each floor are
set in each side", 1-over-1, segmental arches without drip moldings,
basement window wells; back addition "sided with tin, impressed with
a brick design" (1936 rebuild), two second-floor rear windows 3-over-3,
third-floor fire-escape door (stairs removed), back porch shed roof
on chamfered columns; ribbed metal hipped roof; six original chimneys
gone, metal vent pipes remain. Photos: p.1 front, p.3 side, pp.5,7,9
rear/addition/porch deck, p.15 historic front (vergeboard/finials and
chimneys since removed -- not modeled), pp.11,13 garages (separate
footprints, excluded).
FOOTPRINT: Overture polygon local u(depth east) -6.9..8.06,
v(width north) -6.91..6.33: main block + north-half rear addition.
HEIGHT OVERRIDE: Overture ML 5.32 m conflicts with three stories +
daylight basement; eave 10.3 / ridge 12.3 from text+photo.
Local frame u=east depth, v=north; plan x=east, y=north.
No generic generator, no photo textures.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
from manual_common import Builder, footprint, plain_material, P, ROOT

REF, GERS = "92001761", "4a76ff1a-51a6-43da-aa6a-9f4aabcab71f"
ANG = math.radians(-27.7)
U, V = (math.cos(ANG), math.sin(ANG)), (-math.sin(ANG), math.cos(ANG))
BASE, EAVE, RIDGE = 1.5, 10.3, 12.3
FLOORS = [(1.85, 4.35), (4.95, 7.25), (7.85, 9.95)]  # window bands L1-L3

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def L(u, v):
        return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    def quad3(mat, a, ha, b, hb, c, hc, d, hd):
        g.quad(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc), P(L(*d), hd), u=3, v=2)
    def tri3(mat, a, ha, b, hb, c, hc):
        g.triangle(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc))
    def face(u0, v0, u1, v1):
        return L(u0, v0), L(u1, v1)
    def rail(a, b, h, mat="trim", thick=0.07):
        pa, pb = L(*a), L(*b)
        Ln = math.hypot(pb[0] - pa[0], pb[1] - pa[1])
        yaw = math.atan2(-(pb[1] - pa[1]), pb[0] - pa[0])
        g.box(mat, [(pa[0] + pb[0]) / 2, h, -(pa[1] + pb[1]) / 2],
              [Ln, thick, thick], yaw=yaw)
    def seg_win(a, b, t, w, h0, h1, drip=True):
        """Tall 1-over-1 window, segmental arch head, drip molding, sill."""
        def outline(wid, hh0, hh1):
            o = [(-0.5, hh0), (0.5, hh0), (0.5, hh1 - 0.22)]
            for i in range(1, 6):
                ang = math.pi * i / 6
                o.append((0.5 * math.cos(ang), hh1 - 0.22 + 0.22 * math.sin(ang)))
            o.append((-0.5, hh1 - 0.22)); return o
        if drip:
            B.poly_on_face(a, b, t, w + 0.34, outline(w + 0.34, h0 - 0.05, h1 + 0.17),
                           "trim", 0.06)
        B.poly_on_face(a, b, t, w, outline(w, h0, h1), "accent", 0.08)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim", 0.095)
        B.rect(a, b, t, w + 0.3, h0 - 0.16, h0 - 0.03, "trim", 0.1)   # heavy sill
        B.disc(a, b, t, 0.22, h1 + 0.28, "trim", 0.07, seg=10)        # rosette

    # main block u -6.9..5.8, v -6.85..6.3 (front bays/porch composed below)
    mu0, mu1, mv0, mv1 = -5.55, 5.8, -6.85, 6.3
    sides = [face(mu0, mv0, mu1, mv0),          # south
             face(mu1, mv0, mu1, 0.15),         # rear south part
             face(mu1, mv1, mu0, mv1),          # north
             face(mu0, mv1, mu0, mv0)]          # front recess plane
    for a, b in sides:
        B.wall(a, b, BASE, "trim")              # coursed stone foundation
        B.strip(a, b, BASE - 0.12, BASE + 0.06, "trim", 0.1)
        B.wall(a, b, EAVE, "wall", BASE)
        B.strip(a, b, EAVE - 0.3, EAVE, "trim", 0.42)   # wide eaves soffit
        B.dentils(a, b, EAVE - 0.62, spacing=0.55)      # scroll-cut rafter tails

    # --- octagonal bays (half-octagon prisms), centers v=+-3.95 ---
    bay_faces = {}
    for vc in (-3.95, 3.95):
        # plan-view half octagon: front flat u=-6.9 v vc+-1.25, angled faces
        # to u=-6.05 v vc+-2.15, side returns to recess plane u=-5.55
        ring = [(-5.55, vc - 2.3), (-6.05, vc - 2.15), (-6.9, vc - 1.25),
                (-6.9, vc + 1.25), (-6.05, vc + 2.15), (-5.55, vc + 2.3)]
        faces = []
        for i in range(len(ring) - 1):
            a, b = face(*ring[i], *ring[i + 1]); faces.append((a, b))
            B.wall(a, b, BASE, "trim")
            B.wall(a, b, EAVE, "wall", BASE)
            B.strip(a, b, EAVE - 0.3, EAVE, "trim", 0.3)
        bay_faces[vc] = faces
        # paired windows on front flat, single on angled faces, arched basement pair
        fa, fb = faces[2]
        for h0, h1 in FLOORS:
            seg_win(fa, fb, 0.30, 0.85, h0, h1)
            seg_win(fa, fb, 0.70, 0.85, h0, h1)
            seg_win(faces[1][0], faces[1][1], 0.5, 0.7, h0, h1)
            seg_win(faces[3][0], faces[3][1], 0.5, 0.7, h0, h1)
        B.arch(fa, fb, 0.30, 0.8, 0.25, 1.35)
        B.arch(fa, fb, 0.70, 0.8, 0.25, 1.35)
        # projecting gable over bay + curvilinear brackets
        tri3("wall", (-6.95, vc - 1.55), EAVE, (-6.95, vc + 1.55), EAVE,
             (-6.95, vc), RIDGE - 0.35)
        quad3("roof", (-7.25, vc - 1.9), EAVE + 0.05, (-7.25, vc), RIDGE - 0.2,
              (-4.6, vc), RIDGE - 0.2, (-4.6, vc - 1.9), EAVE + 0.05)
        quad3("roof", (-7.25, vc + 1.9), EAVE + 0.05, (-4.6, vc + 1.9), EAVE + 0.05,
              (-4.6, vc), RIDGE - 0.2, (-7.25, vc), RIDGE - 0.2)
        for s in (-1.45, 1.45):
            rail((-6.95, vc + s), (-6.35, vc + s), EAVE - 0.55, thick=0.16)
            p = L(-6.8, vc + s)
            g.box("trim", [p[0], EAVE - 0.85, -p[1]], [0.18, 0.65, 0.18])

    # --- central recessed entry + balconies L2/L3 ---
    a, b = sides[3]
    # recess wall windows/doors: main door center, apartment doors flanking
    B.door(a, b, 0.5, w=1.15, h0=BASE + 0.05, h1=4.15, transom_h=0.4)
    for s in (-0.95, 0.95):   # sidelights
        n_, Ln = B.outward(a, b)
        B.window(a, b, 0.5 + s / Ln, 0.4, BASE + 0.3, 4.1, mullions=0)
    for lvl, (h0, h1) in enumerate(FLOORS):
        deck_h = BASE + lvl * 3.0
        if lvl > 0 or True:
            # balcony/porch deck projecting to bay front plane
            quad3("trim", (-6.85, -1.75), deck_h, (-6.85, 1.75), deck_h,
                  (-5.55, 1.75), deck_h, (-5.55, -1.75), deck_h)
            if lvl == 0:  # entry porch: rail only flanking the stair opening
                rail((-6.85, -1.75), (-6.85, -1.15), deck_h + 0.95, thick=0.08)
                rail((-6.85, 1.15), (-6.85, 1.75), deck_h + 0.95, thick=0.08)
            else:
                rail((-6.85, -1.75), (-6.85, 1.75), deck_h + 0.95, thick=0.08)
            rail((-6.85, -1.75), (-5.6, -1.75), deck_h + 0.95, thick=0.08)
            rail((-6.85, 1.75), (-5.6, 1.75), deck_h + 0.95, thick=0.08)
            for i in range(13):   # blocky 2x4 balusters (altered railings)
                v = -1.65 + i * 0.275
                if lvl == 0 and abs(v) < 1.1:
                    continue
                p = L(-6.85, v)
                g.box("trim", [p[0], deck_h + 0.48, -p[1]], [0.07, 0.95, 0.07])
            for s in (-1.55, 1.55):  # knee braces under balconies
                rail((-6.8, s), (-5.75, s), deck_h - 0.45, thick=0.13)
        # tall apartment doors with arched lights + transoms, both sides
        for s in (-1.35, 1.35):
            n_, Ln = B.outward(a, b)
            t = 0.5 + s / Ln
            B.arch(a, b, t, 0.85, deck_h + 0.05, h1 + 0.15)
            B.disc(a, b, t, 0.2, h1 + 0.42, "trim", 0.07, seg=10)  # rosette
    # nine concrete stairs to entry porch + stone retaining cheeks
    B.steps(a, b, 0.5, w=2.3, top=BASE, nsteps=6)
    for s in (-1.85, 1.85):
        quad3("trim", (-8.6, s), 0.55, (-6.8, s), 0.55, (-6.8, s), BASE, (-8.6, s), 0.55)
        rail((-8.5, s * 0.82), (-6.85, s * 0.82), BASE + 0.55, thick=0.07)

    # --- side elevations: 3 windows/floor, paired middle, basement wells ---
    for a, b in (sides[0], sides[2]):
        for h0, h1 in FLOORS:
            for t in (0.16, 0.47, 0.56, 0.85):
                seg_win(a, b, t, 0.8, h0, h1, drip=False)
        for t in (0.16, 0.5, 0.85):
            B.window(a, b, t, 0.85, 0.3, 1.3, mullions=1)
            B.rect(a, b, t, 1.25, 0.05, 0.28, "trim", 0.3)  # window well rim

    # --- hipped ribbed-metal roof + post-1920 connecting addition + vents ---
    ov = 0.55
    ru0, ru1, rv0, rv1 = mu0 - ov, mu1 + ov, mv0 - ov, mv1 + ov
    ridge_v = (mv0 + mv1) / 2
    quad3("roof", (ru0, rv0), EAVE, (ru1, rv0), EAVE,
          (ru1 - 2.6, ridge_v), RIDGE, (ru0 + 2.6, ridge_v), RIDGE)   # south slope
    quad3("roof", (ru1, rv1), EAVE, (ru0, rv1), EAVE,
          (ru0 + 2.6, ridge_v), RIDGE, (ru1 - 2.6, ridge_v), RIDGE)   # north slope
    tri3("roof", (ru0, rv1), EAVE, (ru0, rv0), EAVE, (ru0 + 2.6, ridge_v), RIDGE)
    tri3("roof", (ru1, rv0), EAVE, (ru1, rv1), EAVE, (ru1 - 2.6, ridge_v), RIDGE)
    # wooden addition connecting the gables (flat slab between bay gables)
    quad3("roof", (-6.6, -2.2), RIDGE - 0.55, (-6.6, 2.2), RIDGE - 0.55,
          (-4.4, 2.2), RIDGE - 0.55, (-4.4, -2.2), RIDGE - 0.55)
    for u, v in ((0.5, -2.5), (2.5, 1.5), (-1.5, 3.0)):   # metal vent pipes
        p = L(u, v)
        g.cylinder("accent", [p[0], RIDGE - 0.7, -p[1]], 0.09, 1.1, segments=8)

    # --- rear tin-clad addition (north half), lower roof ---
    au0, au1, av0, av1, ah = 5.8, 8.0, 0.15, 6.3, 8.9
    afaces = [face(au0, av0, au1, av0), face(au1, av0, au1, av1),
              face(au1, av1, au0, av1)]
    for a, b in afaces:
        B.wall(a, b, BASE, "trim")
        B.wall(a, b, ah, "accent", BASE)        # dark pressed-tin brick siding
        B.strip(a, b, ah - 0.22, ah, "trim", 0.3)
    quad3("roof", (au0 - 0.3, av0 - 0.3), ah, (au1 + 0.3, av0 - 0.3), ah,
          (au1 + 0.3, av1 + 0.3), ah + 0.5, (au0 - 0.3, av1 + 0.3), ah + 0.5)
    a, b = afaces[1]   # rear face: two 3-over-3 windows, fire-escape door top
    for t in (0.3, 0.72):
        B.window(a, b, t, 1.0, 5.6, 7.6, mullions=2)
        B.window(a, b, t, 1.0, 2.4, 4.2, mullions=1)
    da, db = face(mu1, 0.15, mu1, mv1)  # main rear wall above addition
    B.door(da, db, 0.5, w=0.9, h0=7.9, h1=10.0)  # fire-escape door, stairs removed
    B.window(afaces[0][0], afaces[0][1], 0.5, 0.9, 5.6, 7.6, mullions=1)
    B.window(afaces[2][0], afaces[2][1], 0.5, 0.9, 5.6, 7.6, mullions=1)
    B.door(afaces[0][0], afaces[0][1], 0.5, w=0.95, h0=0.2, h1=2.4)

    # --- back porch (south rear): shed roof, chamfered columns, deck+stair ---
    pa, pb = sides[1]
    for h0, h1 in FLOORS[1:]:
        seg_win(pa, pb, 0.35, 0.85, h0, h1, drip=False)
    B.door(pa, pb, 0.7, w=0.95, h0=BASE, h1=4.0, transom_h=0.35)
    deck_h = 4.55
    quad3("trim", (5.8, -6.6), deck_h, (7.6, -6.6), deck_h,
          (7.6, -0.2), deck_h, (5.8, -0.2), deck_h)
    quad3("roof", (5.7, -6.85), 7.35, (7.85, -6.85), 6.85,
          (7.85, 0.05), 6.85, (5.7, 0.05), 7.35)          # shed roof
    for v in (-6.4, -4.4, -2.4, -0.45):
        p = L(7.45, v)
        g.box("trim", [p[0], (deck_h + 6.9) / 2, -p[1]], [0.16, 6.9 - deck_h, 0.16])
        rail((7.45, v), (5.9, v), deck_h - 0.5, thick=0.12)  # knee braces
    rail((7.6, -6.6), (7.6, -0.2), deck_h + 0.95, thick=0.08)
    for i in range(16):
        p = L(7.6, -6.4 + i * 0.41)
        g.box("trim", [p[0], deck_h + 0.48, -p[1]], [0.07, 0.95, 0.07])
    for i in range(9):   # exterior stair down from deck (p.5)
        hh = deck_h * (9 - i) / 9
        p = L(7.0, -6.75 - i * 0.34)
        g.box("trim", [p[0], hh - 0.06, -p[1]], [1.1, 0.1, 0.34],
              yaw=math.atan2(-V[1], V[0]))
    for i in range(8):   # stair stringers under treads
        rail((6.55, -6.75 - i * 0.34), (6.55, -6.75 - (i + 1) * 0.34),
             deck_h * (9 - i) / 9 - 0.22, thick=0.14)
        rail((7.45, -6.75 - i * 0.34), (7.45, -6.75 - (i + 1) * 0.34),
             deck_h * (9 - i) / 9 - 0.22, thick=0.14)
    B.door(pa, pb, 0.35, w=0.95, h0=0.2, h1=2.4)          # basement rear door
    return B

def main():
    B = build()
    bm.facade_texture = plain_material
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Porter Flats Apartments", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "West front with octagonal bays",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.55, 0.30, 0.24, 1],   # common red brick veneer
             "roofColor": [0.36, 0.34, 0.33, 1],   # ribbed metal roof
             "accentColor": [0.20, 0.17, 0.15, 1], # dark glazing / tin addition
             "eaveHeightM": EAVE, "totalHeightM": RIDGE,
             "heightNote": "Manual bespoke model from Section 7 + Photos pp.1,3,5,7,9,15 viewed (11,13 garages excluded, separate footprints). Three stories + daylight stone basement, matched octagonal bays with paired segmental-arch windows/drip moldings/rosettes, recessed central entry with sidelights/transom, wooden balconies L2/L3 with knee braces, nine stairs, hipped metal roof with projecting gables, wide bracketed eaves, gable-connecting addition, vent pipes (chimneys gone), sides 3 windows/floor paired middle, rear pressed-tin addition + shed-roof back porch/deck. Overture footprint kept; ML height 5.32m overridden (conflicts 3 stories) eave 10.3/ridge 12.3m. No generic generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
