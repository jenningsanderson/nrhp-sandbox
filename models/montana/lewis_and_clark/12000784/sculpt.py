#!/usr/bin/env python3
"""Bespoke rebuild: Western Life Insurance Helena Branch (12000784),
600 N. Park Ave. Evidence: 1962 Modern, one-and-two-story T footprint,
flat roofs; one-story south wing abuts two-story north wing at centre;
entry east at junction, deep eaves/sloped soffit; curtain wall 3 bays
4-5-4, blue-tint ribbon, turquoise panels above/below; pink granite
veneer easterly third of south facade + east end; north curtain 3 bays,
ceramic-tile piers, turquoise spandrels; screen-block wall upper south.
Frame u east, v north (T footprint axis-aligned)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'f694e3dd-9961-4e0a-b44a-28711f529ed7','version':2,
  'outline':[[-112.040847,46.5937912],[-112.0410976,46.5937892],[-112.0410963,46.5937129],[-112.0410291,46.5937134],[-112.041027,46.5935878],[-112.0408914,46.5935889],[-112.0408936,46.593722],[-112.0408458,46.5937224],[-112.040847,46.5937912]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "12000784", "f694e3dd-9961-4e0a-b44a-28711f529ed7", "Western Life Insurance Company Helena Branch Office"
WALL, ROOF, ACCENT, TEXTURE = [0.72, 0.48, 0.32, 1], [0.64, 0.53, 0.5, 1], [0.25, 0.62, 0.62, 1], "brick"
EAVE, TOTAL = 4.3, 7.2
NOTE = "One-story eave 4.3m (Overture ML 4.49m); two-story 7.2m by photo ratio (inferred). Index total 7.35m."
ANCHOR = (-112.04095275555557, 46.59371322222222)  # verified sculpt origin, county index.yaml anchor

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [8.09, 8.62], [-11.08, 8.399], [-10.98, -0.036], [-5.84, 0.02],
    [-5.679, -13.864], [4.693, -13.743], [4.525, 0.97], [8.182, 1.015],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    return write_model(SPEC, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": 5} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5), 5, build,
                     write_candidate, render)

FR = Frame(0, 0, 0.0)
H1, H2 = 4.3, 7.2

def curtain(B, seg, modules, h0=0.55, h1=3.55):
    """Turquoise panels above/below a ribbon window, segmented modules."""
    n, L = B.outward(seg[0], seg[1])
    for i in range(modules):
        t = (i+0.5)/modules; w = L/modules*0.92
        B.poly(seg[0], seg[1], t, w, [(-.5, h0), (.5, h0), (.5, h0+0.75), (-.5, h0+0.75)], "accent", 0.08)
        B.poly(seg[0], seg[1], t, w, [(-.5, h0+0.85), (.5, h0+0.85), (.5, h1-0.75), (-.5, h1-0.75)], "accent", 0.10)
        B.poly(seg[0], seg[1], t, w, [(-.5, h1-0.65), (.5, h1-0.65), (.5, h1), (-.5, h1)], "accent", 0.08)

def build(stage):
    B = Builder(footprint_pts()); B.c = (-1, 0)
    # stage 1: T massing — two-story north bar + one-story south stem, flat roofs
    FR.walls(B, -11, 8.2, 0, 8.6, H2)
    FR.slab(B, -11.3, 8.5, -0.3, 8.9, H2-0.35, H2, "roof")
    FR.walls(B, -5.7, 4.7, -13.9, 1, H1)
    FR.slab(B, -6.4, 5.4, -14.6, 1.2, H1-0.3, H1+0.18, "trim")  # deep eave slab
    if stage >= 2:
        curtain(B, FR.seg(4.7, -13.9, 4.7, -1.5), 12)           # stem east curtain (4-5-4 rhythm approx)
        curtain(B, FR.seg(-5.7, -1.5, -5.7, -13.9), 12)         # stem west curtain
        # pink granite veneer: easterly third of north-bar south face + east end (roof mat = pink)
        s = FR.seg(1.8, 0, 8.2, 0)
        B.poly(s[0], s[1], 0.5, 6.4, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.07)
        e = FR.seg(8.2, 0, 8.2, 8.6)
        B.poly(e[0], e[1], 0.5, 8.6, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.07)
        # north curtain: 3 bays, ceramic piers, turquoise spandrels, 2 floors
        n = FR.seg(-2, 8.6, 8.2, 8.6)
        curtain(B, n, 9, 0.55, 3.3); curtain(B, n, 9, 3.9, 6.65)
        for i in range(10):
            t = i/9
            B.poly(n[0], n[1], t, 0.42, [(-.5, 0.3), (.5, 0.3), (.5, 6.9), (-.5, 6.9)], "trim", 0.12)
        # entry vestibule east at junction
        FR.slab(B, 4.7, 6.3, -1.6, 1.2, 0, 3.5, "accent")
        FR.slab(B, 4.55, 6.45, -1.75, 1.35, 3.5, 3.85, "trim")
        d = FR.seg(6.3, -1.6, 6.3, 1.2)
        B.door(d[0], d[1], 0.5, 1.8, 0.05, 2.7, double=True, transom=False)
        # south end wall: brick above fascia + logo/sign panels
        se = FR.seg(4.7, -13.9, -5.7, -13.9)
        B.poly(se[0], se[1], 0.5, 5.5, [(-.5, 1.4), (.5, 1.4), (.5, 3.3), (-.5, 3.3)], "trim", 0.08)
    if stage >= 3:
        # concrete screen-block wall, upper south of north bar (west part)
        s = FR.seg(-10.5, 0, -6.2, 0)
        B.poly(s[0], s[1], 0.5, 4.3, [(-.5, 3.9), (.5, 3.9), (.5, 6.8), (-.5, 6.8)], "trim", 0.16)
        for i in range(7):
            B.poly(s[0], s[1], (i+0.5)/7, 0.34, [(-.5, 4.15), (.5, 4.15), (.5, 6.55), (-.5, 6.55)], "accent", 0.19)
        # exterior stair hint, west/south of north bar
        for i in range(6):
            FR.box_at(B, -6.6, -0.9-i*0.42, 1.5, 0.45, 0, 3.6-i*0.55, "trim")
        if stage < 5: FR.slab(B, -6, 2, 2, 6.5, H2, H2+0.85, "wall")  # rooftop penthouse (stage5: removed, wedge read)
        g = FR.seg(1.8, -0.02, 8.2, -0.02)                      # '600 N. PARK' panel (no lettering)
        B.poly(g[0], g[1], 0.5, 4.6, [(-.5, 5.6), (.5, 5.6), (.5, 6.35), (-.5, 6.35)], "trim", 0.11)
    if stage >= 5:  # ROUND 5 sculptor: FLAT roofs + deep eaves/sloped soffits + 4-5-4 + pink-granite wrap
        for i in range(5):                                      # north bar flat deck, subdivided panels
            for j in range(3):
                FR.slab(B, -11+i*3.84, -11+(i+1)*3.84, j*2.87, (j+1)*2.87, H2-0.16, H2+0.14, "roof")
        for i in range(3):                                      # south stem flat deck panels
            for j in range(5):
                FR.slab(B, -5.7+i*3.47, -5.7+(i+1)*3.47, -13.9+j*2.98, -13.9+(j+1)*2.98, H1-0.14, H1+0.16, "trim")
        FR.band(B, -11, 8.2, 0, 8.6, H2-0.42, H2+0.30, "trim", 0.34)   # deep eave fascia N bar
        FR.band(B, -5.7, 4.7, -13.9, 1, H1-0.40, H1+0.34, "trim", 0.42)  # deep eave fascia stem
        FR.quad3(B, [(4.7, -13.9, H1-0.75), (4.7, 1, H1-0.75), (5.35, 1, H1-0.05), (5.35, -13.9, H1-0.05)], "trim")  # sloped soffit E
        FR.quad3(B, [(-5.7, 1, H1-0.75), (-5.7, -13.9, H1-0.75), (-6.35, -13.9, H1-0.05), (-6.35, 1, H1-0.05)], "trim")  # sloped soffit W
        for seg in (FR.seg(4.7, -13.9, 4.7, -1.5), FR.seg(-5.7, -1.5, -5.7, -13.9)):  # 4-5-4 curtain pattern
            curtain(B, seg, 13)
            for t in (4/13, 9/13):                              # group piers between 4|5|4
                B.poly(seg[0], seg[1], t, 0.55, [(-.5, 0.35), (.5, 0.35), (.5, 3.75), (-.5, 3.75)], "trim", 0.16)
            for h in (1.28, 2.78):                              # turquoise spandrel/ribbon separation
                B.poly(seg[0], seg[1], 0.5, 12.0, [(-.5, h), (.5, h), (.5, h+0.16), (-.5, h+0.16)], "trim", 0.14)
        s5 = FR.seg(1.8, -0.05, 8.2, -0.05)                     # pink-granite wrap (roof mat), S+east+return
        B.poly(s5[0], s5[1], 0.5, 6.4, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        e5 = FR.seg(8.25, 0, 8.25, 8.6)
        B.poly(e5[0], e5[1], 0.5, 8.6, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        n5 = FR.seg(8.2, 8.65, 4.5, 8.65)
        B.poly(n5[0], n5[1], 0.5, 3.7, [(-.5, 0), (.5, 0), (.5, H2), (-.5, H2)], "roof", 0.12)
        for h in (1.8, 3.6, 5.4):                               # granite panel joints
            B.poly(s5[0], s5[1], 0.5, 6.4, [(-.5, h), (.5, h), (.5, h+0.12), (-.5, h+0.12)], "trim", 0.15)
    return B

if __name__ == '__main__':
    main()
