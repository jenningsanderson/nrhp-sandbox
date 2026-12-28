#!/usr/bin/env python3
"""MANUAL bespoke: Silver King Ranch - Owen Byrnes Residence (92000114), 1914.
Read Section 7 (15 contributing resources) + Photos pp.1,3,5,7,9,11,13,15
(captions even pp.; residence pp.1 east, 3 north, 5 southwest).
Matched footprint is ONE building of the complex: model is the Owen Byrnes
Residence only; barn, loafing shed, bunkhouse, root cellar, blacksmith shop,
woodshed, ice house, smoke house, hunting camp etc. are NOT modeled (flagged).
Evidence: 61'9" x 31'8" two-story peeled square-notched log, cornerboards,
cement chinking, square massing with projecting rear (west) wing, steeply
pitched hipped roof capped by small gable, central chimney above gable peak,
rolled asphalt roof, ribbed metal on rear wing. East: open shed porch on log
posts spans first story, two doors at either end, pair of 1-over-1 windows
just off centre, enclosed former balcony/sitting room above porch. West:
single-story gabled wing, single 2-over-2 at west end, recessed porch along
south side with side entrance, low shed roof over patio south, north side
small paired 1-over-1 + long horizontal windows. North/south: 2-over-2
singly/paired below, 2-by-2 casements (hung units on sides) above.
Photo p.1 east: broad porch roof, log posts, upper enclosed dormer/balcony
centred under hip. p.3 north: main block + lower rear wing. p.5 SW: wing
gable + metal shed roofs.
FOOTPRINT FLAG (major/partial): ML polygon ~11.1 x 10.3 m rotated ~20 deg
covers main block + porch only; text total length 18.8 m incl. rear wing,
which is sculpted westward beyond the footprint (evidence form). Match is
provisional/low confidence in manifest. Heights by photo proportion:
eave 5.7 m, hip top 8.3 m, gable cap 8.9 m, chimney 9.5 m; Overture ML
height 3.80 m rejected for a two-story log house (flagged).
Local: u north along east face, v west (inward); v=0 porch front.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P

REF, GERS = "92000114", "344f360a-190b-407f-a11d-aeb76b97be41"
EU = (0.345, 0.939); EV = (-0.939, 0.345)      # u=north-ish, v=west-ish
VOFF = -5.16                                    # v=0 at east porch front
EAVE, HIP, CAP = 5.7, 8.3, 8.9
MU0, MU1, MV0, MV1 = -5.3, 5.3, 2.0, 10.3       # main block (porch v 0..2)

def T(u, v): return [u*EU[0] + (v+VOFF)*EV[0], u*EU[1] + (v+VOFF)*EV[1]]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])

def box_uv(B, u0, u1, v0, v1, h0, h1, mat):
    c = T((u0+u1)/2, (v0+v1)/2)
    B.g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- main two-story log block ----
    B.c = T(0, (MV0+MV1)/2)
    faces = {"east": seg(MU0, MV0, MU1, MV0), "north": seg(MU1, MV0, MU1, MV1),
             "west": seg(MU1, MV1, MU0, MV1), "south": seg(MU0, MV1, MU0, MV0)}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.42, "trim", 0.06)            # concrete foundation
        B.strip(a, bb, 3.02, 3.18, "trim", 0.05)         # chink band between stories
    # cornerboards
    for u, v in [(MU0, MV0), (MU1, MV0), (MU1, MV1), (MU0, MV1)]:
        box_uv(B, u-0.14, u+0.14, v-0.14, v+0.14, 0.42, EAVE, "trim")
    # hipped roof: eaves overhang, short ridge along v at u=0
    ov = 0.55
    e = [(MU0-ov, MV0-ov), (MU1+ov, MV0-ov), (MU1+ov, MV1+ov), (MU0-ov, MV1+ov)]
    r0, r1 = (0, 4.4), (0, 7.9)
    B.roof_quad("roof", (T(*e[0]), EAVE), (T(*e[1]), EAVE), (T(*r0), HIP), (T(*r0), HIP))
    B.roof_quad("roof", (T(*e[1]), EAVE), (T(*e[2]), EAVE), (T(*r1), HIP), (T(*r0), HIP))
    B.roof_quad("roof", (T(*e[2]), EAVE), (T(*e[3]), EAVE), (T(*r1), HIP), (T(*r1), HIP))
    B.roof_quad("roof", (T(*e[3]), EAVE), (T(*e[0]), EAVE), (T(*r0), HIP), (T(*r1), HIP))
    # small gable cap astride ridge (text: hipped roof capped by small gable)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*1.25, 4.7), HIP-0.15), (T(sgn*1.25, 7.6), HIP-0.15),
                    (T(0, 7.6), CAP), (T(0, 4.7), CAP)) if sgn > 0 else \
        B.roof_quad("roof", (T(sgn*1.25, 7.6), HIP-0.15), (T(sgn*1.25, 4.7), HIP-0.15),
                    (T(0, 4.7), CAP), (T(0, 7.6), CAP))
    for v in (4.7, 7.6):
        g.triangle("wall", P(T(-1.25, v), HIP-0.15), P(T(1.25, v), HIP-0.15), P(T(0, v), CAP))
    # central chimney above gable peak
    box_uv(B, -0.34, 0.34, 5.85, 6.53, CAP-0.5, 9.5, "trim")
    box_uv(B, -0.44, 0.44, 5.75, 6.63, 9.38, 9.5, "accent")
    # ---- east shed porch on log posts (photo p.1) ----
    box_uv(B, MU0, MU1, -0.15, MV0, 0.30, 0.46, "wall")  # porch deck
    for u in (-5.0, -3.35, -1.7, 0.0, 1.7, 3.35, 5.0):
        c = T(u, 0.22); B.column(c[0], c[1], 0.46, 3.28, r=0.13, mat="wall", square=True)
    B.roof_quad("roof", (T(MU0-0.35, -0.45), 3.34), (T(MU1+0.35, -0.45), 3.34),
                (T(MU1+0.35, MV0+0.25), 4.18), (T(MU0-0.35, MV0+0.25), 4.18))
    # east wall: doors at either end, paired windows just off centre
    ef = faces["east"]
    def et(u): return (u - MU0) / (MU1 - MU0)
    for u in (-4.25, 4.25):
        B.door(ef[0], ef[1], et(u), w=0.95, h0=0.46, h1=2.62, transom=False)
    for u in (-0.55, 0.45):
        B.rect(ef[0], ef[1], et(u), 0.78, 1.25, 2.75, mullions=0)
    for u in (-3.6, 3.6):                                # upper casements flanking balcony
        B.rect(ef[0], ef[1], et(u), 1.15, 4.15, 5.05, mullions=1)
    # enclosed balcony/sitting room above porch, centred
    B.c = T(0, 1.45)
    bfaces = {"east": seg(-1.65, 0.85, 1.65, 0.85), "north": seg(1.65, 0.85, 1.65, 2.05),
              "south": seg(-1.65, 2.05, -1.65, 0.85)}
    for name, (a, bb) in bfaces.items():
        B.wall(a, bb, 5.95, "wall", 3.95, 0)
    B.roof_quad("roof", (T(-1.95, 0.55), 6.02), (T(1.95, 0.55), 6.02),
                (T(1.95, 2.2), 6.55), (T(-1.95, 2.2), 6.55))
    B.strip(bfaces["east"][0], bfaces["east"][1], 5.82, 6.02, "trim", 0.10)  # balcony fascia
    bf = bfaces["east"]
    for u in (-1.0, 0.0, 1.0):
        B.rect(bf[0], bf[1], (u+1.65)/3.3, 0.72, 4.35, 5.65, mullions=0)
    # ---- north & south elevations: 2-over-2 below, wide casements above ----
    B.c = T(0, (MV0+MV1)/2)
    for name in ("north", "south"):
        a, bb = faces[name]
        def ft(v, name=name):
            return (v-MV0)/(MV1-MV0) if name == "north" else (MV1-v)/(MV1-MV0)
        for v in (3.6, 5.4, 7.2, 9.0):
            B.rect(a, bb, ft(v), 0.82, 1.30, 2.80, mullions=1)
        for v in (4.2, 6.6, 9.0):
            B.rect(a, bb, ft(v), 1.25, 4.10, 5.00, mullions=1)
    # ---- rear (west) single-story gabled wing, beyond footprint ----
    WU0, WU1, WV0, WV1, WE, WR = -3.2, 3.2, MV1-0.2, 17.5, 3.25, 5.05
    B.c = T(0, (WV0+WV1)/2)
    wfaces = {"north": seg(WU1, WV0, WU1, WV1), "west": seg(WU1, WV1, WU0, WV1),
              "south": seg(WU0, WV1, WU0, WV0)}
    for name, (a, bb) in wfaces.items():
        B.wall(a, bb, WE, "wall", 0, 0)
        B.strip(a, bb, 0, 0.38, "trim", 0.06)
    vm = 0.0
    B.roof_quad("roof", (T(WU1+0.45, WV0-0.2), WE), (T(WU1+0.45, WV1+0.45), WE),
                (T(vm, WV1+0.45), WR), (T(vm, WV0-0.2), WR))
    B.roof_quad("roof", (T(WU0-0.45, WV1+0.45), WE), (T(WU0-0.45, WV0-0.2), WE),
                (T(vm, WV0-0.2), WR), (T(vm, WV1+0.45), WR))
    g.triangle("wall", P(T(WU0, WV1), WE), P(T(WU1, WV1), WE), P(T(0, WV1), WR))
    wf = wfaces["west"]
    B.rect(wf[0], wf[1], 0.5, 0.85, 1.25, 2.70, mullions=1)      # single 2-over-2 west end
    nf = wfaces["north"]
    for v, w in ((12.2, 0.62), (13.0, 0.62), (15.6, 1.9)):        # paired small + long horizontal
        B.rect(nf[0], nf[1], (v-WV0)/(WV1-WV0), w, 1.55, 2.55, mullions=1)
    sf = wfaces["south"]
    B.door(sf[0], sf[1], (13.2-WV0)/(WV1-WV0), w=0.95, h0=0.38, h1=2.55, transom=False)
    B.rect(sf[0], sf[1], (15.8-WV0)/(WV1-WV0), 0.85, 1.30, 2.65, mullions=1)
    # low shed roof over south patio along wing
    B.roof_quad("roof", (T(WU0-1.55, WV1-0.3), 2.55), (T(WU0-1.55, WV0+1.2), 2.55),
                (T(WU0+0.1, WV0+1.2), 3.15), (T(WU0+0.1, WV1-0.3), 3.15))
    for v in (11.6, 14.0, 16.6):
        c = T(WU0-1.42, v); B.column(c[0], c[1], 0, 2.52, r=0.11, mat="wall", square=True)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Silver King Ranch", GERS, B,
        [0.42, 0.30, 0.20, 1], [0.25, 0.23, 0.21, 1], [0.14, 0.16, 0.18, 1],
        EAVE, 9.5,
        "Manual bespoke Owen Byrnes Residence from S7+Photos pp.1,3,5 viewed. Two-story "
        "log, hip roof+small gable cap eave 5.7m/cap 8.9m/chimney 9.5m by photo "
        "proportion (ML height 3.8m rejected), east shed porch on log posts, enclosed "
        "balcony above, rear west wing sculpted beyond partial ML footprint (flagged); "
        "other 14 contributing ranch resources not modeled. No generator, no photo textures.",
        texture="clapboard")
