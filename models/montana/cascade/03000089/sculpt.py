#!/usr/bin/env python3
"""MANUAL bespoke: Neihart School (03000089), 200 S. Main St., Neihart, 1940-41.
Read nomination Section 7 (incl. continuation sheet) + Photos PDF odd
pages 1,3,5,7,9,11,13,15,17,19 viewed (captions even pages; p.1 looking
SW, p.3 gym east gable looking W, p.7 classroom east looking NW, p.13
gym south looking NE, p.15 west looking NE, p.17 west/south looking SE),
cache-first, no NPS fetch.
Evidence: long one-story T-shaped WPA Rustic school, dark-stained
D-shaped logs without chinking, log ends extending at corners, concrete
foundation, low side-gabled classroom wing to north, high front-gabled
gymnasium to south, composite shingle / corrugated metal roof, square
brick chimney high in west slope off-center south, white milled trim.
East classroom elevation nine openings, eight tripled 4/4 windows;
main entrance frame enclosure with shed roof, glass-block sidelights,
double doors, ramp. Gym east gable: two paired tall narrow 6/6 windows,
louvered vent low in gable, white signs. North elevation: classroom
gable end rebuilt in half-log siding, paneled door with sidelights,
sign, roof extension on brackets over entrance; gym north pair of tall
windows + plywood door. South gym: four paired tall windows, double
doors, small plywood opening (plywood storage shed excluded). West:
classroom openings mostly in-filled, gabled entrance protruding with
double doors and coal-chute platforms; gym west two high short wide
6/6, two boarded basement windows, louvered vent.
Footprint: T rotated ~45 deg, 58 x 58 m bbox. Local u = NW along
classroom wing (42 m x 16 m), v = NE (east elevation side). Gym bar
u[-27.6,-10] v[-13.4,13.2] (17.6 x 26.6 m). Model follows footprint
massing exactly; compass names in text map to local sides (east=+v,
north=+u end, south=-u gym side, west=-v). Heights: Overture ML 5.22 m
taken as gym eave zone; classroom eave 3.7/ridge 7.0, gym eave 5.4/
ridge 9.8, chimney 10.39 by photo proportion (manifest total 10.02, flagged).
Plan: x=east, y=north, footprint centroid origin; glTF [x,h,-y].
No generic generator, no photo textures.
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
 {'gersId':'11c7566b-c18d-4c4c-a9d0-7d7b9efff68e','version':2,
  'outline':[[-110.731412,46.929244],[-110.731468,46.929208],[-110.73184,46.929479],[-110.731997,46.929379],[-110.7316,46.929089],[-110.731638,46.929064],[-110.731487,46.928954],[-110.731235,46.929115],[-110.731412,46.929244]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture, P
from manual_common import Builder, footprint

ROOT = _REPO
REF, GERS = "03000089", "11c7566b-c18d-4c4c-a9d0-7d7b9efff68e"
EU = (-0.7071, 0.7071)   # NW, along classroom wing toward north end
EV = (0.7071, 0.7071)    # NE, toward east elevation
def T(u, v):
    return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    yaw_u = math.atan2(-EU[1], EU[0])

    def box_walls(u0, u1, v0, v1, h0, h1, mat="wall"):
        ref = T((u0 + u1) / 2, (v0 + v1) / 2)
        for a, b in [(T(u0, v0), T(u0, v1)), (T(u0, v1), T(u1, v1)),
                     (T(u1, v1), T(u1, v0)), (T(u1, v0), T(u0, v0))]:
            B.wall(a, b, h1, mat, h0, 0.0, ref)
        return ref

    def gable(u0, u1, v0, v1, eave, top, axis, over=0.55):
        # axis 'u': ridge along u, gable ends at u0/u1; 'v': ridge along v
        if axis == "u":
            rv = (v0 + v1) / 2
            g.quad("roof", P(T(u0 - over, v0 - over), eave), P(T(u0 - over, v1 + over), eave),
                   P(T(u0 - over, rv), top), P(T(u1 + over, rv), top), u=8, v=2) \
                if False else None
            # east slope (+v) and west slope (-v)
            g.quad("roof", P(T(u0 - over, v1 + over), eave), P(T(u1 + over, v1 + over), eave),
                   P(T(u1 + over, rv), top), P(T(u0 - over, rv), top), u=10, v=2)
            g.quad("roof", P(T(u1 + over, v0 - over), eave), P(T(u0 - over, v0 - over), eave),
                   P(T(u0 - over, rv), top), P(T(u1 + over, rv), top), u=10, v=2)
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, rv), top))
        else:
            ru = (u0 + u1) / 2
            g.quad("roof", P(T(u0 - over, v0 - over), eave), P(T(u0 - over, v1 + over), eave),
                   P(T(ru, v1 + over), top), P(T(ru, v0 - over), top), u=8, v=2)
            g.quad("roof", P(T(u1 + over, v1 + over), eave), P(T(u1 + over, v0 - over), eave),
                   P(T(ru, v0 - over), top), P(T(ru, v1 + over), top), u=8, v=2)
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(ru, v), top))

    def log_corners(u0, u1, v0, v1, h1):
        # protruding log ends at corners, alternating courses
        for u, v in [(u0, v0), (u0, v1), (u1, v0), (u1, v1)]:
            for i in range(int(h1 / 0.42)):
                c = T(u, v)
                g.box("wall", [c[0], 0.65 + i * 0.42, -c[1]],
                      [0.55, 0.3, 0.34] if i % 2 == 0 else [0.34, 0.3, 0.55],
                      yaw=yaw_u)

    # --- classroom wing (north stem of T) and gymnasium (south bar)
    box_walls(-10, 33.9, -7.6, 8.6, 0, 0.55, "roof")            # concrete foundation
    refC = box_walls(-10, 33.9, -7.6, 8.6, 0.55, 3.7)
    gable(-10, 33.9, -7.6, 8.6, 3.7, 7.0, "u")
    box_walls(-27.6, -10, -13.4, 13.2, 0, 0.55, "roof")
    refG = box_walls(-27.6, -10, -13.4, 13.2, 0.55, 5.4)
    gable(-27.6, -10, -13.4, 13.2, 5.4, 9.8, "v")
    log_corners(-10, 33.9, -7.6, 8.6, 3.7)
    log_corners(-27.6, -10, -13.4, 13.2, 5.4)
    # square brick chimney high in west slope, off-center south
    c = T(-22.5, -4.5)
    g.box("roof", [c[0], 8.6, -c[1]], [0.85, 3.4, 0.85], yaw=yaw_u)
    g.box("trim", [c[0], 10.32, -c[1]], [1.0, 0.14, 1.0], yaw=yaw_u)

    # east classroom elevation: nine openings, tripled 4/4 windows
    ef = (T(-6, 8.6), T(32, 8.6))
    for i in range(9):
        t = 0.06 + i * 0.11
        B.window(ef[0], ef[1], t, 2.6, 0.95, 3.15, ref=refC, mullions=2)
        B.rect(ef[0], ef[1], t, 2.6, 2.0, 2.08, "trim", 0.09, refC)
    # main entrance enclosure at junction, shed roof, glass-block sidelights
    refE = box_walls(-9.5, -5.5, 8.6, 10.3, 0, 2.9)
    g.quad("roof", P(T(-9.9, 8.3), 3.35), P(T(-5.1, 8.3), 3.35),
           P(T(-5.1, 10.7), 2.9), P(T(-9.9, 10.7), 2.9), u=3, v=1)
    enf = (T(-9.5, 10.3), T(-5.5, 10.3))
    B.door(enf[0], enf[1], 0.5, w=1.7, h0=0.25, h1=2.45, ref=refE)
    for t in (0.16, 0.84):                                     # glass blocks
        B.rect(enf[0], enf[1], t, 0.85, 0.7, 2.45, "trim", 0.07, refE)
        for h in (1.15, 1.6, 2.05):
            B.rect(enf[0], enf[1], t, 0.85, h, h + 0.06, "accent", 0.09, refE)
    # north gable end: half-log wall, paneled door + sidelights, sign, brackets
    nf = (T(33.9, -7.6), T(33.9, 8.6))
    B.door(nf[0], nf[1], 0.5, w=1.05, h0=0.4, h1=2.55, ref=refC)
    for t in (0.4, 0.6):
        B.window(nf[0], nf[1], t, 0.42, 0.9, 2.45, ref=refC)
    B.rect(nf[0], nf[1], 0.5, 3.6, 2.95, 3.5, "trim", 0.08, refC)   # senior center sign
    g.quad("roof", P(T(33.9, -2.2), 3.75), P(T(33.9, 3.2), 3.75),
           P(T(35.3, 3.2), 3.45), P(T(35.3, -2.2), 3.45), u=3, v=1)  # roof extension
    for v in (-1.6, 0.5, 2.6):                                 # 2x4 brackets
        c = T(34.55, v)
        g.box("trim", [c[0], 3.25, -c[1]], [1.1, 0.12, 0.12], yaw=yaw_u)
    B.steps(nf[0], nf[1], 0.5, w=1.7, top=0.4, nsteps=3, ref=refC)
    # west classroom elevation: in-filled openings + gabled entrance
    wf = (T(32, -7.6), T(-6, -7.6))
    for i in range(8):
        t = 0.07 + i * 0.115
        if i in (0, 5):
            B.window(wf[0], wf[1], t, 2.5, 1.15, 2.95, ref=refC, mullions=2)
        else:                                                  # plywood/plank in-fill
            B.rect(wf[0], wf[1], t, 2.5, 1.15, 2.95, "trim", 0.05, refC)
            B.rect(wf[0], wf[1], t, 2.3, 1.3, 2.8, "wall", 0.075, refC)
    refW = box_walls(-3.5, 0.5, -10.1, -7.6, 0, 2.85)           # gabled entrance
    gable(-3.5, 0.5, -10.1, -7.6, 2.85, 3.85, "v", over=0.3)
    wenf = (T(0.5, -10.1), T(-3.5, -10.1))
    B.door(wenf[0], wenf[1], 0.5, w=1.65, h0=0.3, h1=2.45, ref=refW)
    for u in (-4.6, 1.6):                                      # coal-chute platforms
        c = T(u, -8.9)
        g.box("roof", [c[0], 0.7, -c[1]], [1.6, 1.4, 2.2], yaw=yaw_u)
    # gym east gable end: paired tall 6/6, vent, signs
    gf = (T(-27.6, 13.2), T(-10, 13.2))
    for t in (0.3, 0.7):
        B.window(gf[0], gf[1], t, 2.0, 1.0, 4.6, ref=refG, mullions=1)
        for h in (2.05, 2.9, 3.7):
            B.rect(gf[0], gf[1], t, 1.9, h, h + 0.07, "trim", 0.09, refG)
    B.rect(gf[0], gf[1], 0.5, 1.1, 5.9, 6.7, "accent", 0.07, refG)  # louvered vent
    B.rect(gf[0], gf[1], 0.5, 3.4, 4.85, 5.35, "trim", 0.08, refG)  # school sign
    B.rect(gf[0], gf[1], 0.78, 2.6, 4.55, 4.95, "trim", 0.08, refG) # senior center sign
    # gym west gable end: high short wide windows, boarded basement, vent
    gw = (T(-10, -13.4), T(-27.6, -13.4))
    for t in (0.32, 0.68):
        B.window(gw[0], gw[1], t, 1.7, 3.5, 4.9, ref=refG, mullions=1)
        B.rect(gw[0], gw[1], t, 1.3, 0.65, 1.7, "trim", 0.06, refG)
    B.rect(gw[0], gw[1], 0.5, 1.1, 5.9, 6.7, "accent", 0.07, refG)
    # gym south side: four paired tall windows, double doors, plywood opening
    sf = (T(-27.6, 13.2), T(-27.6, -13.4))
    for t in (0.16, 0.38, 0.74, 0.92):
        B.window(sf[0], sf[1], t, 2.0, 1.0, 4.6, ref=refG, mullions=1)
    B.door(sf[0], sf[1], 0.56, w=1.8, h0=0.35, h1=2.7, ref=refG)
    B.steps(sf[0], sf[1], 0.56, w=2.2, top=0.35, nsteps=2, ref=refG)
    # gym north side exposed segments: east pair tall, west plywood door
    gn1 = (T(-10, 8.6), T(-10, 13.2))
    B.window(gn1[0], gn1[1], 0.5, 2.0, 1.0, 4.6, ref=refG, mullions=1)
    gn2 = (T(-10, -13.4), T(-10, -7.6))
    B.rect(gn2[0], gn2[1], 0.5, 1.0, 0.4, 2.55, "trim", 0.06, refG)
    return B

def main():
    B = build()
    bm.facade_texture = plain_texture("clapboard")  # horizontal log courses
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": REF, "name": "Neihart School",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.37, 0.27, 0.18, 1],
             "roofColor": [0.33, 0.32, 0.31, 1],
             "accentColor": [0.15, 0.19, 0.23, 1],
             "eaveHeightM": 5.4, "totalHeightM": 10.39,
             "heightNote": "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13,15,17,19. T-plan dark log school following rotated footprint: classroom wing eave 3.7/ridge 7.0, gym eave 5.4/ridge 9.8, brick chimney 10.39m (photo-proportion override of manifest total 10.02); Overture ML 5.22m as gym eave zone. Storage sheds excluded. No generator, no photo textures."}
    print(bm.write_gltf(model, B.g, b""))

if __name__ == "__main__":
    main()
