#!/usr/bin/env python3
"""MANUAL bespoke: Spalding--Gunn House (06001187), 433 Clarke St, Helena.
TEXT ONLY: Photos PDF is NPS not-yet-digitized placeholder (viewed, 1p).
Read S7 (both description sheets). Evidence: 2-story asymmetrical Queen Anne,
brick+granite 1st story (painted soft Helena brick, granite water table/sills,
diagonally-set brickwork), v-groove channel siding (aluminum-covered) 2nd,
hipped central roof, pedimented gabled bays N/E/W each trio of Gothic windows
+ fishscale shingles in pediment, eastern bay 2 stories, hipped-roof bay
'tower' diagonally NE adjacent front porch (orig. Mansard replaced by hip),
northern bay over hipped front-porch roof; 1-story front porch from north,
4 turned columns, sawn brackets, chamfered balusters, concrete base, 15 steps;
wide 3/4-glazed front door, small Craftsman beveled-glass window right of door
+ similar west; east/tower bays center picture window + full-width stained
glass transom between narrow 1/1s, granite strip between stories; 2nd-story
3/1 windows in gabled bays, tower 3/1 flanked by narrow 1/1s; west small
square 1/1, large fixed, 3/1; rear 2-story shed addition sunroom/laundry +
sleeping porch multi-pane wrap S/E, rear gable 1/1; exterior chimney N side
of east bay. 1946 concrete-block garage W front encroaches porch (non-
contributing, omitted).
FOOTPRINT: Overture 10.7x21.6m polygon merges house+porch+rear addition and
likely garage at NW; model is house+porch+tower+rear addition inside it,
garage omitted - flagged. Axis-aligned approx of slightly rotated polygon.
Heights: eave 6.6 / total 9.0 (2 stories+attic pediments); Overture ML
eave 2.71m rejected, total 8.04 superseded - flagged. Colors inferred
(painted brick / light siding) - no photo, flagged."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "06001187", "b494e79f-556e-48d7-9cb5-3283f9978dca"
EAVE, TOTAL = 6.6, 9.0

def block(B, x0, x1, y0, y1, h, mat="wall", h0=0.0, off=0.0):
    for a, b in [([x0,y0],[x0,y1]),([x0,y1],[x1,y1]),([x1,y1],[x1,y0]),([x1,y0],[x0,y0])]:
        B.wall(a, b, h, mat, h0, off)

def pediment_bay(B, cx, cy, axis):
    """Protruding pedimented gable bay; axis = outward direction N/E/W."""
    if axis == "N":
        block(B, cx-1.6, cx+1.6, cy-0.6, cy+0.7, EAVE)
        block(B, cx-1.6, cx+1.6, cy-0.6, cy+0.7, EAVE, "trim", 3.4, 0.04)
        B.gable(cx-1.6, cx+1.6, cy-1.8, cy+0.7, EAVE, 8.7, axis="y", over=0.3, gable_mat="trim")
        face = ([cx-1.6, cy+0.7], [cx+1.6, cy+0.7])
    elif axis == "E":
        block(B, cx-0.7, cx+0.7, cy-1.7, cy+1.7, EAVE)
        block(B, cx-0.7, cx+0.7, cy-1.7, cy+1.7, EAVE, "trim", 3.4, 0.04)
        B.gable(cx-1.9, cx+0.7, cy-1.7, cy+1.7, EAVE, 8.7, axis="x", over=0.3, gable_mat="trim")
        face = ([cx+0.7, cy+1.7], [cx+0.7, cy-1.7])
    else:
        block(B, cx-0.7, cx+0.7, cy-1.6, cy+1.6, EAVE)
        block(B, cx-0.7, cx+0.7, cy-1.6, cy+1.6, EAVE, "trim", 3.4, 0.04)
        B.gable(cx-0.7, cx+1.9, cy-1.6, cy+1.6, EAVE, 8.7, axis="x", over=0.3, gable_mat="trim")
        face = ([cx-0.7, cy-1.6], [cx-0.7, cy+1.6])
    # trio of Gothic windows in pediment + 3/1 window below
    for t in (0.32, 0.5, 0.68):
        B.gothic(face[0], face[1], t, 0.34, 7.15, 8.15)
    B.rect(face[0], face[1], 0.5, 0.95, 4.15, 5.95, mullions=1)
    return face

def picture_bay(B, face):
    """Center picture window + stained transom + narrow 1/1s (1st story)."""
    B.rect(face[0], face[1], 0.5, 1.25, 1.0, 2.55, mullions=1)
    B.rect(face[0], face[1], 0.5, 2.3, 2.62, 3.05, mat="accent", trim=False, mullions=2)
    for t in (0.14, 0.86):
        B.rect(face[0], face[1], t, 0.5, 1.0, 2.55, mullions=0)
    B.strip(face[0], face[1], 3.25, 3.5, "trim", 0.1)  # granite strip

def build():
    pts, b = footprint(GERS); B = Builder(pts)
    # main block: brick 1st, siding 2nd (trim overlay), granite water table
    block(B, -4.6, 4.4, -6.8, 6.2, EAVE)
    block(B, -4.6, 4.4, -6.8, 6.2, EAVE, "trim", 3.4, 0.04)
    block(B, -4.6, 4.4, -6.8, 6.2, 0.85, "trim", 0, 0.07)
    B.hip(-4.6, 4.4, -6.8, 6.2, EAVE, TOTAL, inset=2.4, over=0.45)
    # pedimented gable bays N (over porch), E, W
    nface = pediment_bay(B, -0.6, 6.2, "N")
    eface = pediment_bay(B, 4.4, 0.2, "E")
    wface = pediment_bay(B, -4.6, 0.6, "W")
    picture_bay(B, eface)
    # west 1st-story windows: beveled, small square, large fixed
    B.rect(wface[0], wface[1], 0.3, 0.55, 1.5, 2.3, mullions=1)
    B.rect(wface[0], wface[1], 0.72, 1.1, 1.0, 2.6, mullions=0)
    # NE diagonal tower bay (rotated square), hip roof
    tc, r = (3.55, 6.9), 1.95
    corners = [[tc[0]+r*math.cos(a), tc[1]+r*math.sin(a)]
               for a in (math.radians(45), math.radians(135),
                         math.radians(225), math.radians(315))]
    # corners NE,NW,SW,SE; NE face = SE->NE
    for i in range(4):
        a, bb = corners[i], corners[(i+1) % 4]
        B.wall(a, bb, EAVE, "wall"); B.wall(a, bb, EAVE, "trim", 3.4, 0.04)
    B.mansard_poly(corners, EAVE, 8.8, inset=1.15, mat="roof")
    ne = (corners[3], corners[0])
    picture_bay(B, ne)
    B.rect(ne[0], ne[1], 0.5, 0.9, 4.15, 5.95, mullions=1)
    for t in (0.16, 0.84):
        B.rect(ne[0], ne[1], t, 0.45, 4.15, 5.7, mullions=0)
    # front porch (north): concrete base, 4 turned columns, hip roof, steps
    B.box("trim", -3.6, 1.9, 6.2, 9.7, 0, 0.9)
    for x in (-3.3, -1.6, 0.1, 1.65):
        B.column(x, 9.35, 0.9, 3.55, r=0.13)
        B.poly([-3.6, 9.7], [1.9, 9.7], (x+3.6)/5.5, 0.5,
               [(-0.5, 3.05), (0.5, 3.05), (0, 3.5)], "trim", off=0.1)  # sawn bracket
    B.hip(-3.75, 2.05, 6.1, 9.85, 3.55, 4.55, inset=1.2, over=0.2)
    B.box("trim", -3.55, 1.85, 9.55, 9.65, 1.75, 1.85)  # balustrade rail
    for i in range(16):
        x = -3.45 + i*0.34
        B.box("trim", x, x+0.06, 9.56, 9.64, 0.9, 1.78)
    B.steps([-3.6, 9.7], [1.9, 9.7], 0.42, w=1.9, top=0.9, n=5)
    # front door + beveled window right of door (north wall, under porch)
    north = ([-4.6, 6.2], [4.4, 6.2])
    B.door(north[0], north[1], 0.36, w=1.15, h0=0.9, h1=3.15, transom=False)
    B.rect(north[0], north[1], 0.52, 0.55, 1.6, 2.5, mullions=1)
    B.rect(north[0], north[1], 0.16, 0.9, 1.1, 2.7, mullions=0)
    # foundation window pairs front/east
    for t in (0.2, 0.62):
        B.rect(north[0], north[1], t, 0.6, 0.18, 0.68, mullions=1)
    # rear 2-story shed addition (sunroom/laundry + sleeping porch)
    block(B, -3.1, 4.55, -10.65, -6.7, 5.9, "trim")
    # shed roof slab sloping south
    B.roof_quad("roof", ([-3.3, -10.85], 5.55), ([4.75, -10.85], 5.55),
                ([4.75, -6.6], 6.35), ([-3.3, -6.6], 6.35))
    south = ([-3.1, -10.65], [4.55, -10.65])
    for t in (0.18, 0.42, 0.66, 0.88):  # multi-pane wrap, both floors
        B.rect(south[0], south[1], t, 1.15, 0.95, 2.6, mullions=2)
        B.rect(south[0], south[1], t, 1.15, 3.6, 5.25, mullions=2)
    east = ([4.55, -6.7], [4.55, -10.65])
    for t in (0.3, 0.7):
        B.rect(east[0], east[1], t, 1.0, 0.95, 2.6, mullions=2)
        B.rect(east[0], east[1], t, 1.0, 3.6, 5.25, mullions=2)
    B.door(south[0], south[1], 0.05, w=0.9, h0=0.05, h1=2.25, transom=False)
    # rear gable window (south face of main block above addition)
    B.rect([-4.6, -6.8], [4.4, -6.8], 0.5, 0.8, 6.9, 8.0, mullions=0)
    # exterior chimney N side of east bay + main chimney
    B.chimney(4.7, 2.6, 0, 8.2, w=0.38)
    B.chimney(-1.5, -2.0, 7.5, 9.7, w=0.7)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Spalding--Gunn House", GERS, B,
        [0.58, 0.36, 0.28, 1], [0.34, 0.31, 0.29, 1], [0.15, 0.19, 0.23, 1],
        EAVE, TOTAL,
        "Manual bespoke TEXT ONLY (Photos PDF not digitized). Queen Anne: brick/granite 1st story, channel-siding 2nd, hipped central roof, pedimented gable bays N/E/W with Gothic trios, NE diagonal hipped tower bay with picture/stained-transom windows, east picture bay, 4-column hipped front porch with sawn brackets/balustrade/steps, rear 2-story shed addition. Garage omitted (non-contributing). Eave 6.6/total 9.0 inferred (Overture ML eave 2.71 rejected); colors inferred, no photo. No generator, no photo textures.",
        texture="brick")
