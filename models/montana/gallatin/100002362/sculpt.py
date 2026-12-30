#!/usr/bin/env python3
"""MANUAL bespoke model: Federal Building and US Post Office-Bozeman
(100002362), 1966, New Formalism. Read Section 7 (.cache-nrhp-text/
100002362.txt, Section 7 pp.4-10+). NO photo: no cached Photos PDF; one
cache-miss NPS fetch (sequential, after 2s pause) returned HTTP 200 non-PDF
PNG placeholder (1965 bytes) - sculpted from text only, labeled. No generator.
Evidence: 5-story primary mass fronting Babcock St north + 1-story rectilinear
mail sorting + loading platform rear south; rhythmic fenestration, articulated
precast stone-clad mullions/columns expressing structural grid; CMU base
projecting, polished oxford grey granite veneer + granite coping; 1st floor
nearly wholly glazed full-height milled-aluminum fixed windows between
columns, precast stone belt course cap, pilotis-on-granite-pedestal effect;
floors 2-5 each of ten structural bays subdivided into four by full-height
precast mullions, single-light tinted windows, spandrels smooth medium
ironspot buff brick running bond; ~71ft to flat roof behind shallow parapet
precast coping projecting, mechanical penthouse +16ft same palette, adjoining
east unglazed terra cotta block screen wall w/ precast columns/mullions;
north entry ensemble: two entrances (post office east, federal lobby west),
academy grey granite panel between w/ 8in reveal, aluminum Great Seal
castings flanking 'Federal Building'/'United States Post Office' letters,
inset datestone, cantilevered concrete canopy w/ two interior voids + lights;
west/east sides continue grid, central-bay single-leaf entries (west w/
transom+sidelight, east full-height door), east southern bay unfenestrated
(stair) mullions maintained; rear south main 10 bays, unfenestrated stair/
elevator/restroom bays at west+east ends, solar array at western stair core;
sorting belt course continues, loading platform brick wing walls E/W,
projecting steel-frame roof on I-beam + lally columns, concrete stairs/ramp/
lift-gate, double-leaf entry east + single west, two observation portals.
FOOTPRINT: Overture/OSM polygon main x-37.18..31.87, y-13.1..17.9 with SW
notch (x<-29.95 only to y=-2.06) + sorting protrusion only x-5.26..25.5,
y-22.97..-13.1. Text implies sorting complements both side elevations
(fuller width) - FLAGGED mismatch, built per footprint. Penthouse/screen/
solar positions inferred (no photo). Heights text: parapet 71ft=21.64m,
penthouse top 87ft=26.52m (Overture 18.6 rejected). x=east,y=north.
Materials mapping (4-mat writer): wall=buff brick spandrel, trim=precast
stone, roof=oxford grey granite/roof, accent=solar-grey tinted glass.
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
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_common import Builder, footprint, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'2f054f65-0b9e-4421-96e2-8e8c29f09598','version':1,
  'outline':[[-111.0360104,45.6781205],[-111.0368964,45.6781178],[-111.0368953,45.67794],[-111.0368035,45.6779403],[-111.0368028,45.6778366],[-111.0364866,45.6778376],[-111.0364861,45.6777508],[-111.0360906,45.6777519],[-111.0360912,45.6778404],[-111.0360087,45.6778407],[-111.0360104,45.6781205]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import plain_texture
import build_nrhp_models as bm
REF, GERS = "100002362", "2f054f65-0b9e-4421-96e2-8e8c29f09598"
pts, _ = footprint(GERS); B = Builder(pts)
PARAPET, PENT = 21.64, 26.52
FLOOR1, FH = 5.0, (PARAPET-5.0)/4   # belt at 5.0, floors 2-5 each 4.16
class F:
    def __init__(self, a, b, ref):
        self.a, self.b, self.ref = list(a), list(b), tuple(ref)
        self.L = math.hypot(b[0]-a[0], b[1]-a[1])
    def rect(self, s, w, h0, h1, mat="accent", off=0.08): B.rect(self.a, self.b, s/self.L, w, h0, h1, mat, off, self.ref)
    def strip(self, h0, h1, mat="trim", off=0.12): B.strip(self.a, self.b, h0, h1, mat, off, self.ref)
    def grid(self, nbays, skip_bays=(), entry_bay=None):
        """1st-floor glazing + floors2-5: nbays structural x4 sub-bays."""
        bw = self.L/nbays
        self.strip(0, 0.95, "roof", 0.16)          # granite pedestal base
        self.strip(0.95, 1.12, "trim", 0.20)       # granite coping
        self.rect(self.L/2, self.L, 1.12, 4.62, "accent", 0.05)   # glazed 1st floor
        self.strip(4.62, FLOOR1, "trim", 0.18)     # precast belt course
        for i in range(nbays+1):                   # structural columns full height
            self.rect(i*bw, 0.72, 0.95, PARAPET, "trim", 0.14)
        for i in range(nbays):
            for k in range(1, 4):                  # precast mullions subdiv 4
                self.rect(i*bw + k*bw/4, 0.40, FLOOR1, PARAPET, "trim", 0.11)
            if i in skip_bays: continue
            for fl in range(4):
                h0 = FLOOR1 + fl*FH
                for k in range(4):
                    s = i*bw + (k+0.5)*bw/4
                    self.rect(s, bw/4-0.58, h0+1.05, h0+FH-0.38, "accent", 0.07)
        self.strip(PARAPET-0.42, PARAPET, "trim", 0.20)  # parapet coping
        if entry_bay is not None:
            s = (entry_bay+0.5)*bw
            self.rect(s, 1.25, 0.95, 3.85, "trim", 0.10)
            self.rect(s, 1.02, 0.95, 3.65, "accent", 0.13)
            self.rect(s, 1.02, 3.25, 3.65, "trim", 0.15)  # transom bar
def box(x0, x1, y0, y1, h1, mat="wall", h0=0.0):
    c = ((x0+x1)/2, (y0+y1)/2); cs = [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for i in range(4): B.wall(list(cs[i]), list(cs[(i+1)%4]), h1, mat, h0, 0.0, c)
    B.roof_slab([list(p) for p in cs], h1-0.06, "roof")
def build():
    # main mass per footprint incl SW notch: two boxes
    box(-37.18, 31.87, -2.06, 17.9, PARAPET)        # north slab full width
    box(-29.95, 31.87, -13.13, -2.06, PARAPET)      # south slab (notch SW)
    north = F((-37.18,17.9),(31.87,17.9),(-2,2)); north.grid(10)
    # north entry ensemble center: granite panel, 2 doors, seals, letters, canopy
    cx = -2.65
    north.rect(cx+37.18, 9.5, 0.95, 4.62, "roof", 0.09)
    for dx in (-3.1, 3.1):
        north.rect(cx+dx+37.18, 1.9, 0.95, 3.9, "trim", 0.12)
        north.rect(cx+dx+37.18, 1.65, 0.95, 3.7, "accent", 0.15)
        north.rect(cx+dx+37.18, 0.08, 0.95, 3.7, "trim", 0.17)
    for dx in (-1.55, 1.55):  # Great Seal castings (discs)
        B.disc(north.a, north.b, (cx+dx+37.18)/north.L, 0.95, 3.55, "trim", 0.14, ref=north.ref)
    for i, w in enumerate((3.6, 4.4)):  # affixed letter lines (bars, no text texture)
        north.rect(cx+37.18, w, 2.72-i*0.42, 2.92-i*0.42, "trim", 0.14)
    north.rect(cx+37.18, 1.5, 1.25, 2.0, "trim", 0.13)   # datestone
    B.box_at([cx, 19.55], [13.0, 0.45, 3.4], 4.5, mat="trim")  # cantilever canopy
    for dx in (-3.4, 3.4):  # canopy voids (dark insets)
        B.box_at([cx+dx, 18.55], [2.6, 0.42, 1.1], 4.45, mat="accent")
    for i in range(8):  # inset canopy lights
        B.box_at([cx-4.9+i*1.4, 19.9], [0.34, 0.1, 0.34], 4.22, mat="accent")
    # east side: 5 bays, central entry, southern bay unfenestrated upper
    east = F((31.87,17.9),(31.87,-13.13),(0,2)); east.grid(5, skip_bays=(4,), entry_bay=2)
    # west side segments: north slab west face (3 bays, central entry) + step + recessed face
    west = F((-37.18,-2.06),(-37.18,17.9),(0,2)); west.grid(3, entry_bay=1)
    step = F((-29.95,-2.06),(-37.18,-2.06),(-20,5)); step.grid(1, skip_bays=(0,))
    west2 = F((-29.95,-13.13),(-29.95,-2.06),(-10,-5)); west2.grid(2)
    # rear south main: 10 bays approx over x-29.95..31.87, end bays unfenestrated
    south = F((31.87,-13.13),(-29.95,-13.13),(0,2)); south.grid(9, skip_bays=(0,8))
    # 1-story mail sorting per footprint protrusion
    box(-5.26, 25.5, -22.97, -13.13, FLOOR1)
    sf = F((25.5,-22.97),(-5.26,-22.97),(10,-16))
    sf.strip(0,0.95,"roof",0.16); sf.strip(4.62,FLOOR1,"trim",0.18)
    sf.rect(15.38, 30.76, 1.12, 4.62, "wall", 0.05)
    for i in range(7): sf.rect(1.2+i*4.7, 0.5, 0.95, FLOOR1, "trim", 0.13)
    for s in (6.5, 12.0, 17.5, 23.0): sf.rect(s, 2.6, 1.6, 3.9, "accent", 0.08)
    for s in (10.5, 20.0):  # observation portals
        B.disc(sf.a, sf.b, s/sf.L, 0.55, 4.15, "accent", 0.10, ref=sf.ref)
    sf.rect(3.2, 1.9, 0.95, 3.7, "accent", 0.11)     # double-leaf entry east (s from east)
    sf.rect(27.6, 1.05, 0.95, 3.7, "accent", 0.11)   # single entry west
    for a, b, r in [((-5.26,-13.13),(-5.26,-22.97),(10,-16)), ((25.5,-22.97),(25.5,-13.13),(10,-16))]:
        f = F(a,b,r); f.strip(0,0.95,"roof",0.16); f.strip(4.62,FLOOR1,"trim",0.18)
        f.rect(f.L/2, f.L, 1.12, 4.62, "wall", 0.05)
        for s in (2.6, 5.4, 8.2): f.rect(s, 1.7, 1.6, 3.9, "accent", 0.08)
    # loading platform within southern strip: wing walls, steel canopy, lally columns
    B.box_at([10.1,-21.7], [29.0,1.1,2.5], 0.55, mat="trim")
    for x in (-4.6, 24.9): B.box_at([x,-21.7], [0.55,4.4,2.6], 2.2, mat="wall")  # brick wing walls
    B.box_at([10.1,-21.55], [29.6,0.28,2.9], 4.55, mat="roof")                  # steel-frame roof
    B.box_at([10.1,-22.95], [29.6,0.5,0.35], 4.3, mat="accent")                 # I-beam
    for i in range(7):
        p = [-2.5+i*4.2, -22.8]; B.column(p, 0.11, 1.1, 4.42, mat="accent")
    B.steps(sf.a, sf.b, 15.38/sf.L, w=3.2, top=1.1, nsteps=4, ref=sf.ref)
    # penthouse (inferred west-central) + terra cotta screen east of it
    box(-21, 1, -6.5, 6.5, PENT, h0=PARAPET)
    pf = F((-21,6.5),(1,6.5),(-10,0))
    pf.rect(11, 22, PARAPET+0.6, PENT-0.5, "trim", 0.06)
    for i in range(8): pf.rect(2.0+i*2.6, 1.5, PARAPET+1.6, PENT-1.1, "accent", 0.10)
    pf.strip(PENT-0.45, PENT, "trim", 0.16)
    ps = F((1,-6.5),(-21,-6.5),(-10,0)); ps.rect(11,22,PARAPET+0.6,PENT-0.5,"trim",0.06)
    for i in range(8): ps.rect(2.0+i*2.6, 1.5, PARAPET+1.6, PENT-1.1, "accent", 0.10)
    box(3.5, 19, -6.5, 6.5, PENT-0.9, mat="wall", h0=PARAPET)  # screen wall block
    scf = F((3.5,6.5),(19,6.5),(11,0))
    for i in range(9): scf.rect(0.9+i*1.8, 0.34, PARAPET, PENT-0.9, "trim", 0.13)
    for r in range(4):
        for i in range(8): scf.rect(1.8+i*1.8, 1.15, PARAPET+0.75+r*1.02, PARAPET+1.45+r*1.02, "accent", 0.09)
    scs = F((19,-6.5),(3.5,-6.5),(11,0))
    for i in range(9): scs.rect(0.9+i*1.8, 0.34, PARAPET, PENT-0.9, "trim", 0.13)
    for r in range(4):
        for i in range(8): scs.rect(1.8+i*1.8, 1.15, PARAPET+0.75+r*1.02, PARAPET+1.45+r*1.02, "accent", 0.09)
    # solar array at western stair core (south roof, inferred tilt panel)
    B.g.quad("accent", [-27,PARAPET+1.5,11.5],[-19,PARAPET+1.5,11.5],[-19,PARAPET+0.55,8.0],[-27,PARAPET+0.55,8.0], u=3, v=2)
    return B
def main():
    model = {"slug": REF, "name": "Federal Building and US Post Office-Bozeman", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "No NRHP photo (Photos PDF non-PDF placeholder) - text only", "photoPage": "", "photoPdfPage": 1,
             "wallColor": [0.76,0.66,0.52,1], "roofColor": [0.42,0.44,0.46,1], "accentColor": [0.24,0.30,0.34,1],
             "eaveHeightM": PARAPET, "totalHeightM": PENT,
             "heightNote": "Manual text-only model (no usable NRHP photo); parapet 71ft=21.64m, penthouse 87ft=26.52m per Section 7 (Overture 18.6 rejected); 10 structural bays x4 sub-bays floors2-5, glazed 1st floor, granite base. Sorting protrusion per footprint (narrower than text implies) flagged; penthouse/screen positions inferred."}
    bm.facade_texture = plain_texture("brick"); bm.OUT = ROOT/"public/models/montana"
    r = bm.write_gltf(model, build().g, b""); print(REF, r); return r
if __name__ == "__main__": main()
