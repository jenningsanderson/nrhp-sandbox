#!/usr/bin/env python3
"""MANUAL bespoke model: Sanders County Jail (86002774), Thompson Falls.

Read Section 7 (state inventory form) + Photos PDF pp.1-2.
Evidence: "two story, square brick building constructed on a stone and
mortar foundation with an asphalt-shingled, shallow hip roof." "west
elevation has a slightly off-center door, which is flanked to the north by
a 2/1 double hung window with a concrete sill and brick jack arch. To the
south of the entrance are two 1/1 double hung windows... second story has
an identical fenestration, but the windows have 2/2 sash... flat brick
lintels. All of the windows and the door are covered by iron bars. The
cornice features decorative brick corbeling which extends around the
entire structure. A wooden sign for the Thompson Falls Historical Society
is attached to the wall adjacent to the door." "rear (east) elevation is
identical to the front facade. The south elevation has two casement
windows (1979) on the first floor with a 1/1 double hung window on the
second story." "former main entrance on the north side has a central door
with transom and brick jack arch placed within a two story projecting
pavilion... flanked on each side by a 2/2 double hung window... Above the
entrance on the second story is a 1/1 double hung window... flanked by a
1/1... Above the cornice, the pavilion has a corbeled, recessed brick
panel and stepped parapet."
Photo p.1 (caption p.2: "looking north", Sep 1985): square 2-story brick
block, corbeled cornice, shallow hip, door left-of-center with sign plaque
beside it, barred ground windows (1 + door + 2), 3 upper windows, small
roof vent. NOTE direction conflict: photographed facade matches the text's
WEST elevation (door/sign/bar pattern), not the south elevation the caption
implies; modeled as west per text, conflict flagged.
FOOTPRINT MISMATCH (major): manifest GERS polygon is 35.1x18.4 m,
provisional/low confidence -- not this square jail (photo-proportioned
~11x11 m); likely a courthouse/complex polygon. Model is the documented
jail at 11x11 m centered at origin, north pavilion +y, and must NOT be
map-placed on that footprint until coordinator rematches. ML height 4.89
rejected. No generator, no photo textures.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, P, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0901ee08-6fe2-4d7c-b571-21555f956355','version':2,
  'outline':[[-115.3502849,47.5950107],[-115.3505211,47.5950559],[-115.3506498,47.5947504],[-115.3504136,47.5947051],[-115.3502849,47.5950107]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86002774", "0901ee08-6fe2-4d7c-b571-21555f956355"
EAVE, TOP = 7.15, 8.2
H = 5.5  # half-width: 11x11 m square

def build():
    pts, _ = footprint(GERS)  # provenance only; polygon is NOT the jail (above)
    B = Builder([[-H, -H], [H, -H], [H, H], [-H, H]]); g = B.g
    west = ([-H, H], [-H, -H]); east = ([H, -H], [H, H])
    south = ([-H, -H], [H, -H]); north = ([H, H], [-H, H])
    for a, b in (west, east, south, north):
        B.wall(a, b, 0.65, "trim")                 # stone + mortar foundation
        B.wall(a, b, 6.7, "wall", 0.65)
        B.strip(a, b, 6.7, 6.92, "wall", 0.14)     # corbeled cornice steps
        B.strip(a, b, 6.92, EAVE, "wall", 0.26)
        B.strip(a, b, 6.58, 6.7, "accent", 0.1)  # corbel shadow line
        B.strip(a, b, EAVE - 0.06, EAVE + 0.06, "trim", 0.3)
    B.hip(-H, H, -H, H, EAVE, TOP, inset=3.4, over=0.32)  # shallow hip
    B.box("accent", -0.35, 0.15, -0.35, 0.35, TOP - 0.2, TOP + 0.35)  # roof vent (p.1)
    B.box("trim", -0.47, 0.27, -0.47, 0.47, TOP + 0.35, TOP + 0.47)

    def barred(a, b, t, h0=1.35, h1=3.15, w=0.95):
        B.rect(a, b, t, w, h0, h1, mullions=0)
        # iron bars
        n, L = B.outward(a, b)
        for k in (-0.3, -0.1, 0.1, 0.3):
            B.poly(a, b, t + k / L, 0.055, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.11)
        B.poly(a, b, t, w + 0.3, [(-.5, h1 + 0.05), (.5, h1 + 0.05),
                                  (.5, h1 + 0.3), (-.5, h1 + 0.3)], "trim", 0.07)  # jack arch/lintel

    # west facade (p.1): door y=+1.2 (north of center), 1 window N, 2 S
    a, b = west  # t: 0 at y=+H (north) -> 1 at y=-H
    def tw(y): return (H - y) / (2 * H)
    B.door(a, b, tw(1.2), w=1.05, h0=0.35, h1=2.85, transom=False)
    B.poly(a, b, tw(2.35), 0.85, [(-.5, 1.7), (.5, 1.7), (.5, 2.5), (-.5, 2.5)], "trim", 0.09)  # sign
    barred(a, b, tw(3.9)); barred(a, b, tw(-1.1)); barred(a, b, tw(-3.7))
    for y in (3.7, 0.7, -2.9): barred(a, b, tw(y), 4.25, 6.05)
    B.steps(a, b, tw(1.2), w=1.6, top=0.35, n=2)
    # east rear identical to front (text)
    a, b = east
    def te(y): return (y + H) / (2 * H)
    B.door(a, b, te(1.2), w=1.05, h0=0.35, h1=2.85, transom=False)
    barred(a, b, te(3.9)); barred(a, b, te(-1.1)); barred(a, b, te(-3.7))
    for y in (3.7, 0.7, -2.9): barred(a, b, te(y), 4.25, 6.05)
    # south: two 1979 casements ground, one 1/1 upper
    a, b = south
    B.rect(a, b, 0.32, 1.25, 1.35, 3.0, mullions=1)
    B.rect(a, b, 0.68, 1.25, 1.35, 3.0, mullions=1)
    barred(a, b, 0.5, 4.25, 6.05)

    # north projecting pavilion (text only, unseen in photo)
    px0, px1, py1 = -2.3, 2.3, H + 1.45
    pav = [([px0, py1], [px1, py1]), ([px1, py1], [px1, H]), ([px0, H], [px0, py1])]
    for a, b in pav:
        B.wall(a, b, 0.65, "trim"); B.wall(a, b, 7.45, "wall", 0.65)
        B.strip(a, b, 7.45, 7.72, "wall", 0.16)     # corbeled panel band
    # stepped parapet
    B.box("wall", px0, px1, py1 - 0.35, py1 + 0.08, 7.72, 8.05)
    B.box("wall", -1.15, 1.15, py1 - 0.35, py1 + 0.08, 8.05, 8.42)
    B.box("trim", -1.3, 1.3, py1 - 0.42, py1 + 0.15, 8.42, 8.56)
    B.box("roof", px0, px1, H, py1, 7.3, 7.45)
    a, b = pav[0]
    B.door(a, b, 0.5, w=1.15, h0=0.35, h1=2.8)      # door + transom
    barred(a, b, 0.18); barred(a, b, 0.82)
    barred(a, b, 0.5, 4.25, 6.05); barred(a, b, 0.16, 4.25, 6.05); barred(a, b, 0.84, 4.25, 6.05)
    B.steps(a, b, 0.5, w=1.9, top=0.35, n=2)
    # north wall windows flanking pavilion
    a, b = north
    barred(a, b, 0.12, 4.25, 6.05); barred(a, b, 0.88, 4.25, 6.05)
    barred(a, b, 0.12); barred(a, b, 0.88)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sanders County Jail", GERS, B,
                [0.60, 0.40, 0.31, 1], [0.30, 0.29, 0.28, 1], [0.13, 0.14, 0.15, 1],
                EAVE, 8.56,
                "Manual bespoke from Section 7 + Photos p.1 viewed. FOOTPRINT MISMATCH (major): GERS polygon "
                "35.1x18.4m provisional/low is not this square jail; model is documented jail at photo-proportioned "
                "11x11m centered at origin and must not be map-placed on that footprint until rematched. Two-story "
                "square brick, stone foundation, shallow asphalt hip, corbeled cornice, iron-barred windows/door, "
                "off-center west door + Historical Society sign, north 2-story projecting pavilion with stepped "
                "parapet (text only), east rear identical, south 1979 casements. Photo caption 'looking north' "
                "conflicts with text west-elevation pattern; modeled as west. Eave 7.15/hip 8.2m by photo (ML 4.89 "
                "rejected). No generic generator, no photo textures.",
                texture="brick")
