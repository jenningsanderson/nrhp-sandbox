#!/usr/bin/env python3
"""Bespoke rebuild: F.M. Mack General Store (100006367), 210 Main St.,
Augusta. NPS PDFs are not-digitized placeholders — evidence is Historic
Montana text ('frame building with paired bracketed cornice') + modern/
historic photographs (per index). White clapboard false-front store,
paired-bracket cornice, tall sign band (lettering not modelled),
clerestory band, storefront 4+4 panes flanking recessed double door,
panelled bulkheads, side walls stepping down to lower rear wing.
FOOTPRINT: merged ML blob; rooted on SE front edge. Frame u NE, v NW."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'d8fb204a-ac16-43aa-a02f-2e78441ed19c','version':4,
  'outline':[[-112.3925741,47.4922516],[-112.3925431,47.4922841],[-112.3924806,47.4922569],[-112.3924016,47.4923395],[-112.3926374,47.4924423],[-112.392679,47.4923988],[-112.3927263,47.4924195],[-112.3927948,47.4923479],[-112.3925741,47.4922516]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100006367", "d8fb204a-ac16-43aa-a02f-2e78441ed19c", "F.M. Mack General Store"
WALL, ROOF, ACCENT, TEXTURE = [0.93, 0.91, 0.86, 1], [0.4, 0.38, 0.36, 1], [0.18, 0.22, 0.26, 1], "clapboard"
EAVE, TOTAL = 5.36, 6.4
NOTE = "Parapet 6.4m by photo proportion; Overture 5.36m treated as side eave, manifest total 8.56m rejected."
ANCHOR = (-112.39260122222223, 47.49233246666667)  # verified sculpt origin, county index.yaml anchor

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [2.04, -8.939], [4.372, -5.346], [9.073, -8.353], [15.015, 0.777],
    [-2.721, 12.141], [-5.85, 7.332], [-9.408, 9.621], [-14.56, 1.706],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
PANEL = [False, 1.6]
install_panelization(Builder, PANEL)
def write_candidate(B, slug, stage=3):
    spec = ModelSpec(REF, NAME, GERS, WALL, ROOF, [0.52, 0.30, 0.22, 1], TEXTURE,
                     EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)') if stage >= 7 else SPEC
    return write_model(spec, B.g, HERE, slug, stage=stage,
                       texture_from_stage=6, wall_color_from_stage=6,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": stage} if stage >= 6 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (6, 7, 8), 8, build,
                     write_candidate, render, panel=PANEL, panel_stage=7, argv_stages=True)

FR = Frame(11.74, -5.04, 57.0, panel=PANEL)  # eu NE along front, ev NW inward
PARAPET = 6.4

def build7(B, stage=7):
    # ROUND 7 REBUILD on footprint DECOMPOSITION (judge: false-front does
    # not dominate, shed roof overwhelms, brackets black fragments,
    # clerestory/storefront barely legible, rear wing blank, merged blob).
    # Footprint polygon in frame uv is an orthogonal stepped L, not a blob:
    #   front strip  u-4.25..6.65 x v0.42..6.01
    #   mid block    u-8.60..6.60 x v6.01..21.49
    #   rear strip   u-8.67..0.80 x v21.49..25.73
    # Decomposition (labelled inference): main store = front+mid east part
    # (u-4.25..6.65, v0.42..21.49, parapet front, low roof behind);
    # lower west/rear wing = u-8.67..-4.25 v6.01..21.49 + rear strip.
    # No runner-up footprint exists in the review queue (single candidate,
    # score 100, runner-up 53.9, ML-only source): rematch has nowhere to go,
    # so the polygon itself is decomposed. Glass=roof mat, accent=brick.
    # --- main store walls (stepped sides) + west/rear wing walls
    FR.walls(B, -4.25, 6.65, 0.42, 21.49, 5.55)                  # main block
    FR.walls(B, -8.67, -4.25, 6.01, 25.73, 4.35)                 # west/rear wing, lower
    FR.walls(B, -4.25, 0.80, 21.49, 25.73, 4.35)                 # rear strip east part
    # --- false-front parapet: tall, dominant, seated panels + coping
    for i in range(6):
        a, b = FR.seg(-4.25+i*10.9/6, 0.30, -4.25+(i+1)*10.9/6, 0.30)
        B.wall(a, b, PARAPET, "wall", 0, 0)
    FR.slab(B, -4.45, 6.85, 0.18, 0.85, 5.85, PARAPET, "wall")   # parapet back mass
    FR.slab(B, -4.70, 7.10, -0.05, 0.55, PARAPET-0.14, PARAPET+0.14, "trim")  # cornice cap
    FR.slab(B, -4.45, 6.85, 0.02, 0.30, 5.48, 6.26, "trim")      # frieze plate
    for i in range(9):                                           # paired brackets, cream, seated
        u = -3.55 + i*1.20
        for du in (-0.19, 0.19):
            FR.box_at(B, u+du, 0.02, 0.22, 0.62, 5.56, 6.26, "trim")
            FR.box_at(B, u+du, -0.10, 0.30, 0.34, 6.02, 6.30, "trim")
    for u in (-4.15, 6.55):                                      # corner pilasters
        FR.box_at(B, u, 0.22, 0.46, 0.34, 0, PARAPET-0.14, "trim")
    # --- low/flat roof BEHIND parapet, segmented strips + seams (not shed wedge)
    for i in range(8):
        v0 = 0.85+i*20.64/8; v1 = 0.85+(i+1)*20.64/8
        FR.shed(B, -4.25, 6.65, v0, v1, 5.82-(v0-0.85)*0.045, 5.82-(v1-0.85)*0.045, over=0.03)
        FR.quad3(B, [(-4.25, v0, 5.86-(v0-0.85)*0.045), (6.65, v0, 5.86-(v0-0.85)*0.045),
                     (6.65, v0+0.16, 5.85-(v0-0.85)*0.045), (-4.25, v0+0.16, 5.85-(v0-0.85)*0.045)], "trim")
    for i in range(6):                                           # wing roof, lower, segmented
        v0 = 6.01+i*19.72/6; v1 = 6.01+(i+1)*19.72/6
        FR.shed(B, -8.67, -4.05, v0, v1, 4.62-(v0-6.01)*0.03, 4.62-(v1-6.01)*0.03, over=0.03)
    FR.shed(B, -4.25, 0.80, 21.49, 25.73, 4.30, 4.05, over=0.03) # rear strip roof
    FR.slab(B, -8.85, -4.05, 5.85, 6.25, 4.30, 4.78, "trim")     # wing junction/eave band
    FR.band(B, -8.67, -4.25, 6.01, 25.73, 4.02, 4.38, "trim", 0.09)
    # stepped side-wall caps (main east side steps down to rear)
    for v0, v1, h in [(0.42, 7, 5.95), (7, 14, 5.62), (14, 21.49, 5.28)]:
        FR.box_at(B, 6.72, (v0+v1)/2, 0.30, v1-v0, h-0.16, h+0.06, "trim")
    # --- storefront: sign band, clerestory, 4+4 panes, recessed door
    s = FR.seg(-4.25, 0.28, 6.65, 0.28)
    B.poly(s[0], s[1], 0.5, 10.3, [(-.5, 4.38), (.5, 4.38), (.5, 5.48), (-.5, 5.48)], "accent", 0.05)
    B.poly(s[0], s[1], 0.5, 9.9, [(-.5, 4.52), (.5, 4.52), (.5, 5.34), (-.5, 5.34)], "trim", 0.09)
    for t in (0.13, 0.26, 0.39, 0.61, 0.74, 0.87):              # clerestory small panes
        B.rect(s[0], s[1], t, 1.05, 3.72, 4.34, mat="roof", mullions=2)
    FR.slab(B, -4.35, 6.75, 0.02, 0.30, 3.50, 3.74, "trim")      # storefront head band
    for t in (0.10, 0.23, 0.36, 0.64, 0.77, 0.90):              # storefront panes 4+4
        B.rect(s[0], s[1], t, 1.28, 0.85, 3.46, mat="roof", mullions=2)
    for t in (0.23, 0.77):                                       # panelled bulkheads
        B.poly(s[0], s[1], t, 3.9, [(-.5, 0.04), (.5, 0.04), (.5, 0.82), (-.5, 0.82)], "trim", 0.08)
        B.poly(s[0], s[1], t, 3.5, [(-.5, 0.16), (.5, 0.16), (.5, 0.70), (-.5, 0.70)], "wall", 0.11)
    # recessed central double door: inset vestibule cheeks + glazed doors
    FR.slab(B, 0.55, 0.80, -0.55, 0.30, 0, 3.30, "wall")
    FR.slab(B, 2.15, 2.40, -0.55, 0.30, 0, 3.30, "wall")
    FR.slab(B, 0.45, 2.50, -0.62, -0.38, 3.18, 3.50, "trim")     # entry head
    d = FR.seg(0.80, -0.42, 2.15, -0.42)
    B.door(d[0], d[1], 0.5, 1.30, 0.05, 2.95, double=True)
    B.rect(d[0], d[1], 0.5, 1.18, 0.10, 2.90, mat="roof", trim=False, mullions=2)  # glazed doors dark (accent=brick)
    FR.slab(B, 0.35, 2.60, -0.95, -0.40, 0, 0.18, "trim")        # entry step
    FR.box_at(B, 6.85, -0.30, 0.14, 1.25, 3.85, 5.15, "trim")    # blade sign (blank)
    # --- side/rear fenestration (rear wing no longer blank)
    ne = FR.seg(6.65, 0.42, 6.65, 21.49)
    for t in (0.18, 0.42, 0.66, 0.88):
        B.rect(ne[0], ne[1], t, 1.05, 1.35, 3.10, mat="roof", mullions=2)
    sw = FR.seg(-8.67, 25.73, -8.67, 6.01)
    for t in (0.18, 0.42, 0.66):
        B.rect(sw[0], sw[1], t, 1.05, 1.25, 2.95, mat="roof", mullions=2)
    B.door(sw[0], sw[1], 0.88, 1.05, 0.05, 2.45, transom=False)
    rear = FR.seg(0.80, 25.73, -8.67, 25.73)
    for t in (0.25, 0.55, 0.82):
        B.rect(rear[0], rear[1], t, 1.10, 1.20, 2.90, mat="roof", mullions=2)
    notch = FR.seg(6.65, 21.49, 0.80, 21.49)
    B.door(notch[0], notch[1], 0.30, 1.15, 0.05, 2.55, transom=False)
    B.rect(notch[0], notch[1], 0.70, 1.15, 1.30, 3.0, mat="roof", mullions=2)
    FR.chimney(B, -6.4, 22.5, 3.6, 5.85, 0.90, "accent")         # rear-wing brick chimney
    FR.band(B, -4.25, 6.65, 0.42, 21.49, 0, 0.45, "accent", 0.08)  # foundation
    if stage >= 8:  # ROUND 8 (judge r7: flat grey roof overwhelms false
        # front, side walls blank paneling, sign band blank)
        # Roof re-clad pale: segmented trim/wall deck panels + accent seams
        # over the grey plane (glass keeps roof mat, so no material swap).
        for i in range(8):
            v0 = 0.85+i*20.64/8; v1 = 0.85+(i+1)*20.64/8
            h0 = 6.02-(v0-0.85)*0.045; h1 = 6.02-(v1-0.85)*0.045
            FR.quad3(B, [(-4.30, v0, h0), (6.70, v0, h0),
                         (6.70, v1, h1), (-4.30, v1, h1)],
                     "trim")
            FR.quad3(B, [(-4.30, v0, h0+0.03), (6.70, v0, h0+0.03),
                         (6.70, v0+0.18, h0+0.02), (-4.30, v0+0.18, h0+0.02)], "accent")
        for u in (-1.6, 1.2, 4.0):  # standing seams down the deck
            FR.quad3(B, [(u-0.07, 0.9, 6.06), (u+0.07, 0.9, 6.06),
                         (u+0.07, 21.4, 5.14), (u-0.07, 21.4, 5.14)], "accent")
        for i in range(6):  # wing roof, same pale re-clad, lower
            v0 = 6.01+i*19.72/6; v1 = 6.01+(i+1)*19.72/6
            h0 = 4.82-(v0-6.01)*0.03; h1 = 4.82-(v1-6.01)*0.03
            FR.quad3(B, [(-8.72, v0, h0), (-4.0, v0, h0),
                         (-4.0, v1, h1), (-8.72, v1, h1)],
                     "trim")
        # False front dominance: deeper cornice, bracket row enlarged,
        # parapet panel divisions + sign band panelled (lettering still
        # not fabricated — raised panels/rules only).
        FR.slab(B, -4.85, 7.25, -0.28, 0.55, PARAPET-0.10, PARAPET+0.26, "trim")
        FR.slab(B, -4.60, 7.00, -0.12, 0.34, 5.42, 5.62, "accent")
        for i in range(9):
            u = -3.55 + i*1.20
            for du in (-0.21, 0.21):
                FR.box_at(B, u+du, -0.14, 0.28, 0.70, 5.50, 6.34, "trim")
        s8 = FR.seg(-4.25, 0.16, 6.65, 0.16)
        for t in (0.08, 0.25, 0.42, 0.58, 0.75, 0.92):  # parapet panels
            B.poly(s8[0], s8[1], t, 1.55, [(-.5, 5.62), (.5, 5.62), (.5, 6.30), (-.5, 6.30)], "wall", 0.10)
        for t in (0.20, 0.50, 0.80):  # sign-band raised panels + rules
            B.poly(s8[0], s8[1], t, 3.05, [(-.5, 4.56), (.5, 4.56), (.5, 5.30), (-.5, 5.30)], "wall", 0.13)
            B.poly(s8[0], s8[1], t, 2.75, [(-.5, 4.70), (.5, 4.70), (.5, 4.80), (-.5, 4.80)], "accent", 0.16)
            B.poly(s8[0], s8[1], t, 2.75, [(-.5, 5.06), (.5, 5.06), (.5, 5.16), (-.5, 5.16)], "accent", 0.16)
        # Side walls: clapboard courses + sash-cross windows + corner boards
        def sash(seg_, t, w, h0, h1):
            B.rect(seg_[0], seg_[1], t, w, h0, h1, mat="roof", trim=False)
            B.poly(seg_[0], seg_[1], t, 0.09, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.14)
            B.poly(seg_[0], seg_[1], t, w, [(-.5, (h0+h1)/2-0.05), (.5, (h0+h1)/2-0.05),
                                            (.5, (h0+h1)/2+0.05), (-.5, (h0+h1)/2+0.05)], "trim", 0.14)
            B.poly(seg_[0], seg_[1], t, w+0.24, [(-.5, h1), (.5, h1), (.5, h1+0.16), (-.5, h1+0.16)], "trim", 0.12)
        ne8 = FR.seg(6.72, 0.42, 6.72, 21.49)
        sw8 = FR.seg(-8.74, 25.73, -8.74, 6.01)
        for seg_, ts, hh in [(ne8, (0.10, 0.30, 0.54, 0.78, 0.94), 5.3),
                             (sw8, (0.12, 0.36, 0.60, 0.80), 4.2)]:
            for t in ts: sash(seg_, t, 1.15, 1.30, 3.20)
            for h in [0.75+k*0.62 for k in range(7) if 0.75+k*0.62 < hh]:
                B.poly(seg_[0], seg_[1], 0.5, 21.0 if seg_ is ne8 else 19.4,
                       [(-.5, h), (.5, h), (.5, h+0.07), (-.5, h+0.07)], "trim", 0.06)
        rear8 = FR.seg(0.80, 25.80, -8.67, 25.80)
        for t in (0.25, 0.55, 0.82): sash(rear8, t, 1.15, 1.20, 2.95)
        for (cu, cv) in ((6.65, 0.42), (6.65, 21.49), (-8.67, 6.01), (-8.67, 25.73)):
            FR.box_at(B, cu, cv, 0.40, 0.40, 0, 4.35, "trim")
        FR.band(B, -8.67, -4.25, 6.01, 25.73, 0, 0.45, "accent", 0.10)
    return B

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(1.2, 10)
    if stage >= 7:
        return build7(B, stage)
    # stage 1: false-front main block, stepped sides, shed roof, rear wing
    if stage>=6:  # ROUND 6: parapet/false-front as 6 seated panels, not one wedge plane
        for i in range(6):
            a,b=FR.seg(-5.5+i*11/6,0,-5.5+(i+1)*11/6,0); B.wall(a,b,PARAPET,"wall",0,0)
    else:
        f = FR.seg(-5.5, 0, 5.5, 0); B.wall(f[0], f[1], PARAPET, "wall", 0, 0)
    for sgn in (1, -1):
        for v0, v1, h in [(0, 5, 6.15), (5, 10, 5.55), (10, 14, 4.95)]:
            a, b = FR.seg(sgn*5.5, v0, sgn*5.5, v1)
            if sgn < 0: a, b = b, a
            B.wall(a, b, h, "wall", 0, 0)
    r = FR.seg(5.5, 14, -5.5, 14); B.wall(r[0], r[1], 4.95, "wall", 0, 0)
    if stage>=6:  # low/flat segmented roof BEHIND parapet (front edge 5.95 < parapet 6.4)
        for i in range(7):
            v0=0.6+i*13.4/7; v1=0.6+(i+1)*13.4/7
            FR.shed(B,-5.5,5.5,v0,v1,5.95-(v0-0.6)*0.078,5.95-(v1-0.6)*0.078,over=0.02)
        FR.slab(B,-5.5,5.5,0.0,0.65,5.95,PARAPET,"wall")       # parapet back/coping mass
    else:
        FR.shed(B, -5.5, 5.5, 0.3, 14, 6.15, 4.95)
    FR.walls(B, -3.5, 3.5, 14, 20, 3.6)                        # rear wing
    if stage>=6:
        for i in range(4):
            v0=14+i*1.55; FR.shed(B,-3.5,3.5,v0,v0+1.55,4.25-i*0.16,4.09-i*0.16,over=0.05)
    else:
        FR.shed(B, -3.5, 3.5, 14, 20.2, 4.3, 3.6)
    if stage >= 2:
        s = FR.seg(-5.5, 0, 5.5, 0)
        B.poly(s[0], s[1], 0.5, 9.6, [(-.5, 4.55), (.5, 4.55), (.5, 5.75), (-.5, 5.75)], "trim", 0.07)  # sign band (blank)
        for t in (0.14, 0.27, 0.40, 0.60, 0.73, 0.86):         # clerestory panes
            B.rect(s[0], s[1], t, 0.95, 3.75, 4.35, trim=False)
        for t in (0.11, 0.24, 0.37, 0.63, 0.76, 0.89):         # storefront panes 4+4 (outer pair merged visually)
            B.rect(s[0], s[1], t, 1.15, 0.85, 3.45, trim=False)
        B.door(s[0], s[1], 0.5, 1.7, 0.05, 3.1, double=True)   # recessed double door + transom
        for t in (0.24, 0.76):                                 # panelled bulkheads
            B.poly(s[0], s[1], t, 3.6, [(-.5, 0.05), (.5, 0.05), (.5, 0.8), (-.5, 0.8)], "trim", 0.06)
        ne = FR.seg(5.5, 0, 5.5, 14)
        B.rect(ne[0], ne[1], 0.45, 0.9, 1.4, 2.9); B.rect(ne[0], ne[1], 0.75, 0.9, 1.4, 2.9)
        sw = FR.seg(-5.5, 14, -5.5, 0)
        B.door(sw[0], sw[1], 0.82, 0.95, 0.05, 2.35, transom=False)
        B.rect(sw[0], sw[1], 0.55, 0.9, 1.4, 2.9)
        FR.chimney(B, 1.8, 17.5, 3.4, 5.3, 0.65, "accent")     # rear-wing brick chimney
    if stage >= 3:
        FR.slab(B, -5.85, 5.85, -0.35, 0.15, PARAPET-0.18, PARAPET+0.05, "trim")  # cornice cap
        for i in range(9):                                     # paired brackets
            u = -4.8 + i*1.2
            FR.box_at(B, u-0.16, -0.12, 0.16, 0.34, PARAPET-0.72, PARAPET-0.18, "trim")
            FR.box_at(B, u+0.16, -0.12, 0.16, 0.34, PARAPET-0.72, PARAPET-0.18, "trim")
        FR.box_at(B, 5.55, -0.45, 0.12, 1.1, 3.9, 5.1, "trim")   # hanging blade sign (blank)
    if stage>=6:  # ROUND 6 judge largest fix, seated on facade
        FR.slab(B,-5.95,5.95,-0.55,0.12,PARAPET-0.16,PARAPET+0.10,"trim")  # deep cornice cap
        FR.slab(B,-5.7,5.7,-0.20,0.02,5.52,6.24,"trim")       # frieze/back plate brackets seat on
        for i in range(9):                                     # paired brackets, protruding, seated
            u=-4.8+i*1.2
            for du in (-0.18,0.18):
                FR.box_at(B,u+du,-0.30,0.20,0.55,5.58,6.24,"accent")
                FR.box_at(B,u+du,-0.42,0.24,0.30,6.02,6.28,"trim")
        s=FR.seg(-5.5,0,5.5,0)
        B.poly(s[0],s[1],0.5,10.2,[(-.5,4.42),(.5,4.42),(.5,5.88),(-.5,5.88)],"accent",0.045)  # sign-band border
        B.poly(s[0],s[1],0.5,9.8,[(-.5,4.55),(.5,4.55),(.5,5.75),(-.5,5.75)],"trim",0.075)
        for t in (0.14,0.27,0.40,0.60,0.73,0.86): B.rect(s[0],s[1],t,1.0,3.70,4.38)   # clerestory, framed
        for t in (0.11,0.24,0.37,0.63,0.76,0.89): B.rect(s[0],s[1],t,1.22,0.82,3.48)  # storefront 4+4 framed
        B.door(s[0],s[1],0.5,1.85,0.05,3.15,double=True)
        for t in (0.24,0.76): B.poly(s[0],s[1],t,3.7,[(-.5,0.02),(.5,0.02),(.5,0.80),(-.5,0.80)],"accent",0.09)  # bulkheads
        for u in (-5.45,5.45): FR.box_at(B,u,-0.10,0.42,0.30,0,PARAPET-0.16,"trim")  # corner pilasters
        FR.slab(B,-5.6,5.6,-0.28,0.02,3.48,3.68,"trim")       # storefront head band
        # main/rear-wing separation within merged footprint: junction notch band + wing trim
        FR.slab(B,-3.75,3.75,13.82,14.18,3.55,4.42,"accent")
        FR.band(B,-3.5,3.5,14,20,3.28,3.62,"trim",0.09)
        FR.chimney(B,1.8,17.5,3.4,5.55,0.85,"accent")
        for sgn in (1,-1):  # stepped side-wall caps read as steps, not wedge
            for v0,v1,h in [(0,5,6.15),(5,10,5.55),(10,14,4.95)]:
                FR.box_at(B,sgn*5.55,(v0+v1)/2,0.28,v1-v0,h-0.14,h+0.04,"trim")
    return B

if __name__ == '__main__':
    main()
