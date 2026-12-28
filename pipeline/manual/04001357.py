#!/usr/bin/env python3
"""MANUAL bespoke model: Montana Veterans and Pioneers Memorial Building (04001357).
Read Section 7 + Photos pp.1,3,5,7,9,11,13,15,17,19,21 (west front,
SW museum/canopy, north ribbon windows, south blank limestone, east rear).
Evidence: 'large, flat-roofed, L-shaped, asymmetrical... reinforced
concrete, finished with Indiana limestone'; 'north wing three stories,
daylight basement; south museum wing single story, full basement';
'1970 one-story addition fills between wings, roughly rectangular;
1986 addition extends east from north wing'; west front 'centered
entrance, polished mahogany Minnesota Granite surrounds heavy bronze
double doors; recessed curtain wall rises full three-story height;
bronze glazing, golden plate insulating glass; lettering upper entrance;
separates horizontal windowless museum south from vertical massive
research north; flat concrete slab canopy, bronze fascia, projects above
entry and across patio south, plain square concrete pillars'.
Photos: ribbon window bands 3 floors west+north north wing (p.1,9),
blank ashlar limestone south/east museum (p.15,17), east 3-story block
small square windows + recessed loading entry (p.19), NW loading ramp
(p.7,11), rooftop penthouse/vents (p.3,19).
Heights: Overture 6.93m cannot be 3-story north wing (main-block/museum
height); north wing 11.4m (3 floors+parapet, photo), museum 6.4m,
1970 infill 5.6m. Limestone ashlar texture, golden-bronze glass accent.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model

REF, GERS = "04001357", "cf64e3ac-61df-42cb-9741-3480563edaff"
NORTH_H, MUSEUM_H, INFILL_H = 11.4, 6.4, 5.6

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    # zoned heights by edge location: north wing y>7, museum y<-9, infill between
    def edge_h(a, b):
        my = (a[1] + b[1]) / 2
        if my > 9.0: return NORTH_H
        if my < -7.0: return MUSEUM_H
        return INFILL_H
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        h = edge_h(a, b)
        B.wall(a, b, h, "wall", 0.0, 0.0)
        B.strip(a, b, h - 0.35, h, "trim", 0.12)  # parapet coping
    # flat roofs per zone (pitch/gravel, dark)
    B.box("roof", -26.1, 26.8, 10.0, 30.6, NORTH_H - 0.15, NORTH_H)
    B.box("roof", -23.2, 25.6, -33.6, -7.0, MUSEUM_H - 0.15, MUSEUM_H)
    B.box("roof", -26.9, 26.4, -7.0, 9.8, INFILL_H - 0.15, INFILL_H)
    # rooftop penthouse + vents (p.3, p.19)
    B.box("wall", 3, 11, 16, 22, NORTH_H, NORTH_H + 1.6)
    B.box("roof", 2.8, 11.2, 15.8, 22.2, NORTH_H + 1.6, NORTH_H + 1.75)
    g.cylinder("trim", [19, NORTH_H, -4], 0.55, 1.1, segments=12)
    g.cylinder("trim", [-13, MUSEUM_H, 20], 0.5, 0.9, segments=12)

    # --- west front, north wing: ribbon window bands, 3 floors (p.1) ---
    W_N = ([-25.9, 10.05], [-26.12, 28.27])
    for fl, (h0, h1) in enumerate([(1.0, 2.6), (4.4, 6.2), (7.9, 9.7)]):
        B.rect(W_N[0], W_N[1], 0.5, 13.5, h0, h1, mullions=4)
    # north facade ribbon bands (p.9)
    N = ([-26.12, 28.27], [26.5, 30.62])
    for h0, h1 in [(1.0, 2.6), (4.4, 6.2), (7.9, 9.7)]:
        B.rect(N[0], N[1], 0.42, 34.0, h0, h1, mullions=6)
        B.rect(N[0], N[1], 0.88, 10.0, h0, h1, mullions=4)
    # --- centered entrance: recessed 3-story golden curtain wall (p.1,3) ---
    # granite surround frame proud of west plane, curtain recessed behind
    B.box("accent", -27.62, -27.5, -6.85, 3.25, 0, 3.55)  # mahogany granite surround at doors
    B.box("wall", -27.65, -27.1, -7.7, -6.8, 0, NORTH_H)
    B.box("wall", -27.65, -27.1, 3.2, 4.1, 0, NORTH_H)
    B.box("wall", -27.65, -27.1, -7.7, 4.1, NORTH_H - 0.9, NORTH_H)  # lettering band zone
    CUR = ([-27.18, -6.8], [-27.18, 3.2])
    B.poly(CUR[0], CUR[1], 0.5, 9.9, [(-.5, 0.2), (.5, 0.2), (.5, NORTH_H - 0.95), (-.5, NORTH_H - 0.95)], "accent", 0.02)
    for k in range(6):  # bronze mullions
        B.poly(CUR[0], CUR[1], 0.08 + k * 0.168, 0.14, [(-.5, 0.2), (.5, 0.2), (.5, NORTH_H - .95), (-.5, NORTH_H - .95)], "trim", 0.06)
    for hh in (3.7, 7.3):  # floor transoms
        B.poly(CUR[0], CUR[1], 0.5, 9.9, [(-.5, hh), (.5, hh), (.5, hh + .16), (-.5, hh + .16)], "trim", 0.06)
    # bronze double doors at main level
    B.door(CUR[0], CUR[1], 0.5, w=2.6, h0=0.15, h1=3.3, double=True, transom=False)
    # flat slab canopy on square pillars, across entry + patio south (p.3)
    B.box("trim", -32.6, -27.0, -14.6, 4.5, 4.05, 4.45)
    B.box("accent", -32.65, -32.45, -14.65, 4.55, 3.85, 4.45)  # bronze fascia edge
    for yy in (-13.9, -9.6, -5.3, -1.0, 3.5):
        B.column(-32.0, yy, 0, 4.05, 0.34, mat="wall", square=True)
    # --- south museum wing: windowless limestone west+south (p.3,15,17) ---
    S = ([-23.52, -35.02], [25.9, -27.8])
    B.door(S[0], S[1], 0.93, w=1.2, h0=0.1, h1=2.5, transom=False)  # plain south door p.15
    B.rect(S[0], S[1], 0.06, 1.0, 4.6, 5.5)                        # small high vent/window
    W_S = ([-23.52, -35.02], [-24.16, -7.07])
    B.rect(W_S[0], W_S[1], 0.12, 1.0, 4.6, 5.5)
    # east rear: 3-story block small square windows, recessed loading (p.19)
    E_N = ([25.63, 2.45], [26.5, 30.62])
    for h0 in (2.2, 5.6, 9.0):
        for t in (0.62, 0.78, 0.92):
            B.rect(E_N[0], E_N[1], t, 1.1, h0, h0 + 1.15)
    B.box("accent", 25.5, 26.7, 11.0, 16.0, 0, 3.6)   # recessed loading entry shadow
    B.box("trim", 25.5, 27.9, 11.0, 16.0, 3.6, 3.85)   # loading canopy
    E_S = ([25.9, -27.8], [25.63, 2.45])
    for t in (0.25, 0.5, 0.75):
        B.rect(E_S[0], E_S[1], t, 1.0, 4.4, 5.4)
    # NW loading ramp/dock (p.7,11): dock platform + ramp along west-north
    B.box("trim", -29.6, -26.0, 22.0, 28.1, 0, 1.25)
    B.roof_quad("trim", ([-29.6, 22.0], 1.25), ([-26.0, 22.0], 1.25), ([-26.0, 15.0], 0.05), ([-29.6, 15.0], 0.05))
    B.door(W_N[0], W_N[1], 0.88, w=2.2, h0=1.25, h1=3.9, double=True, transom=False)
    return B

if __name__ == "__main__":
    write_model(REF, "Montana Veterans and Pioneers Memorial Building", GERS, build(),
                [0.80, 0.75, 0.66, 1], [0.42, 0.41, 0.39, 1], [0.55, 0.38, 0.18, 1],
                NORTH_H, NORTH_H + 1.75,
                "Manual model: north wing 11.4m (3 stories+daylight basement, Section 7/photo; Overture 6.93m is museum/main-block height, superseded), museum 6.4m, 1970 infill 5.6m, penthouse to 13.15m. Indiana limestone, golden bronze curtain wall.",
                texture="ashlar")
