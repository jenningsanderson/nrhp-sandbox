#!/usr/bin/env python3
"""MANUAL bespoke model: Stedman Foundry and Machine Company (96000370),
2650 Euclid Ave., Helena. Read Section 7 + continuation pp.1-3 from
cache .cache-nrhp-text/96000370.txt and viewed Photos PDF all 32 pp.
(p.5 from south, p.7 from west, p.9 machine shop south, p.11 north,
p.13 W wall, p.15 E wall, p.17 N/W walls, p.19 foundry east,
p.23 foundry west, p.25/27/29 pattern house zoomed).
FOOTPRINT MISMATCH (flagged): nomination = THREE parallel stone
buildings (machine shop, foundry/molding, 3-story pattern house)
separated by narrow alleys, joined later by concrete link additions.
Matched Overture/OSM polygon (Montana Wild Education Center) is
42 x 19 m in its local frame (long axis 21.6 deg N of E) -- too narrow
across to contain all three at their photo widths. Model sculpts the
two mill buildings that fill the footprint (machine shop south,
foundry north, concrete link between) at photo proportions and flags
the pattern house as outside this footprint; which two buildings the
polygon covers is inference from the 19 m width + south shed.
Both: thick random-pattern rough quarried limestone walls, stone
foundation, low-pitched central gable over tall hoisting bay,
full-length lower shed appendage(s) (machine: south only, 11 large
openings alternating stone piers, centre entrance under projecting
gable on knee braces, clerestory above shed boarded; foundry: sheds
north+south), corrugated steel roofing, open box cornices/projecting
rafters, tall divided-light windows in multiples of 9-light units,
heavy timber lintels, star-shaped tie-rod fittings (machine west),
loading doors east+west ends (roll-up replacements), some openings
cemented/boarded, red brick chimney remnant foundry east.
Heights: Overture ML 6.18 m; central eave 5.2 m / ridge 7.0 m, shed
eave 3.4 m from photo proportions (labeled inference).
Built in local (u=along complex, v=across, +v north) then rotated
21.6 deg into footprint frame. No photo textures.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_common import Builder, footprint, P
from manual_lib import write_model

REF, GERS = "96000370", "d0c074b4-41f7-437e-a5ed-36a3afe3ef90"
EAVE, RIDGE, SHED = 5.2, 7.0, 3.4
THETA = math.radians(21.6)
U0, U1 = -20.0, 19.5

class B(Builder):
    def roof_quad(self, p1, p2, p3, p4, mat="roof"):
        self.g.quad(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]), P(p3[:2], p3[2]), P(p4[:2], p4[2]), u=8, v=2)
    def mill(self, vc0, vc1, sheds, name):
        """Central gabled bay vc0..vc1 + shed appendages [(vs0,vs1),...]."""
        ref = (0.0, (vc0 + vc1) / 2)
        # central bay long walls (clerestory band above sheds)
        for v in (vc0, vc1):
            self.wall((U0, v), (U1, v), EAVE, "wall", 0.0, 0.0, ref)
            self.strip((U0, v), (U1, v), EAVE - 0.28, EAVE, "trim", 0.14, ref)  # box cornice
        # gable end walls west/east (stone, to ridge)
        for u in (U0, U1):
            self.wall((u, vc0), (u, vc1), EAVE, "wall", 0.0, 0.0, ref)
            self.g.triangle("wall", P([u, vc0], EAVE), P([u, vc1], EAVE), P([u, (vc0 + vc1) / 2], RIDGE))
        # central low-pitched gable roof, corrugated steel
        vm = (vc0 + vc1) / 2
        self.roof_quad((U0 - 0.3, vc0 - 0.35, EAVE), (U1 + 0.3, vc0 - 0.35, EAVE), (U1 + 0.3, vm, RIDGE), (U0 - 0.3, vm, RIDGE))
        self.roof_quad((U1 + 0.3, vm, RIDGE), (U0 - 0.3, vm, RIDGE), (U0 - 0.3, vc1 + 0.35, EAVE), (U1 + 0.3, vc1 + 0.35, EAVE))
        # sheds
        for vs0, vs1 in sheds:
            outer = vs0 if vs1 <= vc0 else vs1
            inner = vs1 if vs1 <= vc0 else vs0
            self.wall((U0, outer), (U1, outer), SHED, "wall", 0.0, 0.0, ref)
            for u in (U0, U1):
                self.wall((u, vs0), (u, vs1), SHED, "wall", 0.0, 0.0, ref)
                # shed end slope triangle
                self.g.triangle("wall", P([u, outer], SHED), P([u, inner], SHED), P([u, inner], 4.55))
            self.roof_quad((U0 - 0.25, outer - (0.3 if outer < inner else -0.3), SHED),
                           (U1 + 0.25, outer - (0.3 if outer < inner else -0.3), SHED),
                           (U1 + 0.25, inner, 4.55), (U0 - 0.25, inner, 4.55))
            self.strip((U0, outer), (U1, outer), SHED - 0.22, SHED, "trim", 0.12, ref)
        return ref
    def tall_win(self, a, b, t, w, h0, h1, ref, cemented=False):
        if cemented:
            self.rect(a, b, t, w, h0, h1, "trim", 0.06, ref)
            return
        self.window(a, b, t, w, h0, h1, mullions=2, transom=True, ref=ref)
    def loading(self, a, b, t, w, h1, ref):
        self.rect(a, b, t, w + 0.2, 0.0, h1 + 0.15, "trim", 0.05, ref)
        self.rect(a, b, t, w, 0.05, h1, "accent", 0.07, ref)
        for i in range(4):
            self.rect(a, b, t, w, 0.7 + i * (h1 - 0.8) / 4, 0.78 + i * (h1 - 0.8) / 4, "trim", 0.09, ref)

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    # machine shop south: central v[-6,-0.5], south shed v[-9.3,-6]
    ref_m = b.mill(-6.0, -0.5, [(-9.3, -6.0)], "machine")
    # foundry north: central v[2.5,7], sheds both sides
    ref_f = b.mill(2.5, 7.0, [(0.5, 2.5), (7.0, 9.7)], "foundry")
    # concrete link addition between (text: joining walls, storage/garage)
    b.box_at((2.0, 0.0), [16.0, 3.1, 1.05], 1.55, "trim")
    # machine south shed: 11 openings alternating piers, centre entrance (p.9)
    south = ((U0, -9.3), (U1, -9.3))
    for i in range(11):
        t = (i + 0.5) / 11
        if i == 5:
            b.door(south[0], south[1], t, w=1.15, h0=0.1, h1=2.75, ref=ref_m, transom_h=0.45)
            # projecting entrance gable on knee braces
            x = U0 + t * (U1 - U0)
            b.roof_quad((x - 1.15, -10.65, 3.2), (x + 1.15, -10.65, 3.2), (x, -9.25, 4.2), (x, -9.25, 4.2))
            b.roof_quad((x - 1.15, -10.65, 3.2), (x, -10.65, 4.2), (x, -9.25, 4.2), (x - 1.15, -9.25, 3.25))
            b.roof_quad((x, -10.65, 4.2), (x + 1.15, -10.65, 3.2), (x + 1.15, -9.25, 3.25), (x, -9.25, 4.2))
            for dx in (-0.95, 0.95):
                b.box_at((x + dx, -9.85), [0.14, 1.15, 0.14], 2.65, "accent")
        else:
            b.tall_win(south[0], south[1], t, 1.85, 0.75, 3.05, ref_m, cemented=(i in (3, 8, 10)))
    # clerestory boarded band above machine shed
    b.strip((U0, -6.0), (U1, -6.0), 4.55, 5.05, "roof", 0.06, ref_m)
    # foundry north shed: tall windows shorter/wider/lower, lower infilled (text)
    north = ((U0, 9.7), (U1, 9.7))
    for i in range(9):
        t = (i + 0.5) / 9
        b.tall_win(north[0], north[1], t, 2.1, 1.15, 3.05, ref_f, cemented=(i in (1, 6)))
        b.rect(north[0], north[1], t, 2.1, 0.35, 1.1, "trim", 0.06, ref_f)
    # west ends: machine loading + tall window + star tie rods; foundry 4 openings, upper cemented (p.13/23)
    mw = ((U0, -9.3), (U0, -0.5))
    b.loading(mw[0], mw[1], 0.62, 3.2, 3.6, ref_m)
    b.tall_win(mw[0], mw[1], 0.88, 1.7, 0.8, 3.4, ref_m)
    b.tall_win(mw[0], mw[1], 0.18, 1.6, 0.8, 2.9, ref_m, cemented=True)
    for t in (0.3, 0.5, 0.75):
        b.disc(mw[0], mw[1], t, 0.42, 4.35, "accent", 0.1, ref=ref_m, seg=8)
    fw = ((U0, 0.5), (U0, 9.7))
    for i, t in enumerate((0.16, 0.4, 0.64, 0.87)):
        b.tall_win(fw[0], fw[1], t, 1.85, 0.55, 3.15, ref_f, cemented=False)
    for v in (3.15, 4.35, 5.55, 6.55):  # cemented upper windows, central gable only (p.23)
        b.rect(fw[0], fw[1], (v - 0.5) / 9.2, 0.85, 4.15, 5.35, "trim", 0.06, ref_f)
    # east ends: machine 3 doors; foundry 2 openings + brick chimney remnant
    me = ((U1, -9.3), (U1, -0.5))
    b.loading(me[0], me[1], 0.55, 3.4, 3.7, ref_m)
    b.door(me[0], me[1], 0.85, w=1.05, h0=0.1, h1=2.9, ref=ref_m, transom_h=0.7)
    b.rect(me[0], me[1], 0.25, 1.1, 0.1, 2.9, "trim", 0.06, ref_m)  # cemented doorway
    fe = ((U1, 0.5), (U1, 9.7))
    b.loading(fe[0], fe[1], 0.62, 3.2, 3.6, ref_f)
    b.door(fe[0], fe[1], 0.32, w=1.1, h0=0.1, h1=2.8, ref=ref_f)
    b.box_at((U1 + 0.25, 1.6), [0.65, 4.6, 0.9], 2.3, "accent")  # brick chimney remnant
    # rotate local frame into footprint frame
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in b.g.materials.values():
        for key in ("positions", "normals"):
            arr = bucket[key]
            for i in range(0, len(arr), 3):
                x, z = arr[i], arr[i + 2]
                arr[i] = x * c + z * s
                arr[i + 2] = -x * s + z * c
    return b

def main():
    b = build()
    write_model(REF, "Stedman Foundry and Machine Company", GERS, b,
                [0.62, 0.56, 0.47, 1], [0.48, 0.45, 0.42, 1], [0.20, 0.19, 0.18, 1],
                EAVE, RIDGE,
                "Manual model from nomination Section 7 + photos; footprint 42x19m holds machine shop+foundry only, "
                "pattern house outside footprint (mismatch flagged), ridge 7.0m inferred, ML height 6.18m.",
                texture="stone")

if __name__ == "__main__":
    main()
