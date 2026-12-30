#!/usr/bin/env python3
"""MANUAL bespoke model: Teton County Courthouse (06001093), Choteau.

Hand-sculpted from nomination Section 7 + Photos PDF pp.1,3,5,7,9,11,13,
15,17,19 viewed (cache-first, no NPS fetch), NOT the generic generator.
No photo textures. Evidence: 1906 two-and-a-half-story Italian Renaissance
Revival, ashlar sandstone regular courses, stone watertable, battered
basement walls, full daylight basement, square plan with two wings,
hipped wood-shingle roof, three half-hipped dormers (S+W diamond lights,
E louvered), octagonal cupola vent, large interior brick chimney, wide
eaves with brackets+dentils. North front dominated by square tower three
stories above flat entrance-porch roof: enclosed 1st (3 narrow rect) and
2nd (3 arched) tower stories, arched side recesses, open-air gallery
3rd with square stone corner pillars + four round white columns per face,
pyramidal roof (photo). Porch arched entry, modillion cornice, carved
'Teton County' block + AD/1906 circles (modeled as discs), 3 steps.
Triple windows frame porch/tower at basement/1st/2nd. E/W elevations
near-identical: central projecting wing basement-to-1st-top, hipped wing
roof+finial, barred filled wing windows; 4 windows/level north of wings,
5 south; arched E entrance, SE arched entrance. South 2nd: pair+single+
pair tall windows + 2 small beside center pair. 1915/1941 concrete flat-
roof south addition (filled openings), 1941 vault, 2001 ADA addition SE.
Frame: OSM footprint is the rotated main rectangle 17.7x25.7m; local
U=east along front from NW corner B, V=south depth. Front V=0.
FLAG: side wings project beyond OSM rectangle (OSM simplified, no wing
notches); south additions anchored to OSM addition polygon U[5.8,14.3]
V[25.8,35.4]. Heights by photo: eave 9.2, ridge 12.4, gallery top 15.2,
tower roof 17.7 (manifest 10.45 area-default is not usable).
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
sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'19e78779-de10-47a7-91a8-61d85542d142','version':1,
  'outline':[[-112.1820035,47.8106134],[-112.1821769,47.8108143],[-112.1823817,47.8107345],[-112.182208,47.8105334],[-112.1821427,47.8105588],[-112.1820784,47.8104844],[-112.1819795,47.810523],[-112.182044,47.8105977],[-112.1820035,47.8106134]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder

ROOT = _REPO
REF, GERS = "06001093", "19e78779-de10-47a7-91a8-61d85542d142"
B0 = (-15.63, 8.93); U = (0.866, 0.500); V = (0.505, -0.864)  # east, south
EAVE, RIDGE = 9.2, 12.4

def pt(u, v): return [B0[0] + U[0] * u + V[0] * v, B0[1] + U[1] * u + V[1] * v]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(u0, v0, u1, v1): return pt(u0, v0), pt(u1, v1)
    def box(u0, u1, v0, v1, h0, h1, mat="wall", top=False):
        ref = pt((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [seg(u0, v0, u1, v0), seg(u1, v0, u1, v1),
                     seg(u1, v1, u0, v1), seg(u0, v1, u0, v0)]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        if top:
            g.quad(mat, P(pt(u0, v0), h1), P(pt(u1, v0), h1),
                   P(pt(u1, v1), h1), P(pt(u0, v1), h1), u=3, v=3)
        return ref
    def hip(u0, u1, v0, v1, eave, top, inset, over=0.55, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (v1 - v0) >= (u1 - u0):  # ridge along V
            ru = (u0 + u1) / 2; rv0, rv1 = v0 + inset, v1 - inset
            g.quad(mat, P(pt(u1, v0), eave), P(pt(u1, v1), eave), P(pt(ru, rv1), top), P(pt(ru, rv0), top), u=5, v=2)
            g.quad(mat, P(pt(u0, v1), eave), P(pt(u0, v0), eave), P(pt(ru, rv0), top), P(pt(ru, rv1), top), u=5, v=2)
            g.triangle(mat, P(pt(u0, v0), eave), P(pt(u1, v0), eave), P(pt(ru, rv0), top))
            g.triangle(mat, P(pt(u1, v1), eave), P(pt(u0, v1), eave), P(pt(ru, rv1), top))
        else:
            rv = (v0 + v1) / 2; ru0, ru1 = u0 + inset, u1 - inset
            g.quad(mat, P(pt(u0, v0), eave), P(pt(u1, v0), eave), P(pt(ru1, rv), top), P(pt(ru0, rv), top), u=5, v=2)
            g.quad(mat, P(pt(u1, v1), eave), P(pt(u0, v1), eave), P(pt(ru0, rv), top), P(pt(ru1, rv), top), u=5, v=2)
            g.triangle(mat, P(pt(u1, v0), eave), P(pt(u1, v1), eave), P(pt(ru1, rv), top))
            g.triangle(mat, P(pt(u0, v1), eave), P(pt(u0, v0), eave), P(pt(ru0, rv), top))
    def win(u, v, du, dv, w, h0, h1, ref, **kw):
        a, b = seg(u - du * 3, v - dv * 3, u + du * 3, v + dv * 3)
        B.window(a, b, 0.5, w, h0, h1, ref=ref, **kw)
    def archw(u, v, du, dv, w, h0, h1, ref):
        a, b = seg(u - du * 3, v - dv * 3, u + du * 3, v + dv * 3)
        B.arch(a, b, 0.5, w, h0, h1, ref=ref, mullion=True)

    # --- main block: battered basement, watertable, ashlar walls, eave band
    box(-0.18, 17.88, -0.18, 25.88, 0, 1.6, "roof")            # battered base
    refM = box(0, 17.7, 0, 25.7, 1.6, EAVE)
    for a, b in [seg(0, 0, 17.7, 0), seg(17.7, 0, 17.7, 25.7),
                 seg(17.7, 25.7, 0, 25.7), seg(0, 25.7, 0, 0)]:
        B.strip(a, b, 1.5, 1.78, "trim", 0.16, refM)           # watertable
        B.strip(a, b, EAVE - 0.5, EAVE - 0.12, "trim", 0.18, refM)  # dentil/bracket band
        B.dentils(a, b, EAVE - 0.78, ref=refM, spacing=0.55)
    hip(0, 17.7, 0, 25.7, EAVE, RIDGE, inset=5.2)
    # chimney (large interior brick, south of ridge center) + cupola vent
    c = pt(8.85, 19.5)
    g.box("wall", [c[0], 13.4, -c[1]], [1.1, 3.4, 1.1],
          yaw=math.atan2(-U[1], U[0]))
    c = pt(8.85, 13.5)
    g.cylinder("trim", [c[0], RIDGE - 0.2, -c[1]], 0.62, 1.15, segments=8)
    g.cone("roof", [c[0], RIDGE + 0.95, -c[1]], 0.82, 0.95, segments=8)

    # half-hipped dormers on E/W/S slopes (diamond S+W, louver E)
    def dormer_box(u0, u1, v0, v1, face, louver=False):
        ref = box(u0, u1, v0, v1, EAVE - 0.35, EAVE + 1.5)
        hip(u0, u1, v0, v1, EAVE + 1.5, EAVE + 2.3, inset=0.75, over=0.28)
        if face == "E":
            a, b = seg(u1, v0, u1, v1)
        elif face == "W":
            a, b = seg(u0, v1, u0, v0)
        else:
            a, b = seg(u0, v1, u1, v1)
        if louver:
            B.rect(a, b, 0.5, 1.1, EAVE + 0.15, EAVE + 1.35, "roof", 0.08, ref)
            for i in range(4):
                B.rect(a, b, 0.5, 1.1, EAVE + 0.3 + i * 0.28,
                       EAVE + 0.42 + i * 0.28, "trim", 0.1, ref)
        else:
            B.window(a, b, 0.5, 1.15, EAVE + 0.1, EAVE + 1.4, mullions=1, ref=ref)
            B.poly_on_face(a, b, 0.5, 0.7, [(0, EAVE + 1.32), (0.5, EAVE + 0.95),
                                            (0, EAVE + 0.58), (-0.5, EAVE + 0.95)],
                           "trim", 0.1, ref)  # diamond light
    dormer_box(-0.05, 0.85, 11.7, 14.0, "W")
    dormer_box(16.85, 17.75, 11.7, 14.0, "E", louver=True)
    dormer_box(7.7, 10.0, 24.85, 25.75, "S")

    # --- north front: triple windows flanking tower, 3 levels
    for u in (2.0, 3.55, 5.1, 12.6, 14.15, 15.7):
        win(u, -0.18, 1, 0, 0.95, 0.45, 1.35, refM)  # basement on battered face
        win(u, 0, 1, 0, 1.0, 2.3, 4.75, refM)        # first
        win(u, 0, 1, 0, 1.0, 6.1, 8.55, refM)        # second
    # --- side elevations: 4 north of wing, 5 south, 3 levels; wing center
    for side_u, du in ((0, -1), (17.7, 1)):
        for v in (2.2, 4.4, 6.6, 8.4):
            win(side_u + du * 0.18, v, 0, 1, 0.95, 0.45, 1.35, refM)
            for h0, h1 in ((2.3, 4.75), (6.1, 8.55)):
                win(side_u, v, 0, 1, 0.95, h0, h1, refM)
        for v in (18.6, 20.4, 22.2, 24.0):
            win(side_u + du * 0.18, v, 0, 1, 0.95, 0.45, 1.35, refM)
            for h0, h1 in ((2.3, 4.75), (6.1, 8.55)):
                win(side_u, v, 0, 1, 0.95, h0, h1, refM)
        # central projecting wing to top of first floor, hipped + finial
        if du < 0:
            refW = box(-2.3, 0.1, 9.6, 16.1, 0, 5.55)
            hip(-2.3, 0.1, 9.6, 16.1, 5.55, 6.85, inset=1.7, over=0.4)
            fc = pt(-1.1, 12.85)
            for v in (9.6, 16.1):  # barred filled windows, wing side faces
                win(-1.1, v, 1, 0, 0.8, 0.5, 1.4, refW)
                win(-1.1, v, 1, 0, 0.8, 2.4, 4.4, refW)
            win(-2.3, 12.85, 0, 1, 0.9, 2.4, 4.6, refW)
        else:
            refW = box(17.6, 20.0, 9.6, 16.1, 0, 5.55)
            hip(17.6, 20.0, 9.6, 16.1, 5.55, 6.85, inset=1.7, over=0.4)
            fc = pt(18.8, 12.85)
            for v in (9.6, 16.1):
                win(18.8, v, 1, 0, 0.8, 0.5, 1.4, refW)
                win(18.8, v, 1, 0, 0.8, 2.4, 4.4, refW)
            win(20.0, 12.85, 0, 1, 0.9, 2.4, 4.6, refW)
        g.cylinder("trim", [fc[0], 6.8, -fc[1]], 0.09, 0.85, segments=8)  # finial
        g.sphere("trim", [fc[0], 7.75, -fc[1]], 0.2)
    # arched entrances east (SE corner) ; west small barred windows there
    archw(17.7, 24.6, 0, 1, 1.25, 0.35, 3.1, refM)
    win(0, 24.3, 0, 1, 0.7, 0.6, 1.5, refM); win(0, 24.3, 0, 1, 0.7, 2.5, 3.6, refM)
    # south second story: pair + single + pair + 2 small beside center pair
    for u in (2.2, 3.7, 8.85, 13.9, 15.4):
        win(u, 25.7, 1, 0, 1.0, 6.1, 8.55, refM)
    for u in (6.9, 10.8):
        win(u, 25.7, 1, 0, 0.7, 6.5, 8.1, refM)

    # --- entrance porch + tower (center U 6.6..11.1, projecting to V=-1.9)
    refP = box(6.35, 11.35, -1.95, 0.3, 0, 5.35)
    a, b = seg(6.35, -1.95, 11.35, -1.95)
    B.strip(a, b, 5.35, 5.72, "trim", 0.22, refP)      # modillion cornice
    B.dentils(a, b, 5.05, ref=refP, spacing=0.4)
    B.arch(a, b, 0.5, 2.7, 0.55, 4.55, mat="accent", ref=refP)  # arched entry
    B.rect(a, b, 0.5, 2.2, 0.55, 3.1, "accent", 0.1, refP)     # glazed doors
    B.rect(a, b, 0.5, 0.09, 0.55, 3.1, "trim", 0.12, refP)
    B.rect(a, b, 0.5, 3.4, 4.72, 5.02, "trim", 0.1, refP)      # carved name block
    for t in (0.13, 0.87):
        B.disc(a, b, t, 0.62, 4.55, "trim", 0.1, ref=refP)      # AD / 1906 circles
    B.steps(a, b, 0.5, w=3.0, top=0.55, nsteps=3, ref=refP)
    # tower enclosed stories above porch roof
    refT = box(6.6, 11.1, -1.7, 2.6, 5.35, 13.05)
    for u in (7.55, 8.85, 10.15):
        win(u, -1.7, 1, 0, 0.72, 6.15, 8.5, refT)      # tower 1st rect triple
        archw(u, -1.7, 1, 0, 0.72, 9.55, 11.9, refT)   # tower 2nd arched triple
    for side_u in (6.6, 11.1):                          # arched side recesses
        archw(side_u, 0.2, 0, 1, 1.1, 9.6, 11.8, refT)
        win(side_u, 0.2, 0, 1, 0.8, 6.3, 8.4, refT)
    for a, b in [seg(6.6, -1.7, 11.1, -1.7), seg(11.1, -1.7, 11.1, 2.6),
                 seg(11.1, 2.6, 6.6, 2.6), seg(6.6, 2.6, 6.6, -1.7)]:
        B.strip(a, b, 8.85, 9.12, "trim", 0.14, refT)   # tower string course
        B.strip(a, b, 12.78, 13.05, "trim", 0.18, refT)  # gallery sill
    # open gallery: corner stone pillars + 4 round white columns per face
    for u, v in ((6.85, -1.45), (10.85, -1.45), (10.85, 2.35), (6.85, 2.35)):
        c = pt(u, v)
        g.box("wall", [c[0], 14.12, -c[1]], [0.52, 2.15, 0.52],
              yaw=math.atan2(-U[1], U[0]))
    for i in range(4):
        t = (i + 1) / 5
        for u, v in ((6.6 + 4.5 * t, -1.7), (6.6 + 4.5 * t, 2.6),
                     (6.6, -1.7 + 4.3 * t), (11.1, -1.7 + 4.3 * t)):
            c = pt(u, v)
            g.cylinder("trim", [c[0], 13.05, -c[1]], 0.13, 2.15, segments=10)
    # dark gallery core so openings read open
    box(7.15, 10.55, -1.15, 2.05, 13.05, 15.2, "accent")
    for a, b in [seg(6.6, -1.7, 11.1, -1.7), seg(11.1, -1.7, 11.1, 2.6),
                 seg(11.1, 2.6, 6.6, 2.6), seg(6.6, 2.6, 6.6, -1.7)]:
        B.strip(a, b, 15.2, 15.55, "trim", 0.2, refT)   # gallery entablature
    hip(6.6, 11.1, -1.7, 2.6, 15.55, 17.55, inset=1.85, over=0.35)  # pyramidal
    c = pt(8.85, 0.45)
    g.box("trim", [c[0], 17.62, -c[1]], [0.9, 0.16, 0.9], yaw=math.atan2(-U[1], U[0]))
    g.cylinder("accent", [c[0], 17.65, -c[1]], 0.03, 1.6, segments=6)  # flagpole

    # --- south additions within OSM addition polygon
    refA = box(5.8, 11.6, 25.7, 32.6, 0, 5.6, "trim", top=True)   # 1915/41 concrete
    for v in (27.2, 29.0, 30.8, 32.0):
        win(5.8, v, 0, 1, 0.95, 2.2, 4.4, refA)        # filled openings (pale)
    for u in (7.6, 10.0):
        win(u, 32.6, 1, 0, 0.95, 2.2, 4.4, refA)
    refD = box(11.6, 14.3, 25.7, 35.3, 0, 3.7, "trim", top=True)  # 2001 ADA
    a, b = seg(14.3, 25.7, 14.3, 35.3)
    B.strip(a, b, 1.5, 1.78, "trim", 0.1, refD)
    B.door(a, b, 0.72, w=1.15, h0=0.15, h1=2.5, ref=refD)
    B.rect(a, b, 0.72, 1.9, 2.6, 3.95, "trim", 0.12, refD)  # entrance surround
    for t in (0.2, 0.42):
        B.window(a, b, t, 0.95, 1.5, 2.9, ref=refD)
    # 1941 vault: low shallow gable south of concrete addition
    box(6.4, 11.0, 32.6, 35.3, 0, 1.55, "roof")
    g.quad("roof", P(pt(6.3, 32.5), 1.55), P(pt(6.3, 35.4), 1.55),
           P(pt(8.7, 35.4), 2.25), P(pt(8.7, 32.5), 2.25), u=3, v=1)
    g.quad("roof", P(pt(11.1, 35.4), 1.55), P(pt(11.1, 32.5), 1.55),
           P(pt(8.7, 32.5), 2.25), P(pt(8.7, 35.4), 2.25), u=3, v=1)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("ashlar")
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Teton County Courthouse", "nrhpRef": REF,
             "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 3,
             "wallColor": [0.74, 0.63, 0.48, 1],   # sandstone
             "roofColor": [0.42, 0.40, 0.38, 1],   # wood shingle/concrete
             "accentColor": [0.16, 0.19, 0.22, 1],
             "eaveHeightM": EAVE, "totalHeightM": 17.7,
             "heightNote": "Manual model from nomination S7+photos; eave 9.2/ridge 12.4/tower roof 17.7m by photo proportion (manifest area-default 10.45 unusable); OSM footprint roots main rectangle, side wings project beyond it (flagged)."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
