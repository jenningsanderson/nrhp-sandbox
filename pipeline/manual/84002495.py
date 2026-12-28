#!/usr/bin/env python3
"""MANUAL bespoke model: Murphy, John T., House (84002495), 418 N Benton.
Read Section 7 + Photos pp.1,3,5,7,9 (east+north, south, west, east,
southeast). Evidence: 'front portion simple 1 1/2-story intersecting
gable with projecting front entry and bay window; rear full two stories,
flattened gable roof behind ridgeline of front'; 'wood frame, rubble
stone foundation'; 'wide wooden stairs to double door entrance, vestibule
projects slightly; wrap-around front porch, second front entry south of
main; paired Doric columns mark main entry, groups of three columns and
pilasters otherwise'; 'primary windows 2/2 double-hung wood sash, later
dormer/replacement fixed or 1/1'; rear extends 40ft west, 2 stories+attic;
south side door, late-1950s bay with large center fixed glass, south porch
concrete slab, rebuilt porch roof; early hipped-roof kitchen addition west
end, clapboard south wall, exterior chimney west wall, back door west;
early-1900s Neo-Classical wrap porch replaced Victorian; front balcony
doorway replaced by pair 1/1 Prairie windows; hipped dormer triplet leaded
-> late-1940s larger shed dormer front + shed projection rear; south 2nd
floor balcony survives; asbestos siding 1950s (photo: pale), asphalt
shingles 1970 over wood shingle.
Photos p.7 east/SE: porch wraps east+south, paired columns, stairs SE,
east gable paired windows, shed dormer south slope w/ 2 pairs windows;
p.1 north: steep front gable, small balcony north; p.3 south rear:
2-story, shed porch roof, fixed-glass bay; p.5 west: flattened gable,
kitchen addition, chimney.
Heights: Overture 4.19m eave (porch/front eave zone); front ridge 7.39
(prior total), rear flattened ridge 7.1 behind. Pale siding, dark roof.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model, P

REF, GERS = "84002495", "1fabe462-4751-414e-9a25-9f5a03c8ddca"
EAVE, FRONT_RIDGE, REAR_RIDGE = 4.19, 7.39, 7.05

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # rubble stone foundation + wood-frame walls to eave, footprint
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        B.wall(a, b, 0.8, "roof", 0.0, 0.05)
        B.wall(a, b, EAVE, "wall", 0.8, 0.0)
        B.strip(a, b, EAVE - 0.24, EAVE, "trim", 0.12)
    # rear 2-story flattened gable (ridge E-W, west portion) + attic
    B.gable(x0, 3.5, y0 + 0.4, y1 - 0.4, EAVE + 1.15, REAR_RIDGE, axis="x", over=0.35)
    B.box("wall", x0, 3.5, y0 + 0.4, y1 - 0.4, EAVE, EAVE + 1.15)  # rear upper story band
    # front intersecting gables: main ridge N-S over east front + cross gable E-W north part
    B.gable(3.0, x1 - 0.2, -2.2, y1 - 0.3, EAVE, FRONT_RIDGE, axis="y", over=0.35)
    B.gable(3.0, x1 + 0.1, 1.8, y1 - 0.3, EAVE, FRONT_RIDGE - 0.25, axis="x", over=0.3)
    # south front wing gable (ridge E-W) closing roof over SE portion
    B.gable(2.5, 10.4, y0 + 0.15, 2.0, EAVE, 6.55, axis="x", over=0.3)
    # shed dormer on front south slope (late-1940s, replaces hipped triplet dormer)
    B.box("wall", 5.2, 10.6, -5.15, -3.35, EAVE + 0.55, EAVE + 2.05)
    B.roof_quad("roof", ([5.0, -5.35], EAVE + 2.05), ([10.8, -5.35], EAVE + 2.05),
                ([10.8, -3.1], EAVE + 2.5), ([5.0, -3.1], EAVE + 2.5))
    D = ([5.2, -5.15], [10.6, -5.15])
    for t in (0.22, 0.38, 0.62, 0.78):
        B.rect(D[0], D[1], t, 0.72, EAVE + 0.85, EAVE + 1.9)
    # rear shed projection (1940s upstairs enlargement, north slope rear)
    B.box("wall", -12.5, 1.5, y1 - 1.9, y1 - 0.25, EAVE + 1.2, EAVE + 2.35)
    B.roof_quad("roof", ([-12.7, y1 - 0.1], EAVE + 2.35), ([1.7, y1 - 0.1], EAVE + 2.35),
                ([1.7, y1 - 2.05], EAVE + 2.75), ([-12.7, y1 - 2.05], EAVE + 2.75))
    for t in (0.15, 0.35, 0.55, 0.75, 0.92):
        B.rect([-12.5, y1 - 0.25], [1.5, y1 - 0.25], t, 0.85, EAVE + 1.45, EAVE + 2.25)
    B.chimney(x0 + 0.45, 0.5, 4.5, 8.0, 0.75)  # exterior kitchen chimney, west wall

    # --- Neo-Classical wrap-around porch: east + south, paired/grouped Doric columns ---
    deck_h, porch_roof = 0.95, 3.75
    # east porch
    B.box("trim", x1 - 0.1, x1 + 2.15, -2.2, y1 - 0.1, 0, deck_h)
    B.box("roof", x1 - 0.25, x1 + 2.4, -2.45, y1 + 0.15, porch_roof, porch_roof + 0.22)
    B.strip([x1 + 2.4, -2.45], [x1 + 2.4, y1 + 0.15], porch_roof - 0.32, porch_roof, "trim", 0.02)
    for yy in (-1.9, 1.2, 4.4, 7.6):  # paired columns at bays
        B.column(x1 + 1.9, yy - 0.24, deck_h, porch_roof, 0.13)
        B.column(x1 + 1.9, yy + 0.24, deck_h, porch_roof, 0.13)
    # south porch (wraps to rear bay)
    B.box("trim", -6.5, x1 + 2.15, y0 - 2.0, y0 + 0.1, 0, deck_h - 0.15)
    B.roof_quad("roof", ([-6.7, y0 - 2.25], porch_roof - 0.25), ([x1 + 2.4, y0 - 2.25], porch_roof - 0.25),
                ([x1 + 0.2, y0 + 0.3], porch_roof + 0.35), ([-6.7, y0 + 0.3], porch_roof + 0.35))
    for xx in (-5.8, -2.4, 1.0, 4.4, 7.8, 11.2, 14.6):
        B.column(xx, y0 - 1.72, deck_h - 0.15, porch_roof - 0.28, 0.12)
    # porch balustrade (asbestos-clad in photo: pale solid panels)
    B.box("trim", x1 + 1.98, x1 + 2.1, -2.1, 0.6, deck_h, deck_h + 0.75)
    B.box("trim", x1 + 1.98, x1 + 2.1, 5.2, y1 - 0.2, deck_h, deck_h + 0.75)
    B.box("trim", -6.4, 9.5, y0 - 1.86, y0 - 1.74, deck_h - 0.15, deck_h + 0.6)
    # wide stairs at main entry (SE of east porch, photo p.7)
    E = ([x1, -2.04], [x1, 8.17])
    B.steps(E[0], E[1], 0.30, w=2.4, top=deck_h, n=5)

    # --- east facade: projecting vestibule, double door, 2nd entry south, bay, gable pair ---
    B.box("wall", x1 - 0.05, x1 + 0.55, 0.7, 3.1, deck_h, 3.7)  # projecting vestibule
    B.door([x1 + 0.55, 0.7], [x1 + 0.55, 3.1], 0.5, w=1.5, h0=deck_h, h1=3.35, double=True)
    B.door(E[0], E[1], 0.16, w=1.1, h0=deck_h, h1=3.3)          # second front entry south
    B.rect(E[0], E[1], 0.62, 1.0, 1.5, 3.45)                    # 2/2 sash
    B.rect(E[0], E[1], 0.86, 1.0, 1.5, 3.45)
    B.rect(E[0], E[1], 0.44, 0.85, 5.0, 6.55)                   # east gable Prairie pair
    B.rect(E[0], E[1], 0.56, 0.85, 5.0, 6.55)
    # projecting bay window south-east front (under porch roof)
    B.box("wall", 10.3, x1 + 0.35, -2.0, 0.35, deck_h, 3.55)
    B.rect([x1 + 0.35, -2.0], [x1 + 0.35, 0.35], 0.5, 1.5, 1.5, 3.3)
    # north facade: 2/2 windows, small balcony (p.1), rear upper windows
    N = ([x1 - 0.02, y1], [-9.09, y1])
    for t in (0.14, 0.34, 0.58, 0.8):
        B.rect(N[0], N[1], t, 0.95, 1.5, 3.45)
    for t in (0.55, 0.75, 0.92):
        B.rect(N[0], N[1], t, 0.9, 4.55, 6.1)
    B.box("trim", 8.6, 11.2, y1, y1 + 0.95, 4.35, 4.5)          # north balcony deck
    B.box("trim", 8.6, 11.2, y1 + 0.85, y1 + 0.95, 4.5, 5.35)
    for xx in (8.8, 11.0): B.column(xx, y1 + 0.8, 0.8, 4.35, 0.09)
    # south rear: fixed-glass bay, side door, upper 2/2 + balcony
    S = ([-14.54, y0], [10.29, y0])
    B.box("wall", -4.6, -1.2, y0 - 0.85, y0 + 0.05, 0.8, 3.45)  # 1950s bay
    B.rect([-4.6, y0 - 0.85], [-1.2, y0 - 0.85], 0.5, 2.3, 1.35, 3.15)  # large center fixed glass
    B.door(S[0], S[1], 0.38, w=1.05, h0=0.8, h1=3.2)
    for t in (0.12, 0.62, 0.8, 0.94):
        B.rect(S[0], S[1], t, 0.95, 1.5, 3.45)
    for t in (0.14, 0.3, 0.48, 0.66):
        B.rect(S[0], S[1], t, 0.9, 4.55, 6.1)
    B.box("trim", 5.4, 8.0, y0 - 0.95, y0, 4.35, 4.5)           # south 2nd-floor balcony
    B.box("trim", 5.4, 8.0, y0 - 0.95, y0 - 0.85, 4.5, 5.35)
    # west: hipped kitchen addition, back door, windows
    B.hip(x0 - 0.15, x0 + 4.6, -4.4, 3.4, 3.55, 5.1, 2.2, over=0.25)
    Wd = ([x0, 1.07], [x0, -7.2])
    B.door(Wd[0], Wd[1], 0.42, w=1.1, h0=0.8, h1=3.2)
    B.rect(Wd[0], Wd[1], 0.18, 0.9, 4.55, 6.0)
    B.rect(Wd[0], Wd[1], 0.72, 0.95, 1.5, 3.4)
    return B

if __name__ == "__main__":
    write_model(REF, "Murphy, John T., House", GERS, build(),
                [0.91, 0.89, 0.83, 1], [0.30, 0.28, 0.26, 1], [0.18, 0.22, 0.26, 1],
                EAVE, FRONT_RIDGE,
                "Manual model: Overture eave 4.19m, front intersecting-gable ridge 7.39m, rear flattened gable 7.05m behind, wrap porch paired Doric columns. Pale asbestos/clapboard siding per photo/Section 7.",
                texture="clapboard")
