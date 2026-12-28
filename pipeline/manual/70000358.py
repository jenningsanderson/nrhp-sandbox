#!/usr/bin/env python3
"""MANUAL bespoke model: Kluge House ("Maverick" House), Helena (70000358).

Read nomination Section 7 (.cache-nrhp-text/70000358.txt) and viewed
Photos PDF pp.1 (#1 toward south up Last Chance Gulch, end framework),
3 (#2 toward northwest, hewn squared logs), 5 (#3 toward west, front +
north end), 7 (gable end, X-brace) (cache-first, no NPS fetch).
No generic generator, no photo textures.
Evidence: small rectangular building, hewn-log construction with halved
cornering on first floor, native-stone foundation, second floor open
timber frame with cross-bracing and brick infilling (Silesian Fachwerk),
gable roof of wood shakes; early 1880s, Emil Kluge; abandoned/fire-gutted
at nomination. Photos add: steep shingle gable, wide eaves, single tall
upper window centered in each gable end, dark timber X-bracing panels on
gable + long sides, horizontal hewn-log first story with boarded openings,
small brick chimney near ridge, one-story shed-roofed lean-to across base
of north (NE) gable end, stone foundation/rubble retaining at base.
Footprint: Overture rectangle 10.5 x 6.2 m rotated ~34 deg (long axis
NE-SW, gable ends NE/SW). Local u=NE along ridge, v=NW across,
u -5.25..5.25, v -3.12..3.12. PROVISIONAL match (low confidence in
manifest) -- flagged. FOOTPRINT MISMATCH: rectangle excludes NE lean-to,
built proud. No Overture height (area-default 5.0/6.45 m placeholder
rejected); eave 5.3 m, ridge 8.3 m by photo proportion (two stories +
steep gable over 6.2 m span).
Materials note: wall=brick infill; log story = dark horizontal log strips
(roof material) over brick; timber frame = accent-dark beams.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model

REF, GERS = "70000358", "95eeca2a-095b-43b9-9284-6133eba8870c"
EAVE, RIDGE, LOG_TOP = 5.3, 8.3, 3.0
U = (0.829, 0.559)     # NE along ridge
V = (-0.559, 0.829)    # NW across

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                a[i] = u * U[0] + v * V[0]
                a[i + 2] = -(u * U[1] + v * V[1]); a[i + 1] = h

def beam(B, a, b, t0, t1, h0, h1, w=0.16):
    """Diagonal timber beam on a face between (t0,h0)-(t1,h1)."""
    n, L = B.outward(a, b)
    du = (t1 - t0) * L; dh = h1 - h0; ln = math.hypot(du, dh) or 1
    pu, ph = -dh / ln * w / 2, du / ln * w / 2
    tm, hm = (t0 + t1) / 2, (h0 + h1) / 2
    out = []
    for s, tt, hh in ((1, t0, h0), (1, t1, h1), (-1, t1, h1), (-1, t0, h0)):
        out.append(((tt - tm) + s * pu / L, hh + s * ph))
    # poly() outline u is fraction of width; use width=L, t_center=tm
    B.poly(a, b, tm, L, [(o[0], o[1]) for o in out], "accent", 0.10)

def timber_face(B, a, b, panels):
    """Second-floor half-timber: rails, posts, X-braces per panel."""
    B.strip(a, b, LOG_TOP, LOG_TOP + 0.22, "accent", 0.09)
    B.strip(a, b, EAVE - 0.24, EAVE, "accent", 0.09)
    for t in panels:
        B.rect(a, b, t, 0.2, LOG_TOP, EAVE, mat="accent", trim=False, mullions=0)
    for t0, t1 in zip(panels, panels[1:]):
        beam(B, a, b, t0 + 0.02, t1 - 0.02, LOG_TOP + 0.25, EAVE - 0.28)
        beam(B, a, b, t0 + 0.02, t1 - 0.02, EAVE - 0.28, LOG_TOP + 0.25)

def build():
    pts, _b = footprint(GERS)
    loc = [[-5.25, -3.12], [5.25, -3.12], [5.25, 3.12], [-5.25, 3.12]]
    B = Builder(loc); g = B.g
    se = (loc[0], loc[1]); ne = (loc[1], loc[2])
    nw = (loc[2], loc[3]); sw = (loc[3], loc[0])
    for a, b in (se, ne, nw, sw):
        B.wall(a, b, EAVE, "wall")                          # brick infill
        B.strip(a, b, 0.0, 0.5, "roof", 0.07)               # stone foundation
        # hewn-log first story: horizontal log strips
        h = 0.55
        while h < LOG_TOP - 0.1:
            B.strip(a, b, h, h + 0.21, "roof", 0.055)
            h += 0.27
    B.gable(-5.25, 5.25, -3.12, 3.12, EAVE, RIDGE, axis="x",
            gable_mat="wall", over=0.45)
    # gable-end timber X-bracing above eave + single tall window each end
    for a, b in (ne, sw):
        beam(B, a, b, 0.08, 0.42, EAVE + 0.15, RIDGE - 0.75)
        beam(B, a, b, 0.92, 0.58, EAVE + 0.15, RIDGE - 0.75)
        B.rect(a, b, 0.5, 0.78, 3.6, 5.05, mat="accent")
        B.rect(a, b, 0.5, 0.66, 5.5, 6.95, mat="accent")
    timber_face(B, ne[0], ne[1], [0.03, 0.5, 0.97])
    timber_face(B, sw[0], sw[1], [0.03, 0.5, 0.97])
    timber_face(B, se[0], se[1], [0.03, 0.27, 0.5, 0.73, 0.97])
    timber_face(B, nw[0], nw[1], [0.03, 0.27, 0.5, 0.73, 0.97])
    # long-side upper windows (tall narrow, boarded dark) between braces
    for t in (0.15, 0.5, 0.85):
        B.rect(se[0], se[1], t, 0.72, 3.55, 5.0, mat="accent")
    for t in (0.27, 0.73):
        B.rect(nw[0], nw[1], t, 0.72, 3.55, 5.0, mat="accent")
    # first-floor openings: SE door + windows, NW windows, SW window
    B.door(se[0], se[1], 0.5, w=0.95, h0=0.5, h1=2.65, transom=False)
    for t in (0.18, 0.82):
        B.rect(se[0], se[1], t, 0.75, 1.15, 2.55, mat="accent")
    for t in (0.3, 0.7):
        B.rect(nw[0], nw[1], t, 0.75, 1.15, 2.55, mat="accent")
    B.rect(sw[0], sw[1], 0.5, 0.75, 1.15, 2.55, mat="accent")
    beam(B, sw[0], sw[1], 0.18, 0.82, 0.65, 2.85, w=0.2)   # X-brace p.7
    beam(B, sw[0], sw[1], 0.18, 0.82, 2.85, 0.65, w=0.2)
    # halved cornering: protruding log ends at corners, first story
    for cx, cy in loc:
        for i, h in enumerate((0.75, 1.3, 1.85, 2.4)):
            dx = 0.16 if cx > 0 else -0.16
            dy = 0.16 if cy > 0 else -0.16
            if i % 2:
                B.box("roof", cx - 0.14, cx + 0.14 + dx, cy - 0.11, cy + 0.11, h, h + 0.2)
            else:
                B.box("roof", cx - 0.11, cx + 0.11, cy - 0.14, cy + 0.14 + dy, h, h + 0.2)
    # small brick chimney near ridge, NE half (photos pp.3,5)
    B.chimney(2.1, 0.0, 7.2, 8.95, w=0.58, mat="wall")
    # NE lean-to across gable base (proud of footprint)
    B.box("wall", 5.25, 6.95, -2.45, 2.45, 0.0, 2.35)
    lf = ([6.95, -2.45], [6.95, 2.45])
    h = 0.3
    while h < 2.2:
        B.strip(lf[0], lf[1], h, h + 0.2, "roof", 0.05)
        h += 0.27
    B.roof_quad("roof", ([7.25, -2.75], 2.35), ([7.25, 2.75], 2.35),
                ([5.05, 2.75], 3.05), ([5.05, -2.75], 3.05))
    for yy in (-2.45, 2.45):
        g.triangle("wall", [5.25, 2.35, -yy], [6.95, 2.35, -yy], [5.25, 3.0, -yy])
    B.door(lf[0], lf[1], 0.5, w=0.95, h0=0.15, h1=2.1, transom=False)
    B.rect(lf[0], lf[1], 0.18, 0.65, 1.1, 1.95, mat="accent")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Kluge House", GERS, B,
                wall=[0.68, 0.47, 0.36, 1],       # brick infill
                roof=[0.36, 0.31, 0.26, 1],       # wood shakes / hewn logs
                accent=[0.18, 0.14, 0.11, 1],     # dark timber frame
                eave=EAVE, total=RIDGE,
                note="Manual model from nomination Section 7 + Photos pp.1,3,5,7; "
                     "eave 5.3m/ridge 8.3m by photo proportion (no Overture "
                     "height; area-default placeholder rejected). Provisional "
                     "match; rectangle footprint excludes NE lean-to, built proud.",
                texture="brick")

if __name__ == "__main__":
    main()
