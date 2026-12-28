#!/usr/bin/env python3
"""MANUAL bespoke: Shaw's Best Factory (100006699), 426-1/2 Harrison Ave, Helena.
NPS Text/Photos PDFs are NOT digitized: both URLs returned a 1,965-byte PNG
placeholder (150x90) on 2026-12-17 - labeled, not treated as nomination.
Sculpted instead from: Historic Montana (Montana Historical Society) entry
summarizing the 2021 nomination by Ellen Baumler - 1890 stone carriage house
by Neuhausen & Williams, remodeled 1893 into Shaw's Best food factory,
second floor unaltered - plus its nomination photo 'alley facade, north
elevation looking south' (Daniel Sidor, Jan 2021) viewed directly, and a
historic B/W view of south/east facades (helenahistory.org copy) viewed.
Photo evidence: rough coursed rubble stone, steep grey-shingle hip roof,
dark-green fascia/eaves, north facade centered large dark-green carriage
door with diagonal boarding under segmental-arch 5-pane transom, concrete
step, NO other north openings; side (south) wall two tall upper windows +
one small lower window; east face arched doorway; small roof dormer and
chimney in historic view. Principal facade = north alley facade (photo
caption + 426-1/2 rear-lot address), not longest edge.
Footprint 9.4x9.0m square used as-is. Heights: eave 3.5m (door ~2.7m in
photo; Overture ML 3.10m close), hip ridge 7.3m, chimney 7.5m by photo roof pitch;
manifest total 4.76m rejected as far too low for the photographed roof.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "100006699", "3dbac2eb-a25f-4d3d-9518-2f5090855789"
EAVE, RIDGE = 3.5, 7.3

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts order: NE, NW, SW, SE. Faces:
    north = (pts[1], pts[0]); east = (pts[0], pts[3])
    south = (pts[3], pts[2]); west = (pts[2], pts[1])
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    for seg in (north, east, south, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "accent", 0.14)  # green fascia
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.04)            # stone plinth
    # steep hip roof, ridge E-W, wide green eaves (photo)
    B.hip(x0, x1, y0, y1, EAVE, RIDGE, inset=4.15, over=0.55)
    # north alley facade: centered carriage door, segmental arch transom
    B.arch(north[0], north[1], 0.5, 2.5, 2.62, 3.32, mat="accent")  # transom arch
    for i in range(4):  # 5-pane transom mullions
        B.rect(north[0], north[1], 0.5+(i-1.5)*0.055, 0.07, 2.66, 3.18,
               mat="accent", trim=False, mullions=0)
    B.rect(north[0], north[1], 0.5, 2.35, 0.18, 2.62, mat="accent",
           trim=False, mullions=1)                                   # green door
    # diagonal boarding hint: three thin raised battens
    B.rect(north[0], north[1], 0.5, 2.35, 1.35, 1.48, mat="trim", trim=False, mullions=0)  # door rail
    B.steps(north[0], north[1], 0.5, w=2.7, top=0.18, n=1)
    # east face: arched doorway (historic view) + upper window
    B.arch(east[0], east[1], 0.55, 1.5, 0.15, 2.75, mat="accent")
    B.rect(east[0], east[1], 0.55, 0.08, 0.2, 2.5, mat="trim", trim=False, mullions=0)
    B.rect(east[0], east[1], 0.2, 0.85, 1.9, 3.1, mullions=0)
    # south wall: two tall upper windows, one small lower (historic view)
    for t in (0.28, 0.68):
        B.rect(south[0], south[1], t, 0.95, 1.85, 3.25, mullions=0)
    B.rect(south[0], south[1], 0.48, 0.6, 0.75, 1.65, mullions=0)
    # west wall: inferred pair of upper windows + small lower (unseen, labeled)
    for t in (0.3, 0.7):
        B.rect(west[0], west[1], t, 0.95, 1.85, 3.25, mullions=0)
    B.rect(west[0], west[1], 0.5, 0.6, 0.75, 1.65, mullions=0)
    # small south dormer + stone chimney near ridge (historic view)
    B.box("wall", -0.75, 0.75, y0+1.15, y0+2.5, 4.55, 5.95)
    B.gable(-0.85, 0.85, y0+1.05, y0+2.6, 5.95, 6.55, axis="y", over=0.12)
    B.rect([ -0.75, y0+1.15], [0.75, y0+1.15], 0.5, 0.8, 4.8, 5.75, mullions=0)
    B.chimney(-2.9, 0.2, 5.4, 7.5, w=0.65)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Shaw's Best Factory", GERS, B,
        [0.72, 0.64, 0.52, 1], [0.36, 0.42, 0.40, 1], [0.10, 0.28, 0.22, 1],
        EAVE, 7.5,
        "Manual bespoke; NPS Text/Photos PDFs not digitized (PNG placeholder returned) - "
        "sculpted from Historic Montana nomination summary + nomination north-elevation photo "
        "and historic south/east view, both viewed. 1890 rubble-stone carriage house/factory on "
        "Overture footprint, steep grey-shingle hip roof, dark-green fascia and centered north "
        "carriage door with segmental-arch 5-pane transom, eave 3.5m ridge 7.3m chimney 7.5m by photo "
        "(Overture ML 3.10m eave cross-check; manifest total 4.76m rejected). West openings inferred. "
        "No generator, no photo textures.",
        texture="stone")
