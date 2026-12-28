#!/usr/bin/env python3
"""MANUAL bespoke model: Western Life Insurance Company Helena Branch Office
(12000784), 600 N. Park Ave, Helena. Read Section 7 narrative from
.cache-nrhp-text/12000784.txt and viewed Photos PDF all 16 pp. (p.1 drawing
sheet A-6 elevations, p.2 SE view, p.3 west/south, p.4 north, p.5 NW, p.6
south face of north wing + stair, p.7 main entry, p.8 logo plaque, pp.9-13
details, pp.14-16 drawings). Cache-first, no NPS fetch.
Evidence: 1962 Modern, one-and-two-story T footprint, flat roofs. One-story
south wing abuts two-story north wing at center of its long face; primary
entry east facade at the junction, aluminum/glass vestibule, deep eaves
sloped soffit, aluminum fascia. Curtain wall east+west of south wing: three
bays 4-5-4 vertical pattern, central blue-tint ribbon window, turquoise
insulated metal panels above/below, aluminum mullions. South end wall brick
veneer above fascia, metal coping. Two-story wing: polished pink granite
veneer wraps easterly third of south facade + east end; westerly brick veneer
(Norman orange/yellow) south/west/north; north facade east half two-story
curtain wall, three bays, ceramic-tile piers (beige/gray), rhythm
1-3-2-3-2-3-1, turquoise spandrels, black/white granite panel frame; concrete
screen-block wall enclosing secondary entry upper south; exterior stair to
second floor west/south; secondary doors west/south/north; logo plaque by
entry; '600 N. PARK' letters on granite (panel only).
Footprint T matches: north bar 19.3x8.7 m, south stem 10.4x14.8 m.
Heights: one-story eave 4.3 m (Overture ML 4.49 m), two-story 7.2 m by
photo ratio (inferred). Palette: wall=Norman brick, roof=pink granite,
trim=aluminum/ceramic tile, accent=turquoise glass/panels. No photo textures.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_common import Builder, footprint, P
from manual_lib import write_model

REF, GERS = "12000784", "f694e3dd-9961-4e0a-b44a-28711f529ed7"
H1, H2 = 4.3, 7.2
# north two-story bar / south one-story stem, from footprint
NX0, NX1, NY0, NY1 = -10.0, 9.3, 0.9, 9.6
SX0, SX1, SY0, SY1 = -4.6, 5.8, -12.9, 1.9
NREF, SREF = (-0.35, 5.25), (0.6, -5.5)

class B(Builder):
    def curtain(self, a, b, ref, modules, h0=0.55, h1=3.55):
        """South-wing curtain: turquoise panels above/below ribbon window."""
        n, L = self.outward(a, b, ref)
        # segmented modules: turquoise panels above/below ribbon glass
        for i in range(modules):
            t = 0.02 + 0.96*(i+0.5)/modules
            mw = 0.96*L/modules - 0.06
            self.rect(a, b, t, mw, h0, h0+0.8, "accent", 0.07, ref)
            self.rect(a, b, t, mw, h1-0.7, h1, "accent", 0.07, ref)
            self.rect(a, b, t, mw, h0+0.88, h1-0.78, "accent", 0.10, ref)
        # re-tint ribbon darker by overlaying narrower accent band is same mat;
        # vertical mullions carry the 4-5-4 rhythm
        for i in range(modules+1):
            t = 0.02 + 0.96*i/modules
            w = 0.16 if i in (0, 4, 9, modules) else 0.07
            self.rect(a, b, t, w, h0, h1, "trim", 0.12, ref)
        for hh in (h0+0.85, h1-0.75):
            self.rect(a, b, 0.5, L-0.25, hh-0.05, hh+0.05, "trim", 0.12, ref)
    def eave_slab(self, cx, cy, sx, sy, h):
        self.box_at((cx, cy), [sx, 0.32, sy], h, "trim")       # aluminum fascia
        self.box_at((cx, cy), [sx-0.55, 0.14, sy-0.55], h+0.2, "trim")

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    # --- two-story north wing: brick body, granite east wrap ---
    for a, bb in [((NX0, NY0), (NX1, NY0)), ((NX1, NY0), (NX1, NY1)),
                  ((NX1, NY1), (NX0, NY1)), ((NX0, NY1), (NX0, NY0))]:
        b.wall(a, bb, H2, "wall", 0.0, 0.0, NREF)
        b.strip(a, bb, H2-0.22, H2, "trim", 0.10, NREF)        # metal coping
    b.box_at(((NX0+NX1)/2, (NY0+NY1)/2), [NX1-NX0-0.4, 0.16, NY1-NY0-0.4], H2+0.02, "trim")
    # granite veneer: east end full + easterly third of south + east part north frame
    b.wall((NX1, NY0), (NX1, NY1), H2, "roof", 0.0, 0.09, NREF)
    b.wall((2.9, NY0), (NX1, NY0), H2, "roof", 0.0, 0.09, NREF)
    b.wall((NX1, NY1), (2.9, NY1), H2, "roof", 0.0, 0.05, NREF)
    # granite panel joints on east end + sign panel + logo plaque
    east_n = ((NX1, NY0), (NX1, NY1))
    for t in (0.33, 0.66):
        b.rect(east_n[0], east_n[1], t, 0.06, 0.1, H2-0.1, "accent", 0.13, NREF)
    for hh in (2.4, 4.8):
        b.rect(east_n[0], east_n[1], 0.5, 8.2, hh, hh+0.06, "accent", 0.13, NREF)
    b.rect(east_n[0], east_n[1], 0.72, 3.1, 5.6, 6.75, "trim", 0.14, NREF)  # 600 N PARK panel
    b.rect(east_n[0], east_n[1], 0.72, 2.8, 5.78, 6.57, "accent", 0.16, NREF)
    # north facade curtain: 3 bays, ceramic-tile piers, granite frame, spandrels
    north = ((NX1, NY1), (NX0, NY1))
    # ensemble spans x 8.6..0.4 on north face (t from east end)
    def nt(x): return (NX1-x)/(NX1-NX0)
    b.rect(north[0], north[1], nt(4.5), 8.7, 0.35, 6.85, "accent", 0.10, NREF)  # granite frame field
    b.rect(north[0], north[1], nt(4.5), 8.35, 0.55, 6.65, "trim", 0.12, NREF)
    pier_xs = [8.35, 5.95, 3.05, 0.65]
    bay_xs = [7.15, 4.5, 1.85]
    for x in pier_xs:  # ceramic tile piers with speckle dots
        b.rect(north[0], north[1], nt(x), 0.85, 0.55, 6.65, "trim", 0.16, NREF)
        for hh in (1.4, 2.6, 4.4, 5.6):
            b.rect(north[0], north[1], nt(x)+0.012, 0.16, hh, hh+0.16, "accent", 0.19, NREF)
    for x in bay_xs:   # window walls each floor + turquoise spandrel
        for h0, h1 in [(0.7, 3.15), (3.95, 6.5)]:
            b.rect(north[0], north[1], nt(x), 1.85, h0, h1, "accent", 0.15, NREF)
            b.rect(north[0], north[1], nt(x), 0.08, h0, h1, "trim", 0.18, NREF)
            b.rect(north[0], north[1], nt(x), 1.85, h0+0.55, h0+0.63, "trim", 0.18, NREF)
        b.rect(north[0], north[1], nt(x), 1.95, 3.25, 3.85, "accent", 0.17, NREF)
    # north-west brick portion: entry door flanked by fixed lights + transom
    b.door(north[0], north[1], nt(-6.8), w=1.15, h0=0.25, h1=2.85, ref=NREF, transom_h=0.6)
    for s in (-1, 1):
        b.window(north[0], north[1], nt(-6.8+s*1.05), 0.8, 0.35, 3.45, ref=NREF)
    b.window(north[0], north[1], nt(-3.4), 1.5, 4.3, 6.3, mullions=1, ref=NREF)
    b.window(north[0], north[1], nt(-6.8), 1.5, 4.3, 6.3, mullions=1, ref=NREF)
    # south face of north wing: screen-block vestibule upper west, windows, entries
    south_n = ((NX0, NY0), (NX1, NY0))
    def st(x): return (x-NX0)/(NX1-NX0)
    b.box_at((-7.6, NY0-0.55), [3.1, 3.3, 1.15], 5.35, "trim")   # screen wall block
    for i in range(5):
        for j in range(4):
            b.rect((-9.05, NY0-1.14), (-6.15, NY0-1.14), 0.12+0.19*i,
                   0.3, 4.15+0.72*j, 4.55+0.72*j, "accent", 0.05, NREF)
    b.door(south_n[0], south_n[1], st(-7.6), w=1.05, h0=3.85, h1=6.15, ref=NREF, transom_h=0.0)
    # exterior stair up to screen vestibule (photo p.6)
    for i in range(9):
        b.box_at((-9.35+0.0, NY0-1.5-i*0.02), [1.15, 0.16, 0.34], 3.75-i*0.42, "trim")
        b.box_at((-8.55, NY0-1.5), [0.07, 0.07, 0.07], 4.55-i*0.42, "accent")
    b.box_at((-8.55, NY0-1.5), [0.07, 3.9, 0.07], 2.9, "accent")
    # three-part window + ensemble below, west portion
    b.window(south_n[0], south_n[1], st(-4.9), 2.3, 4.15, 6.35, mullions=2, ref=NREF)
    b.door(south_n[0], south_n[1], st(-8.6), w=1.15, h0=0.2, h1=2.9, ref=NREF, transom_h=0.55)
    for s in (-1, 1):
        b.window(south_n[0], south_n[1], st(-8.6+s*1.15), 0.75, 0.35, 3.4, ref=NREF)
    b.window(south_n[0], south_n[1], st(-1.5), 1.7, 4.3, 6.3, mullions=1, ref=NREF)
    b.window(south_n[0], south_n[1], st(-1.5), 1.7, 0.8, 2.9, mullions=1, ref=NREF)
    # west end brick: small windows
    west_n = ((NX0, NY1), (NX0, NY0))
    for t in (0.3, 0.7):
        b.window(west_n[0], west_n[1], t, 1.15, 4.3, 6.3, ref=NREF)
        b.window(west_n[0], west_n[1], t, 1.15, 0.8, 2.9, ref=NREF)

    # --- one-story south wing: curtain east+west, brick south end, deep eave ---
    east_s = ((SX1, SY0), (SX1, NY0)); west_s = ((SX0, NY0), (SX0, SY0))
    b.wall(east_s[0], east_s[1], H1, "wall", 0.0, 0.0, SREF)
    b.wall(west_s[0], west_s[1], H1, "wall", 0.0, 0.0, SREF)
    b.wall((SX1, SY0), (SX0, SY0), H1+0.35, "wall", 0.0, 0.0, SREF)  # brick south end above fascia
    b.strip((SX1, SY0), (SX0, SY0), H1+0.12, H1+0.35, "trim", 0.1, SREF)
    b.curtain((SX1, SY0+0.7), (SX1, NY0-0.4), SREF, modules=13)
    b.curtain((SX0, NY0-0.4), (SX0, SY0+0.7), SREF, modules=13)
    # deep eave slabs over both curtain walls + roof
    b.eave_slab(SX1+0.35, (SY0+NY0)/2, 1.15, NY0-SY0+0.7, H1-0.18)
    b.eave_slab(SX0-0.35, (SY0+NY0)/2, 1.15, NY0-SY0+0.7, H1-0.18)
    b.box_at(((SX0+SX1)/2, (SY0+NY0)/2), [SX1-SX0+0.5, 0.2, NY0-SY0+0.5], H1+0.02, "trim")
    # main entry at junction, east facade north end: glass vestibule + plaque
    b.box_at((SX1+0.55, 0.15), [1.15, 3.35, 2.5], 1.68, "accent")
    b.box_at((SX1+0.55, 0.15), [1.35, 0.24, 2.75], 3.48, "trim")
    b.door((SX1+1.14, -0.9), (SX1+1.14, 1.2), 0.5, w=1.15, h0=0.15, h1=2.75,
           ref=SREF, transom_h=0.5)
    b.rect((2.9, NY0), (NX1, NY0), 0.16, 0.42, 1.75, 2.17, "accent", 0.16, NREF)  # logo plaque
    b.rect((2.9, NY0), (NX1, NY0), 0.16, 0.3, 1.83, 2.09, "trim", 0.18, NREF)
    # secondary door north end of west curtain + stair down
    b.door(west_s[0], west_s[1], 0.07, w=1.05, h0=0.2, h1=2.85, ref=SREF, transom_h=0.5)
    b.steps(west_s[0], west_s[1], 0.07, w=1.7, top=0.55, nsteps=3, ref=SREF)
    # rooftop mechanical penthouse hint (photo p.2, behind screen wall)
    b.box_at((-3.5, 6.8), [3.4, 1.05, 2.4], H2+0.55, "trim")
    return b

def main():
    b = build()
    write_model(REF, "Western Life Insurance Company Helena Branch Office", GERS, b,
                [0.74, 0.55, 0.34, 1], [0.58, 0.36, 0.33, 1], [0.22, 0.52, 0.55, 1],
                H1, H2+0.15,
                "Manual model from nomination Section 7 + photos/drawings; one-story eave "
                "4.3m (ML 4.49m), two-story 7.2m photo ratio inferred; T footprint Overture.",
                texture="brick")

if __name__ == "__main__":
    main()
