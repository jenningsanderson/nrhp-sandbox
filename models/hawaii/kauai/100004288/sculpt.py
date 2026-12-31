#!/usr/bin/env python3
"""Sueoka Market, 5392 Koloa Rd, Koloa. Individual sculpt from nomination
Section 7 + photos in the 82-page Text PDF (Photos PDF not digitized):
one-story wood-frame Western False Front, shallow corrugated-metal gable
roof, red paneled-metal false-front parapet with ogee/angled top and
half-elliptical slatted vent, sloping metal awning (11 ft at wall to
10'4" over sidewalk, 7 ft projection) wrapping front and west side,
six storefront bays with jalousie transoms, rock pillars/base, west
entrance in 18-inch rock wall, rear 1927-45 warehouse addition (deep-red
wood, partially open slatted second floor), green corrugated/wood rear
gable end with slatted vent and red door, PV panels on roof.
Footprint 8d846e7d (point-in-footprint, name-sim 1.00): pentagon
18.9 m wide (NE-SW) x 39.4 m deep (NW facade to SE rear), 746.5 m2.
Frame: u at -59.9 deg = depth, NW facade u=-23.3 to SE rear u=16.2;
v = u+90, SW side v=-11.36, NE party side v=7.57. Anchor is the
footprint ring vertex-mean, never the NRHP point. No photo textures."""
import math, sys
from pathlib import Path
REF = "100004288"; NAME = "Sueoka Market"; GERS = "8d846e7d-ed6c-43fb-9930-2314d3846d78"
ANG = -59.9; EAVE = 4.55; TOTAL = 6.95
# accent is one shared dark tone: dark glass, dark rock pillars/base/west
# wall, and the dark-green rear siding (four-material palette limit)
WALL = [0.58, 0.17, 0.13, 1]; ROOF = [0.66, 0.68, 0.66, 1]; ACCENT = [0.09, 0.22, 0.15, 1]; TEXTURE = "stone"
ANCHOR = (-159.46523196, 21.90396538)
WKB = "0103000000010000000600000068cefa94e3ee63c04b299e6978e7354002486de2e4ee63c019703bd972e735401b907351e3ee63c0ed0676a15ee7354080160104e2ee63c0f6402b3064e735409e8bd019e2ee63c07933b44b65e7354068cefa94e3ee63c04b299e6978e73540"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8d846e7d-ed6c-43fb-9930-2314d3846d78', 'version': 3, 'outline': [[-159.465281, 21.9041811], [-159.46544, 21.9040962], [-159.4652488, 21.9037877], [-159.4650898, 21.9038725], [-159.4651002, 21.9038894], [-159.465281, 21.9041811]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS = footprint_from_wkb(WKB, ANCHOR[0], ANCHOR[1])
T, TH = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, TH)
    B = s.B
    def pane(seg, t, w, h0, h1, mat="accent", frame="trim", off=0.07):
        # one undivided pane (no mullions) in a thin frame
        a, b = T(*seg[0]), T(*seg[1])
        if frame:
            B.poly(a, b, t, w + 0.16, [(-.5, h0 - .05), (.5, h0 - .05),
                   (.5, h1 + .05), (-.5, h1 + .05)], frame, off - 0.02)
        B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # main store block (NW, red) and rear warehouse addition (SE, green)
    s.walls(-23.3, 2.0, -11.36, 7.57, 0, EAVE)
    s.walls(2.0, 16.2, -11.36, 7.57, 0, 4.35, mat="accent")  # green rear
    # shallow corrugated roofs: store gable full width; rear gable set back
    # from the SW strip so the slatted upper addition stands clear of it
    s.roof_gable(-23.3, 2.5, -11.36, 7.57, EAVE, 5.65, axis="u", over=0.35)
    s.roof_gable(2.5, 16.2, -8.4, 7.57, 4.35, 5.55, axis="u", over=0.35,
                 gable="accent")
    s.box(2.5, 16.2, -11.36, -8.4, 3.32, 3.48, "roof")  # SW strip roof
    # Western false front, proud of the facade: full-width parapet to
    # 5.5 m, stepped ogee shoulders, raised centre (~40% of facade width)
    # to TOTAL, white border band following the stepped profile
    s.box(-23.68, -23.05, -11.3, 7.5, 3.3, 5.5, "wall")
    for v0, v1, top in ((-7.3, -6.55, 5.82), (2.75, 3.5, 5.82),
                        (-6.55, -5.7, 6.12), (1.9, 2.75, 6.12),
                        (-5.7, 1.9, TOTAL)):
        s.box(-23.68, -23.05, v0, v1, 5.5, top, "wall")
    # white border: top band on every step + vertical drops at the steps
    for v0, v1, top in ((-11.3, -7.3, 5.5), (3.5, 7.5, 5.5),
                        (-7.3, -6.55, 5.82), (2.75, 3.5, 5.82),
                        (-6.55, -5.7, 6.12), (1.9, 2.75, 6.12),
                        (-5.7, 1.9, TOTAL)):
        s.box(-23.76, -23.64, v0, v1, top - 0.24, top, "trim")
    for v, h0, h1 in ((-7.3, 5.5, 5.82), (3.5, 5.5, 5.82),
                      (-6.55, 5.82, 6.12), (2.75, 5.82, 6.12),
                      (-5.7, 6.12, TOTAL), (1.9, 6.12, TOTAL),
                      (-11.3, 3.45, 5.5), (7.5, 3.45, 5.5)):
        s.box(-23.76, -23.64, v - 0.11, v + 0.11, h0, h1, "trim")
    # shallow angled (peaked) cap on the raised centre, white-edged
    for u in (-23.68, -23.05):
        B.g.triangle("wall", P(T(u, -5.7), 6.7), P(T(u, 1.9), 6.7),
                     P(T(u, -1.9), TOTAL))
    for v0, v1 in ((-5.7, -1.9), (-1.9, 1.9)):
        B.g.quad("trim", P(T(-23.76, v0), 6.62), P(T(-23.76, v1), TOTAL - 0.08),
                 P(T(-23.64, v1), TOTAL - 0.08), P(T(-23.64, v0), 6.62))
    # large centred half-ellipse attic vent on the parapet front face:
    # white frame, pale slats with dark slat lines
    facade = ((-23.68, -11.36), (-23.68, 7.57))
    def half_ellipse(seg, t, w, h_base, h_top, mat, off):
        a, b = T(*seg[0]), T(*seg[1])
        o = [(-.5, h_base)] + [(0.5 * math.cos(math.pi * i / 12),
             h_base + (h_top - h_base) * math.sin(math.pi * i / 12))
             for i in range(12, -1, -1)] + [(.5, h_base)]
        B.poly(a, b, t, w, o, mat, off)
    half_ellipse(facade, 0.50, 4.3, 4.42, 6.18, "trim", 0.05)
    half_ellipse(facade, 0.50, 3.85, 4.55, 6.02, "roof", 0.08)
    for h, w in ((4.85, 3.7), (5.15, 3.55), (5.45, 3.1), (5.72, 2.4)):
        pane(facade, 0.50, w, h, h + 0.07, frame=None, off=0.11)
    # sloping metal awning (7 ft projection, 11 ft at wall to 10'4" at the
    # edge) wrapping the facade and the SW (west) side, deep red fascia
    s.roof_shed_u(-25.5, -23.3, -13.5, 7.9, 3.15, 3.38, over=0.05)
    s.roof_shed_v(-23.3, -7.0, -13.5, -11.36, 3.15, 3.38, over=0.05)
    s.box(-25.58, -25.38, -13.5, 7.9, 2.88, 3.18, "wall")   # front fascia
    s.box(-25.5, -7.0, -13.58, -13.38, 2.88, 3.18, "wall")  # SW fascia
    # exactly six large single-pane storefront bays, jalousie transom
    # strip above each, dark rock pillars between and a rock base
    s.box(-23.52, -23.28, -11.36, 7.57, 0, 0.55, "accent")  # rock base
    for t in (0.10, 0.26, 0.42, 0.58, 0.74, 0.90):
        pane(facade, t, 2.35, 0.55, 2.45)
        pane(facade, t, 2.35, 2.53, 2.98)  # transom
        for h in (2.63, 2.75, 2.87):       # jalousie slats
            pane(facade, t, 2.35, h, h + 0.045, mat="trim", frame=None,
                 off=0.10)
    for v in (-11.05, -7.9, -4.85, -1.8, 1.25, 4.3, 7.26):
        s.box(-23.55, -23.25, v - 0.31, v + 0.31, 0, 3.3, "accent")
    # SW (west) elevation: dark rock wall under the awning wrap with the
    # single cut entrance, then red wall to the rear addition
    s.box(-23.3, -6.5, -11.5, -11.3, 0, 3.35, "accent")  # rock west wall
    sw = ((-23.3, -11.5), (16.2, -11.5))
    pane(sw, 0.115, 1.9, 0.05, 2.6)                      # entrance
    pane(sw, 0.115, 0.08, 0.05, 2.6, mat="trim", frame=None, off=0.10)
    pane(sw, 0.30, 2.4, 1.0, 2.6)                        # snack walk-up
    # deep-red lower rear addition on the SW side, screened openings
    s.box(2.0, 14.0, -11.5, -11.3, 0, 3.35, "wall")
    for u in (7.5, 11.0):
        t = (u + 23.3) / 39.5
        pane(sw, t, 2.6, 0.7, 2.9)
        pane(sw, t, 2.6, 1.72, 1.79, mat="trim", frame=None, off=0.10)
    # open slatted second floor over the lower addition: dark interior
    # behind vertical red-brown slats, flat overhanging roof
    s.box(3.2, 12.3, -10.95, -8.65, 3.48, 6.25, "accent")  # dark interior
    for i in range(18):
        u = 3.05 + i * 0.55
        s.box(u, u + 0.2, -11.44, -11.3, 3.48, 6.25, "wall")
    for u in (3.0, 12.3):  # slatted end faces
        for j in range(5):
            v = -11.3 + j * 0.55
            s.box(u, u + 0.2, v, v + 0.2, 3.48, 6.25, "wall")
    s.box(3.0, 12.5, -11.46, -11.28, 3.48, 3.72, "wall")   # sill rail
    s.box(3.0, 12.5, -11.46, -11.28, 6.02, 6.25, "wall")   # head rail
    s.box(2.7, 12.8, -11.78, -8.3, 6.25, 6.45, "roof")     # flat roof
    s.box(2.7, 12.8, -11.82, -11.66, 6.02, 6.28, "wall")   # roof fascia
    # SE rear gable end: louvered vent under the ridge, red bathroom
    # door at the SW end of the green wall
    rear = ((16.2, -11.36), (16.2, 7.57))
    pane(rear, 0.585, 1.25, 4.55, 5.3)
    for h in (4.72, 4.9, 5.08):
        pane(rear, 0.585, 1.25, h, h + 0.06, mat="trim", frame=None, off=0.10)
    pane(rear, 0.055, 1.0, 0.15, 2.35, mat="wall")  # red door
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
    "Awning 3.35m at wall per nomination (11ft); eave 4.55 and false-front parapet total 6.95 from photo proportion vs 18.9m facade width; ridge 5.9 shallow pitch.",
    photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
if __name__ == "__main__":
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate"))
