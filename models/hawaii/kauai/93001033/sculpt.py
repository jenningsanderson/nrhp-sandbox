#!/usr/bin/env python3
"""Hanapepe Town Lot No. 18, Hanapepe Rd W of Ko Rd (former pool hall, built
1928/1926). Nomination Section 7: one-story single-wall vertical
tongue-and-groove building on the main road; tall false front stepping back
with the lot; accumulation of structures - front pool hall plus small
buildings attached at rear under a corrugated-metal shed roof; facade above
the sidewalk awning in two horizontal sections (lower about twice the upper)
with a small horizontal overhang between, upper reading as frieze/cornice;
lower facade: left a single door with a large four-paned window each side,
right two-thirds an ABABA rhythm of windows and paired five-paneled doors
with transoms, large windows lattice-covered; interior open space about
30x50 ft; each side elevation two 6/6 windows and a slatted window; rear
attached buildings of salvaged material, no regular window treatment.
Photo (1 image, front elevation camera facing north): dark false front,
sloped awning roof over sidewalk, stepped side, slatted frieze band.
Footprint: Overture GERS 94fba371 point-in, 624.8 m2 polygon ~22x31 m - far
larger than the 30x50 ft hall, i.e. it covers hall + rear accumulation and
likely yard. Stage 5 (judge fix, JUDGE.md held 3.00): the hall is sculpted at
its documented size, 9.5 m frontage x 15.2 m deep at the south (road) end
with the ABABA facade at that scale; rear attachments are three distinct
small shed-roof volumes of differing size/height/roof slope behind it, and
the remaining polygon area is left open (yard) instead of being filled.
Hall placement within the oversize polygon is inferred (centred on the road
frontage); sculpt origin = footprint ring vertex-mean anchor, never the
NRHP point."""
import math, sys
from pathlib import Path
REF="93001033"; NAME="Hanapepe Town Lot No. 18"; GERS="94fba371-884f-46bc-9849-30ed395fdde2"
EAVE=6.8; TOTAL=6.98
WALL=[0.55,0.48,0.38,1]; ROOF=[0.45,0.46,0.47,1]; ACCENT=[0.18,0.20,0.20,1]; TEXTURE="clapboard"
ANCHOR=(-159.587252125,21.9115762375)
FOOTPRINTS=[
 {'gersId': '94fba371-884f-46bc-9849-30ed395fdde2', 'version': 1, 'outline': [[-159.58722, 21.9117097], [-159.5873957, 21.9117131], [-159.587402, 21.9114372], [-159.5871885, 21.911433], [-159.5871878, 21.9114636], [-159.587204, 21.9114639], [-159.5871987, 21.9116945], [-159.5872203, 21.9116949], [-159.58722, 21.9117097]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Frame, footprint_from_wkb, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d4f19881caf263c02bf290ce65e93540f42911f2cbf263c0b4d59b0766e935405c7347ffcbf263c09a5bc6f253e93540cb82893fcaf263c0c37e4fac53e9354087b3113ecaf263c0937eb1ad55e9354093020b60caf263c010fcb9b255e935401e98ed54caf263c06d718dcf64e9354084013a82caf263c0146e43d664e93540d4f19881caf263c02bf290ce65e93540",ANCHOR[0],ANCHOR[1])
from manual_lib import Builder

def build():
    B = Builder(PTS)
    # Plan metres x=east, y=north about anchor. Footprint approx
    # x[-15.5,6.6] y[-15.8,15.1]; road/front face is the south wall y=-15.8
    # (photo: camera facing north). Stage 5: hall at documented 30x50 ft
    # scale (9.5 x 15.2 m), rear sheds distinct, rest of polygon open yard.
    F = Frame(0, 0, 0)
    HX0, HX1, HY0, HY1 = -9.25, 0.25, -15.8, -0.6     # hall, 9.5 x 15.2 m
    # --- hall mass + two-section false front with ledge/cornice ---
    F.walls(B, HX0, HX1, HY0, HY1, 4.4, mat="wall")
    F.gable(B, HX0, HX1, HY0, HY1, 4.4, 5.7, axis="v", over=0.3)  # metal roof behind parapet
    F.walls(B, HX0, HX1, -16.05, -15.75, 4.6, mat="wall")         # lower false-front section
    F.walls(B, HX0, HX1, -15.95, -15.7, EAVE, mat="wall", h0=4.85)  # frieze section, set back
    F.slab(B, HX0 - 0.2, HX1 + 0.2, -16.35, -15.55, 4.6, 4.85, mat="trim")   # overhang ledge
    F.slab(B, HX0 - 0.2, HX1 + 0.2, -16.1, -15.5, EAVE, TOTAL, mat="trim")   # cornice cap
    # slatted frieze (photo: railed/slatted band in the upper section)
    a, b = F.seg(HX0, -16.02, HX1, -16.02)
    B.strip(a, b, 5.02, 5.16, "trim", 0.04)
    B.strip(a, b, 6.5, 6.64, "trim", 0.04)
    x = HX0 + 0.45
    while x < HX1 - 0.2:
        F.box_at(B, x, -16.04, 0.09, 0.09, 5.05, 6.6, mat="trim")
        x += 0.55
    # stepped side parapets stepping down to the rear (photo side elevation)
    for x0, x1 in [(HX0 - 0.25, HX0 + 0.05), (HX1 - 0.05, HX1 + 0.25)]:
        F.walls(B, x0, x1, HY0, -8.0, 5.6, mat="wall", h0=4.4)
        F.walls(B, x0, x1, -8.0, HY1, 4.9, mat="wall", h0=4.4)
    # --- rear accumulation: three distinct small shed-roof volumes ---
    # (differing footprints, heights and roof slopes; gaps between them and
    # the hall read as separate salvaged-material structures, yard around)
    sheds = [(-9.0, -3.0, -0.2, 6.4, 3.5, 3.2, 3.9),     # shed A, roof rises north
             (-1.8, 3.6, 2.2, 8.6, 3.1, 3.45, 2.8),     # shed B, offset east, falls north
             (-8.2, -3.8, 8.0, 12.6, 2.8, 2.55, 3.15)]  # shed C, smaller, far rear
    for x0, x1, y0, y1, h, h_lo, h_hi in sheds:
        F.walls(B, x0, x1, y0, y1, h, mat="wall")
        F.shed(B, x0, x1, y0, y1, h_lo, h_hi, over=0.3)  # corrugated shed roof
    # awning roof over the sidewalk (unsupported pent roof), hall width only
    F.quad3(B, [(HX0 - 0.2, -18.0, 2.95), (HX1 + 0.2, -18.0, 2.95),
                (HX1 + 0.2, -15.95, 3.75), (HX0 - 0.2, -15.95, 3.75)], "roof")
    F.box_at(B, (HX0 + HX1) / 2, -17.95, 9.9, 0.18, 2.78, 2.98, mat="trim")  # awning edge beam
    # --- lower facade at hall scale: left door + four-paned windows,
    # right two-thirds ABABA windows / paired five-panel doors + transoms ---
    a, b = F.seg(HX0, -16.1, HX1, -16.1)
    def t(x): return (x - HX0) / (HX1 - HX0)
    B.door(a, b, t(-7.68), 1.05, 0.12, 2.55)
    for x in (-8.72, -6.64):
        B.rect(a, b, t(x), 0.9, 0.85, 2.75, mullions=1)       # four-paned
    for x in (-5.45, -2.91, -0.37):
        B.rect(a, b, t(x), 0.95, 0.8, 2.8, mullions=1)        # ABABA windows
    for x in (-4.18, -1.64):
        B.door(a, b, t(x), 1.15, 0.12, 2.6, double=True)      # paired doors + transom
    # lattice screens proud of the large front windows
    a, b = F.seg(HX0, -16.18, HX1, -16.18)
    for x in (-8.72, -6.64, -5.45, -2.91, -0.37):
        B.rect(a, b, t(x), 1.05, 0.72, 2.88, mat="accent", mullions=3)
    # side elevations: two 6/6 windows and a slatted window each
    for x in (HX0 - 0.05, HX1 + 0.05):
        a, b = F.seg(x, -14.5, x, -1.8)
        for tt in (0.2, 0.52):
            B.rect(a, b, tt, 1.05, 1.15, 2.75)
        B.rect(a, b, 0.84, 0.85, 1.5, 2.6, mullions=3)        # slatted
    # rear sheds: irregular small openings, no regular treatment
    a, b = F.seg(-9.05, 0.5, -9.05, 6.0)                       # shed A west
    for tt in (0.3, 0.75):
        B.rect(a, b, tt, 0.9, 1.3, 2.4)
    a, b = F.seg(3.65, 2.8, 3.65, 8.2)                         # shed B east
    B.door(a, b, 0.35, 1.0, 0.1, 2.3)
    B.rect(a, b, 0.78, 0.85, 1.35, 2.35)
    a, b = F.seg(-8.25, 8.6, -8.25, 12.2)                      # shed C west
    B.rect(a, b, 0.5, 0.8, 1.25, 2.2)
    a, b = F.seg(-7.8, 12.65, -4.2, 12.65)                     # shed C north
    B.door(a, b, 0.5, 0.95, 0.1, 2.2)
    F.band(B, HX0, HX1, HY0, HY1, 0, 0.4, mat="trim", off=0.06)  # foundation skirt
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story false front to 6.8m; 9.5x15.2m hall (30x50ft) at road end; three distinct rear shed volumes, rest of oversize polygon left open.")
def main():
    B=build()
    print(REF,write_model(SPEC,B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
