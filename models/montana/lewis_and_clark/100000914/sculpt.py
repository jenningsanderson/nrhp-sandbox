#!/usr/bin/env python3
"""Bespoke rebuild: Crump--Howard House (100000914), 1003 9th Ave., Helena.
TEXT-ONLY (no Photos PDF cached). Evidence: 1.5-story wood-frame N-S
Queen Anne, stone foundation, steeply pitched hipped roof with lower
cross gables + dominant decorated front (north) gable, pent roof,
patterned shingles, widow's walk NW above enclosed front porch, clipped
NE porch corner, hexagonal window west of entry, upper paired window
breaking pent roof, south one-story hipped addition, French doors.
Footprint 8.3x15.3m axis-aligned; north front component west 4.2m only.
Frame u east, v north."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'eb24164b-a8c8-4986-bd85-9788a297a4e4','version':2,
  'outline':[[-112.0236242,46.588586],[-112.0236797,46.5885853],[-112.0236764,46.5884478],[-112.0235715,46.5884491],[-112.0235744,46.5885681],[-112.0236237,46.5885676],[-112.0236242,46.588586]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100000914", "eb24164b-a8c8-4986-bd85-9788a297a4e4", "Crump--Howard House"
WALL, ROOF, ACCENT, TEXTURE = [0.84, 0.8, 0.68, 1], [0.32, 0.28, 0.25, 1], [0.2, 0.24, 0.28, 1], "clapboard"
EAVE, TOTAL = 4.5, 7.5
NOTE = "TEXT-ONLY. Eave 4.5m/ridge 7.5m inferred (ML height 5.49m mean-like); colour inferred, text gives materials only."
ANCHOR = (-112.02362487142857, 46.588541414285714)  # verified sculpt origin, county index.yaml anchor

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [0.051, 4.929], [-4.195, 4.851], [-3.942, -10.348], [4.083, -10.204],
    [3.861, 2.95], [0.09, 2.895],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
PANEL = [False, 1.6]
install_panelization(Builder, PANEL)
def write_candidate(B, slug, stage=3):
    # stage 8: lighter weathered roof (judge: dominant hip/cross-gable mass)
    roof = [0.46, 0.41, 0.36, 1] if stage >= 8 else ROOF
    spec = ModelSpec(REF, NAME, GERS, WALL, roof, [0.55, 0.50, 0.44, 1], TEXTURE,
                     EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)') if stage >= 7 else SPEC
    return write_model(spec, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": stage} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (6, 7, 8), 8, build,
                     write_candidate, render, panel=PANEL, panel_stage=7, argv_stages=True)

FR = Frame(0, 0, 0.0, panel=PANEL)
EAVE_H, RIDGE = 4.5, 7.5

def build(stage):
    B = Builder(footprint_pts()); B.c = (0, -2)
    # stage 1: main hip-roof block + front porch component + south addition
    FR.walls(B, -4, 4, -6, 2.9, EAVE_H)
    FR.hip(B, -4, 4, -6, 2.9, EAVE_H, RIDGE, 3.2)
    FR.walls(B, -4.2, 0.1, 2.9, 4.9, 3.0)                      # enclosed front porch
    FR.slab(B, -4.35, 0.25, 2.75, 5.05, 3.0, 3.22, "roof")
    FR.walls(B, -4, 4, -10.3, -6, 3.1)                         # south hipped addition
    FR.hip(B, -4, 4, -10.3, -6, 3.1, 4.6, 2.4)
    # dominant front gable + cross gables
    FR.gable(B, -3.1, 0.9, 0.4, 3.05, EAVE_H, 7.15, axis="v", over=0.22)
    FR.gable(B, -4.1, -1.2, -4.6, -0.6, EAVE_H, 6.7, axis="u", over=0.2)
    FR.gable(B, 1.2, 4.1, -4.6, -0.6, EAVE_H, 6.7, axis="u", over=0.2)
    if stage >= 2:
        n = FR.seg(-4.2, 4.9, 0.1, 4.9)                        # north front
        B.door(n[0], n[1], 0.58, 1.0, 0.05, 2.4)
        B.disc(n[0], n[1], 0.30, 0.62, 1.85, "accent", 0.09, ring=True, seg=6)  # hex window
        ne = FR.seg(0.1, 2.9, 4, 2.9)                          # recessed east north wall
        B.rect(ne[0], ne[1], 0.38, 0.75, 1.1, 2.6); B.rect(ne[0], ne[1], 0.66, 0.75, 1.1, 2.6)
        g = FR.seg(-3.1, 3.05, 0.9, 3.05)                      # upper pair breaking pent roof
        B.rect(g[0], g[1], 0.40, 0.72, 4.35, 5.95); B.rect(g[0], g[1], 0.62, 0.72, 4.35, 5.95)
        w = FR.seg(-4, -6, -4, 2.9)                            # west wall
        B.rect(w[0], w[1], 0.30, 0.9, 1.1, 2.6)
        B.rect(w[0], w[1], 0.55, 0.62, 2.2, 3.3)               # four-light stair window
        B.rect(w[0], w[1], 0.78, 0.85, 3.5, 5.1)
        e = FR.seg(4, 2.9, 4, -6)                              # east wall
        B.rect(e[0], e[1], 0.35, 0.75, 1.1, 2.6); B.rect(e[0], e[1], 0.52, 0.75, 1.1, 2.6)
        B.rect(e[0], e[1], 0.45, 0.85, 3.5, 5.2)
        s = FR.seg(4, -10.3, -4, -10.3)                        # south addition
        B.door(s[0], s[1], 0.78, 1.7, 0.05, 2.45, double=True, transom=False)  # French doors
        for t in (0.16, 0.36, 0.56): B.rect(s[0], s[1], t, 0.85, 1.0, 2.55)
    if stage >= 5:  # ROUND 5 sculptor: widow's walk + decorated front gable + shingle separation
        FR.slab(B, -4.42, 0.32, 2.78, 5.08, 3.18, 3.38, "trim")  # widow's-walk deck over enclosed porch
        for u in (-4.3, -3.2, -2.2, -1.2, -0.2, 0.2): FR.col(B, u, 4.95, 3.38, 4.42, 0.06, "trim")
        for v in (3.0, 3.7, 4.4, 4.95): FR.col(B, -4.3, v, 3.38, 4.42, 0.06, "trim"); FR.col(B, 0.2, v, 3.38, 4.42, 0.06, "trim")
        FR.slab(B, -4.42, 0.32, 4.86, 5.04, 4.34, 4.50, "trim")  # walk rails, full perimeter
        FR.slab(B, -4.42, -4.24, 2.85, 5.04, 4.34, 4.50, "trim")
        FR.slab(B, 0.14, 0.32, 2.85, 5.04, 4.34, 4.50, "trim")
        FR.slab(B, -4.42, 0.32, 4.86, 5.04, 3.82, 3.96, "trim")
        g5 = FR.seg(-3.1, 3.08, 0.9, 3.08)                      # decorated front gable stickwork
        for t in (0.10, 0.30, 0.50, 0.70, 0.90):
            B.poly(g5[0], g5[1], t, 0.13, [(-.5, 4.55), (.5, 4.55), (.5, 6.75), (-.5, 6.75)], "trim", 0.11)
        for h in (5.05, 5.85, 6.55):
            B.poly(g5[0], g5[1], 0.5, 3.9, [(-.5, h), (.5, h), (.5, h+0.14), (-.5, h+0.14)], "trim", 0.11)
        B.disc(g5[0], g5[1], 0.5, 0.72, 6.28, "accent", 0.13, ring=True, seg=12)  # gable medallion
        FR.shed(B, -3.45, 1.25, 2.62, 3.42, 4.72, 4.32)         # pent-roof break, pronounced
        B.rect(g5[0], g5[1], 0.40, 0.80, 4.28, 6.02, mullions=2)  # paired window breaking pent roof
        B.rect(g5[0], g5[1], 0.62, 0.80, 4.28, 6.02, mullions=2)
        FR.band(B, -4, 4, -6, 2.9, 2.88, 3.62, "roof", 0.10)    # patterned-shingle band, wider
        for h in (3.08, 3.34): FR.band(B, -4, 4, -6, 2.9, h, h+0.09, "trim", 0.12)  # shingle courses
        FR.band(B, -4, 4, -6, 2.9, 0.0, 0.62, "trim", 0.10)     # stone foundation
        FR.band(B, -4, 4, -10.3, -6, 0.0, 0.55, "trim", 0.10)
        FR.box_at(B, 2.6, -3.5, 0.78, 0.78, 5.5, 8.12, "wall")  # chimney brick/stone, not dark blue
        FR.box_at(B, 2.6, -3.5, 0.96, 0.96, 7.92, 8.18, "trim")
    if stage >= 3:
        FR.band(B, -4, 4, -6, 2.9, 0, 0.5, "trim", 0.06)       # stone foundation
        FR.band(B, -4, 4, -6, 2.9, 2.95, 3.55, "roof", 0.07)   # patterned-shingle band
        # pent roof strip across front gable base
        FR.shed(B, -3.3, 1.1, 2.75, 3.35, 4.55, 4.25)
        # widow's walk railing above NW porch
        FR.slab(B, -4.3, 0.2, 4.85, 5.0, 3.85, 4.0, "trim")
        FR.slab(B, -4.3, -4.15, 2.85, 5.0, 3.85, 4.0, "trim")
        for u in (-4.2, -3.2, -2.2, -1.2, -0.2): FR.col(B, u, 4.92, 3.22, 3.9, 0.045)
        # stickwork hint on front gable
        g = FR.seg(-3.1, 3.06, 0.9, 3.06)
        for t in (0.18, 0.5, 0.82):
            B.poly(g[0], g[1], t, 0.09, [(-.5, 4.6), (.5, 4.6), (.5, 6.6), (-.5, 6.6)], "trim", 0.09)
        FR.chimney(B, 2.6, -3.5, 5.6, 8.05, 0.65, "accent")
    if stage>=6:  # ROUND 6: widow's walk + front gable made legible, shingle/foundation separation
        # widow's walk: taller, thicker full-perimeter rails/posts over enclosed porch (NW)
        for u in (-4.32,-3.2,-2.2,-1.2,-0.2,0.22): FR.col(B,u,4.97,3.38,4.78,0.09,"accent")
        for v in (2.95,3.7,4.4,4.97):
            FR.col(B,-4.32,v,3.38,4.78,0.09,"accent"); FR.col(B,0.22,v,3.38,4.78,0.09,"accent")
        FR.slab(B,-4.48,0.38,4.88,5.10,4.62,4.82,"trim"); FR.slab(B,-4.48,0.38,4.88,5.10,4.02,4.18,"trim")
        FR.slab(B,-4.48,-4.26,2.82,5.10,4.62,4.82,"trim"); FR.slab(B,0.16,0.38,2.82,5.10,4.62,4.82,"trim")
        FR.slab(B,-4.48,0.38,2.82,3.04,4.62,4.82,"trim")
        FR.slab(B,-4.48,0.38,2.72,5.14,3.30,3.46,"accent")    # walk deck edge
        # clipped NE porch corner (evidence) as diagonal panel
        FR.quad3(B,[(0.1,4.15,0),( -0.75,4.9,0),(-0.75,4.9,3.0),(0.1,4.15,3.0)],"wall")
        # front gable: bargeboards + thick stickwork + pent-roof brackets
        FR.quad3(B,[(-3.25,3.22,4.42),(-1.1,3.22,7.28),(-1.1,3.22,7.02),(-3.25,3.22,4.18)],"trim")
        FR.quad3(B,[(1.05,3.22,4.42),(-1.1,3.22,7.28),(-1.1,3.22,7.02),(1.05,3.22,4.18)],"trim")
        g6=FR.seg(-3.1,3.14,0.9,3.14)
        for t in (0.08,0.28,0.50,0.72,0.92):
            B.poly(g6[0],g6[1],t,0.20,[(-.5,4.5),(.5,4.5),(.5,6.8),(-.5,6.8)],"accent",0.13)
        for h in (5.0,5.85,6.55):
            B.poly(g6[0],g6[1],0.5,4.0,[(-.5,h),(.5,h),(.5,h+0.20),(-.5,h+0.20)],"accent",0.13)
        B.disc(g6[0],g6[1],0.5,0.9,6.28,"trim",0.16,ring=True,seg=12)
        FR.shed(B,-3.6,1.4,2.55,3.55,4.85,4.35,over=0.05)     # pent roof, deeper
        for u in (-3.2,-2.2,-1.2,-0.2,0.8): FR.box_at(B,u,3.28,0.18,0.5,4.05,4.5,"trim")  # pent brackets
        n=FR.seg(-4.2,4.92,0.1,4.92)
        B.disc(n[0],n[1],0.30,0.85,1.85,"accent",0.12,ring=True,seg=6)  # hex window, larger
        B.door(n[0],n[1],0.58,1.15,0.05,2.5)
        # patterned-shingle diamonds + stone foundation joints on visible E/S/W
        for u in [x*0.8-3.6 for x in range(10)]:
            FR.box_at(B,u,-6.08,0.34,0.14,3.08,3.42,"trim")
            FR.box_at(B,4.08,u*0.55-1.0,0.14,0.34,3.08,3.42,"trim")
        FR.band(B,-4,4,-6,2.9,0.0,0.68,"accent",0.13)
        for u in [x*0.9-3.6 for x in range(9)]: FR.box_at(B,u,-6.10,0.10,0.16,0.02,0.66,"trim")
        for v in [x*0.9-5.4 for x in range(10)]: FR.box_at(B,4.10,v,0.16,0.10,0.02,0.66,"trim")
        # east cross-gable stickwork (visible) + south addition separation
        e6=FR.seg(4.12,-4.6,4.12,-0.6)
        for t in (0.2,0.5,0.8): B.poly(e6[0],e6[1],t,0.16,[(-.5,4.55),(.5,4.55),(.5,6.45),(-.5,6.45)],"trim",0.10)
        FR.band(B,-4,4,-10.3,-6,2.92,3.18,"trim",0.12)
    if stage>=7:  # ROUND 7 (judge: widow/stickwork scaffold-like, long side
        # walls blank, shingle band dark stripe, foundation navy). Stage-7
        # accent = stone grey; glass overlays use roof mat. TEXT-ONLY remains.
        # Long east + west walls: regular two-floor fenestration (inferred,
        # labelled), corner boards, water-table and eave fascia in trim.
        e7=FR.seg(4,2.9,4,-6); w7=FR.seg(-4,-6,-4,2.9)
        for seg_ in (e7,w7):
            for t in (0.16,0.38,0.62,0.86):
                B.rect(seg_[0],seg_[1],t,1.05,1.0,2.75,mat="roof",mullions=2)
            for t in (0.27,0.50,0.74):
                B.rect(seg_[0],seg_[1],t,0.95,3.72,4.42,mat="roof",mullions=2)
        for (cu,cv) in ((-4,2.9),(4,2.9),(-4,-6),(4,-6)):
            FR.box_at(B,cu,cv,0.34,0.34,0.55,EAVE_H,"trim")
        FR.band(B,-4,4,-6,2.9,EAVE_H-0.28,EAVE_H,"trim",0.14)   # eave fascia
        FR.band(B,-4,4,-6,2.9,0.62,0.86,"trim",0.15)            # water table
        # Patterned-shingle band reworked: narrower, trim courses + diamonds
        # on a wall-tone ground (no longer a solid dark stripe).
        FR.band(B,-4,4,-6,2.9,2.92,3.66,"wall",0.16)
        for h in (3.02,3.28,3.54):
            FR.band(B,-4,4,-6,2.9,h,h+0.10,"trim",0.18)
        for u in [x*0.8-3.6 for x in range(10)]:
            FR.box_at(B,u,2.98,0.36,0.16,3.14,3.48,"roof")
            FR.box_at(B,u,-6.08,0.36,0.16,3.14,3.48,"roof")
        for v in [x*0.85-5.5 for x in range(11)]:
            FR.box_at(B,4.08,v,0.16,0.36,3.14,3.48,"roof")
            FR.box_at(B,-4.08,v,0.16,0.36,3.14,3.48,"roof")
        # Stone foundation (accent=stone grey) with trim joints, all sides
        FR.band(B,-4,4,-6,2.9,0.0,0.68,"accent",0.17)
        FR.band(B,-4,4,-10.3,-6,0.0,0.60,"accent",0.15)
        FR.band(B,-4.2,0.1,2.9,4.9,0.0,0.60,"accent",0.15)
        for u in [x*0.9-3.6 for x in range(9)]:
            FR.box_at(B,u,-6.12,0.12,0.18,0.03,0.65,"trim")
            FR.box_at(B,u,2.98,0.12,0.18,0.03,0.65,"trim")
        for v in [x*0.9-5.4 for x in range(10)]:
            FR.box_at(B,4.12,v,0.18,0.12,0.03,0.65,"trim")
            FR.box_at(B,-4.12,v,0.18,0.12,0.03,0.65,"trim")
        # Widow's walk rebuilt as a deck with trim balustrade (not scaffold):
        # solid deck edge, top+mid rails, balusters, corner newels.
        FR.slab(B,-4.52,0.42,2.68,5.18,3.22,3.52,"trim")
        FR.slab(B,-4.52,0.42,4.92,5.18,4.52,4.74,"trim")
        FR.slab(B,-4.52,-4.26,2.68,5.18,4.52,4.74,"trim")
        FR.slab(B,0.16,0.42,2.68,5.18,4.52,4.74,"trim")
        FR.slab(B,-4.52,0.42,4.96,5.14,3.98,4.14,"trim")
        for u in [x*0.62-4.35 for x in range(9)]:
            FR.col(B,u,5.05,3.52,4.56,0.055,"trim")
        for v in [3.0+x*0.62 for x in range(4)]:
            FR.col(B,-4.39,v,3.52,4.56,0.055,"trim"); FR.col(B,0.29,v,3.52,4.56,0.055,"trim")
        for (cu,cv) in ((-4.39,5.05),(0.29,5.05),(-4.39,2.82),(0.29,2.82)):
            FR.box_at(B,cu,cv,0.24,0.24,3.52,4.86,"trim")
        # Front gable stickwork in trim over navy, pent roof + paired window
        g7=FR.seg(-3.1,3.20,0.9,3.20)
        for t in (0.08,0.28,0.50,0.72,0.92):
            B.poly(g7[0],g7[1],t,0.17,[(-.5,4.5),(.5,4.5),(.5,6.8),(-.5,6.8)],"trim",0.15)
        for h in (5.0,5.85,6.55):
            B.poly(g7[0],g7[1],0.5,4.0,[(-.5,h),(.5,h),(.5,h+0.17),(-.5,h+0.17)],"trim",0.15)
        B.disc(g7[0],g7[1],0.5,0.85,6.28,"roof",0.18,ring=True,seg=12)
        B.rect(g7[0],g7[1],0.40,0.85,4.28,6.02,mat="roof",mullions=2)
        B.rect(g7[0],g7[1],0.62,0.85,4.28,6.02,mat="roof",mullions=2)
        # North front: hex window + door, glass in roof mat, clipped corner
        n7=FR.seg(-4.2,4.94,0.1,4.94)
        B.disc(n7[0],n7[1],0.30,0.90,1.85,"roof",0.14,ring=True,seg=6)
        B.door(n7[0],n7[1],0.58,1.20,0.05,2.55)
        # Cross-gable bargeboards + ridge caps separate roof forms
        FR.slab(B,-0.14,0.14,-4.6,1.4,RIDGE-0.10,RIDGE+0.06,"roof")
        for u in (-4.15,4.15):
            FR.box_at(B,u,-2.6,0.22,4.3,EAVE_H-0.1,EAVE_H+0.22,"trim")
        # South addition: fenestration + French doors, separation band
        s7=FR.seg(4,-10.3,-4,-10.3)
        for t in (0.16,0.36,0.56):
            B.rect(s7[0],s7[1],t,1.0,0.95,2.65,mat="roof",mullions=2)
        B.door(s7[0],s7[1],0.80,1.75,0.05,2.55,double=True,transom=False)
        FR.band(B,-4,4,-10.3,-6,2.92,3.20,"trim",0.14)
    if stage>=8:  # ROUND 8 (judge r7: widow/stickwork scaffold clutter
        # merging with dominant roof; south addition flat-roofed slab)
        # Widow's walk simplified to panelled balustrade parapet: solid
        # wall panels + stone cap + panel divisions (covers baluster clutter)
        FR.slab(B,-4.56,0.46,4.94,5.20,3.50,4.38,"wall")
        FR.slab(B,-4.56,-4.30,2.66,5.20,3.50,4.38,"wall")
        FR.slab(B,0.20,0.46,2.66,5.20,3.50,4.38,"wall")
        FR.slab(B,-4.62,0.52,4.90,5.26,4.38,4.60,"trim")
        FR.slab(B,-4.62,-4.24,2.60,5.26,4.38,4.60,"trim")
        FR.slab(B,0.14,0.52,2.60,5.26,4.38,4.60,"trim")
        for u in (-3.7,-2.7,-1.7,-0.7):
            FR.box_at(B,u,5.08,0.14,0.30,3.58,4.32,"accent")
        # Front gable reskin: clean wall triangle, 3 thick sticks + 2 rails
        FR.tri(B,(-3.15,3.44,4.42),(0.95,3.44,4.42),(-1.1,3.44,7.24),"wall")
        g8=FR.seg(-3.1,3.48,0.9,3.48)
        for t in (0.22,0.50,0.78):
            B.poly(g8[0],g8[1],t,0.24,[(-.5,4.55),(.5,4.55),(.5,6.55),(-.5,6.55)],"trim",0.16)
        for h in (5.25,6.15):
            B.poly(g8[0],g8[1],0.5,3.4,[(-.5,h),(.5,h),(.5,h+0.24),(-.5,h+0.24)],"trim",0.16)
        B.disc(g8[0],g8[1],0.5,0.80,6.72,"accent",0.18,ring=True,seg=12)
        B.rect(g8[0],g8[1],0.40,0.85,4.28,6.02,mat="roof",mullions=2)
        B.rect(g8[0],g8[1],0.62,0.85,4.28,6.02,mat="roof",mullions=2)
        FR.quad3(B,[(-3.35,3.38,4.48),(-1.1,3.38,7.34),(-1.1,3.38,7.08),(-3.35,3.38,4.22)],"trim")
        FR.quad3(B,[(1.15,3.38,4.48),(-1.1,3.38,7.34),(-1.1,3.38,7.08),(1.15,3.38,4.22)],"trim")
        FR.slab(B,-3.65,1.45,3.30,3.62,4.18,4.44,"trim")  # pent-roof fascia
        # Roof separation: trim ridge/hip caps + shingle courses on slopes
        FR.slab(B,-0.16,0.16,-4.7,1.5,RIDGE-0.08,RIDGE+0.14,"trim")
        for (u0,v0) in ((-4,2.9),(4,2.9),(-4,-6),(4,-6)):
            FR.quad3(B,[(u0,v0,EAVE_H+0.05),(u0,v0,EAVE_H+0.30),
                        (0,-1.55,RIDGE+0.05),(0,-1.55,RIDGE-0.20)],"trim")
        for k in range(4):  # courses, east + west hip slopes
            h=5.15+k*0.58; inset=0.75+k*0.72
            FR.quad3(B,[(4.06-inset,-5.6+inset*0.55,h),(4.06-inset,2.5-inset*0.55,h),
                        (3.94-inset,2.5-inset*0.55,h-0.12),(3.94-inset,-5.6+inset*0.55,h-0.12)],"trim")
            FR.quad3(B,[(-4.06+inset,2.5-inset*0.55,h),(-4.06+inset,-5.6+inset*0.55,h),
                        (-3.94+inset,-5.6+inset*0.55,h-0.12),(-3.94+inset,2.5-inset*0.55,h-0.12)],"trim")
        # South addition as hipped volume: ridge cap, hip caps, courses,
        # fascia + sash-cross French doors/windows (not a flat slab)
        FR.slab(B,-1.65,1.65,-8.32,-7.98,4.52,4.78,"trim")
        for (u0,v0) in ((-4,-6),(4,-6),(-4,-10.3),(4,-10.3)):
            FR.quad3(B,[(u0,v0,3.18),(u0,v0,3.42),
                        (1.6 if u0>0 else -1.6,-8.15,4.72),
                        (1.6 if u0>0 else -1.6,-8.15,4.48)],"trim")
        for k in range(3):
            h=3.55+k*0.42; inset=0.65+k*0.85
            FR.quad3(B,[(3.9-inset,-10.36+inset*0.35,h),(-3.9+inset,-10.36+inset*0.35,h),
                        (-3.9+inset,-10.24+inset*0.35,h-0.10),(3.9-inset,-10.24+inset*0.35,h-0.10)],"trim")
        FR.band(B,-4,4,-10.3,-6,3.02,3.30,"trim",0.16)
        def sash(seg_,t,w,h0,h1):
            B.rect(seg_[0],seg_[1],t,w,h0,h1,mat="roof",trim=False)
            B.poly(seg_[0],seg_[1],t,0.09,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"trim",0.15)
            B.poly(seg_[0],seg_[1],t,w,[(-.5,(h0+h1)/2-0.05),(.5,(h0+h1)/2-0.05),
                                        (.5,(h0+h1)/2+0.05),(-.5,(h0+h1)/2+0.05)],"trim",0.15)
        s8=FR.seg(4,-10.36,-4,-10.36)
        for t in (0.16,0.36,0.56): sash(s8,t,1.0,0.95,2.65)
        sash(s8,0.80,1.75,0.10,2.55)
        e8=FR.seg(4,2.9,4,-6); w8=FR.seg(-4,-6,-4,2.9)
        for seg_ in (e8,w8):
            for t in (0.16,0.38,0.62,0.86): sash(seg_,t,1.05,1.0,2.75)
    return B

if __name__ == '__main__':
    main()
