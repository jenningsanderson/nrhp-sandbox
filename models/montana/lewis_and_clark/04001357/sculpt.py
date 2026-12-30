#!/usr/bin/env python3
"""Bespoke rebuild: Montana Veterans and Pioneers Memorial Building
(04001357), 225 North Roberts, Helena. Evidence: large flat-roofed
L-shaped asymmetrical reinforced concrete, Indiana limestone; north wing
three stories + daylight basement, south museum single story; 1970
one-story infill between wings, 1986 east addition; west entrance with
mahogany Minnesota granite surround, bronze doors, full-height recessed
curtain wall, golden insulating glass; flat canopy on square pillars;
blank museum limestone vs ribbon-window research wing. Frame u east,
v north (footprint near axis-aligned)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'cf64e3ac-61df-42cb-9741-3480563edaff','version':2,
  'outline':[[-112.0160675,46.5866278],[-112.0161763,46.5866262],[-112.0161717,46.5864615],[-112.0161875,46.5864614],[-112.0161864,46.5864373],[-112.0161858,46.5864341],[-112.0161847,46.5863964],[-112.0161968,46.5863945],[-112.0161918,46.5863084],[-112.0161506,46.5863065],[-112.0161423,46.5860537],[-112.0159746,46.5860558],[-112.0159736,46.5861113],[-112.0154963,46.586119],[-112.0154957,46.5861795],[-112.0154998,46.5863927],[-112.0154846,46.5863934],[-112.0154838,46.5864144],[-112.0154869,46.5865397],[-112.0154885,46.5866475],[-112.0157423,46.5866444],[-112.0157423,46.5866324],[-112.0160675,46.5866278]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "04001357", "cf64e3ac-61df-42cb-9741-3480563edaff", "Montana Veterans and Pioneers Memorial Building"
WALL, ROOF, ACCENT, TEXTURE = [0.82, 0.78, 0.7, 1], [0.45, 0.44, 0.42, 1], [0.55, 0.38, 0.18, 1], "ashlar"
EAVE, TOTAL = 11.4, 13.15
NOTE = "North wing 11.4m (3 stories + daylight basement, photo proportion); museum 6.4m; Overture 6.93m is museum/main-block only. Total 13.15m incl. penthouse (index)."
ANCHOR = (-112.01590336086956, 46.586402856521744)  # verified sculpt origin, county index.yaml anchor

PANEL = [False, 2.6]  # stage 6: panelize large planes (<=2.6 m panels). The
# painter renderer (and any centroid-sorted viewer) mis-sorts single-quad
# walls/roofs, drawing diagonal wedges over openings; panels also read as
# bay rhythm / stone coursing / panel joints in the render.
install_panelization(Builder, PANEL)

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [-12.558, 24.865], [-20.881, 24.688], [-20.529, 6.482], [-21.738, 6.471],
    [-21.654, 3.807], [-21.608, 3.454], [-21.524, -0.714], [-22.45, -0.924],
    [-22.067, -10.441], [-18.915, -10.651], [-18.28, -38.596], [-5.45, -38.364],
    [-5.374, -32.229], [31.143, -31.377], [31.188, -24.69], [30.875, -1.123],
    [32.038, -1.045], [32.099, 1.276], [31.862, 15.127], [31.739, 27.043],
    [12.322, 26.7], [12.322, 25.374],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    return write_model(SPEC, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": stage} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5, 6), 6, build,
                     write_candidate, render, panel=PANEL, panel_stage=6, argv_stages=True)

FR = Frame(0, 0, 0.0, panel=PANEL)
NORTH_H, MUSEUM_H, INFILL_H = 11.4, 6.4, 5.6

def zone(B, x0, x1, y0, y1, h):
    FR.walls(B, x0, x1, y0, y1, h)
    FR.slab(B, x0-0.25, x1+0.25, y0-0.25, y1+0.25, h-0.35, h, "roof")  # parapet cap

def build(stage):
    B = Builder(footprint_pts()); B.c = (4, -4)
    # stage 1: zoned flat-roof massing
    zone(B, -21, 32, 0, 27, NORTH_H)          # north research wing (+1986 east)
    zone(B, -21, 31, -12, 0, INFILL_H)        # 1970 infill
    zone(B, -18, 31, -32, -12, MUSEUM_H)      # museum wing
    zone(B, -18, -5, -38, -32, MUSEUM_H)      # SW museum projection
    if stage >= 2:
        # west entrance: granite surround, bronze doors, full-height curtain
        w = FR.seg(-21, 9, -21, -3)
        B.poly(w[0], w[1], 0.5, 7.5, [(-.5, 0), (.5, 0), (.5, 11.0), (-.5, 11.0)], "accent", 0.10)
        B.door(w[0], w[1], 0.5, 2.6, 0.05, 3.4, double=True, transom=False)
        for i in range(5):  # curtain mullions
            B.poly(w[0], w[1], 0.5+(i-2)*0.11, 0.14,
                   [(-.5, 0), (.5, 0), (.5, 11.0), (-.5, 11.0)], "trim", 0.14)
        FR.slab(B, -25.2, -21, -15, 3, 4.55, 4.95, "trim")       # canopy slab
        for y in (-14, -8, -2, 2): FR.col(B, -24.7, y, 0, 4.55, 0.30, "trim", square=True)
        # ribbon windows: north wing west + north, 3 floors
        for seg in (FR.seg(-21, 27, -21, 10), FR.seg(-21, 27, 32, 27)):
            for h0 in (1.7, 5.3, 8.9):
                B.poly(seg[0], seg[1], 0.5, 0.92*math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]),
                       [(-.5, h0), (.5, h0), (.5, h0+1.7), (-.5, h0+1.7)], "accent", 0.08)
        e = FR.seg(32, 27, 32, 0)                                  # east small square windows
        for t in (0.2, 0.4, 0.6, 0.8):
            for h0 in (2.0, 5.6, 9.2): B.rect(e[0], e[1], t, 1.1, h0, h0+1.1, trim=False)
        s = FR.seg(31, -32, -18, -32)                              # museum south: near-blank, slits only
        for t in (0.25, 0.75): B.rect(s[0], s[1], t, 0.7, 3.4, 5.2, trim=False)
    if stage >= 5:  # ROUND 5 sculptor: rebuild entry elevation + ribbon bands + flat parapets
        w5 = FR.seg(-21, 10.5, -21, -4.5)                       # granite surround frame (accent=bronze/granite)
        B.poly(w5[0], w5[1], 0.5, 9.6, [(-.5, 0), (.5, 0), (.5, 11.25), (-.5, 11.25)], "accent", 0.07)
        B.poly(w5[0], w5[1], 0.5, 7.6, [(-.5, 0.25), (.5, 0.25), (.5, 10.95), (-.5, 10.95)], "accent", 0.13)  # recessed bronze/gold curtain, 3 stories
        for i in range(7):                                      # curtain mullion grid
            B.poly(w5[0], w5[1], 0.5+(i-3)*0.085, 0.16, [(-.5, 0.25), (.5, 0.25), (.5, 10.95), (-.5, 10.95)], "trim", 0.17)
        for h in (3.75, 7.35):
            B.poly(w5[0], w5[1], 0.5, 7.6, [(-.5, h), (.5, h), (.5, h+0.28), (-.5, h+0.28)], "trim", 0.17)
        B.door(w5[0], w5[1], 0.5, 3.1, 0.05, 3.55, double=True, transom=False)  # bronze double doors
        for i in range(4):                                      # flat canopy, subdivided slab + bronze fascia
            FR.slab(B, -25.6, -20.8, -15+i*4.6, -15+(i+1)*4.6, 4.62, 5.02, "trim")
        FR.slab(B, -25.75, -25.45, -15.2, 3.4, 4.42, 5.08, "accent")
        for y in (-14, -8, -2, 2.6): FR.col(B, -24.9, y, 0, 4.62, 0.46, "trim", square=True)  # square pillars
        for seg in (FR.seg(-21, 27, -21, 11), FR.seg(-20, 27, 31, 27)):  # regular ribbon bands, N wing
            for h0 in (1.7, 5.3, 8.9):
                B.poly(seg[0], seg[1], 0.5, 0.94*math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]),
                       [(-.5, h0), (.5, h0), (.5, h0+1.75), (-.5, h0+1.75)], "accent", 0.11)
            for i in range(13):                                 # ribbon mullion piers
                B.poly(seg[0], seg[1], i/12, 0.30, [(-.5, 1.55), (.5, 1.55), (.5, 10.8), (-.5, 10.8)], "trim", 0.14)
        for i in range(6):                                      # flat parapet roof panels, N wing (kill wedge read)
            for j in range(3):
                FR.slab(B, -21+i*8.83, -21+(i+1)*8.83, j*9, (j+1)*9, NORTH_H-0.18, NORTH_H+0.14, "roof")
        FR.band(B, -21, 32, 0, 27, NORTH_H-0.1, NORTH_H+0.55, "trim", 0.20)
        FR.band(B, -18, 31, -32, -12, MUSEUM_H-0.1, MUSEUM_H+0.5, "trim", 0.20)  # museum parapet
    if stage >= 3:
        FR.slab(B, 2, 14, 8, 19, NORTH_H, 13.15, "wall")           # rooftop penthouse
        FR.slab(B, -14, -4, -28, -18, MUSEUM_H, 7.5, "wall")       # museum roof plant
        FR.band(B, -21, 32, 0, 27, 0, 0.8, "trim", 0.06)           # plinth
        FR.band(B, -18, 31, -32, -12, MUSEUM_H-0.5, MUSEUM_H-0.1, "trim", 0.07)
        e = FR.seg(31, -12, 31, -32)                               # east loading recess hint
        B.poly(e[0], e[1], 0.5, 5.0, [(-.5, 0), (.5, 0), (.5, 3.6), (-.5, 3.6)], "accent", 0.06)
        w = FR.seg(-21, 3, -21, -15)                               # entrance lettering panel (no text)
        B.poly(w[0], w[1], 0.5, 6.0, [(-.5, 9.9), (.5, 9.9), (.5, 10.7), (-.5, 10.7)], "trim", 0.12)

    if stage >= 6:  # ROUND 6: panelized flat roofs/walls (kill wedge diagonals)
        # + ribbon windows on the visible east face, limestone panel joints on
        # the windowless museum south, entry/canopy bolder (re-judge).
        e6 = FR.seg(32, 27, 32, 0)  # east face: full ribbon bands, 3 floors
        for h0 in (1.7, 5.3, 8.9):
            B.poly(e6[0], e6[1], 0.5, 0.94*27,
                   [(-.5, h0), (.5, h0), (.5, h0+1.75), (-.5, h0+1.75)], "accent", 0.11)
        for i in range(10):  # ribbon mullion piers, east
            B.poly(e6[0], e6[1], i/9, 0.34,
                   [(-.5, 1.55), (.5, 1.55), (.5, 10.8), (-.5, 10.8)], "trim", 0.14)
        s6 = FR.seg(31, -32, -18, -32)  # museum south: limestone panel joints
        for i in range(13):
            B.poly(s6[0], s6[1], i/12, 0.16,
                   [(-.5, 0.4), (.5, 0.4), (.5, 6.1), (-.5, 6.1)], "trim", 0.06)
        for h in (2.1, 4.2):
            B.poly(s6[0], s6[1], 0.5, 48.0,
                   [(-.5, h), (.5, h), (.5, h+0.16), (-.5, h+0.16)], "trim", 0.06)
        for t in (0.18, 0.5, 0.82):  # bronze slit windows, museum south
            B.rect(s6[0], s6[1], t, 0.95, 3.1, 5.5, trim=False)
        B.door(s6[0], s6[1], 0.34, 1.8, 0.05, 3.1, double=True, transom=False)
        em = FR.seg(31, -12, 31, -32)  # museum east: joints + loading + slits
        for i in range(6):
            B.poly(em[0], em[1], i/5, 0.16,
                   [(-.5, 0.4), (.5, 0.4), (.5, 6.1), (-.5, 6.1)], "trim", 0.06)
        B.poly(em[0], em[1], 0.5, 5.4, [(-.5, 0), (.5, 0), (.5, 3.9), (-.5, 3.9)], "accent", 0.09)
        for t in (0.16, 0.84): B.rect(em[0], em[1], t, 0.95, 3.4, 5.6, trim=False)
        for i in range(6):  # museum + infill flat-roof panel seams
            FR.slab(B, -18+i*8.17, -17.8+i*8.17, -32, -12, MUSEUM_H, MUSEUM_H+0.1, "trim")
            FR.slab(B, -21+i*8.67, -20.8+i*8.67, -12, 0, INFILL_H, INFILL_H+0.1, "trim")
        for j in range(3):
            FR.slab(B, -18, 31, -32+j*6.67, -31.8+j*6.67, MUSEUM_H, MUSEUM_H+0.1, "trim")
        FR.band(B, -21, 31, -12, 0, INFILL_H-0.1, INFILL_H+0.45, "trim", 0.2)  # infill parapet
        FR.band(B, -18, -5, -38, -32, MUSEUM_H-0.1, MUSEUM_H+0.5, "trim", 0.2)
        p6 = FR.seg(2, 8, 14, 8)  # penthouse ribbon windows, south + east
        B.poly(p6[0], p6[1], 0.5, 11.0, [(-.5, 11.9), (.5, 11.9), (.5, 12.9), (-.5, 12.9)], "accent", 0.1)
        p7 = FR.seg(14, 8, 14, 19)
        B.poly(p7[0], p7[1], 0.5, 10.0, [(-.5, 11.9), (.5, 11.9), (.5, 12.9), (-.5, 12.9)], "accent", 0.1)
        for k in range(4):  # museum roof-plant louvres
            FR.slab(B, -14.1, -3.9, -28, -18, 6.75+k*0.2, 6.86+k*0.2, "accent")
        w6 = FR.seg(-21, 10.5, -21, -4.5)  # entry: granite frame + curtain, bolder
        for t in (0.035, 0.965):
            B.poly(w6[0], w6[1], t, 0.85, [(-.5, 0), (.5, 0), (.5, 11.3), (-.5, 11.3)], "trim", 0.16)
        B.poly(w6[0], w6[1], 0.5, 9.6, [(-.5, 11.0), (.5, 11.0), (.5, 11.42), (-.5, 11.42)], "trim", 0.16)
        for y in (-14, -8, -2, 2.6):  # canopy square pillars, thicker
            FR.col(B, -24.9, y, 0, 4.62, 0.58, "trim", square=True)
        FR.slab(B, -25.85, -25.5, -15.3, 3.5, 4.35, 5.15, "accent")  # bronze canopy fascia
        for i in range(4):  # entry steps west
            FR.slab(B, -27.4+i*0.45, -25.4, -4.5, 1.5, 0, 0.12+i*0.1, "trim")
        FR.band(B, -21, 32, 0, 27, 0, 0.85, "accent", 0.08)  # dark granite plinth
    return B

if __name__ == '__main__':
    main()
