#!/usr/bin/env python3
"""Linn, R. N., House (86001622). Evidence: Single-story U-shaped Hawaiian-style cottage (second story underneath on hillside), double-pitched hip roof, shingle siding, overhanging eaves with carved exposed rafters, screened attic ventilators under eaves, paired 8-light casements in wings, right-of-centre oriental entry in main centre bay, large rear picture window flanked by 1x1 sash, moongate dining nook. Photo 1 of 1 viewed (looking SE at front elevation).
Local frame u at 65 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "86001622"; NAME = "Linn, R. N., House"
GERS = "9f598b83-da38-44c6-99f4-b0cfca931096"
FOOTPRINTS=[
 {'gersId': '9f598b83-da38-44c6-99f4-b0cfca931096', 'version': 4, 'outline': [[-157.824002, 21.305075], [-157.824112, 21.305121], [-157.824103, 21.30514], [-157.82422, 21.305189], [-157.824297, 21.305032], [-157.82407, 21.304936], [-157.824002, 21.305075]]},
]
ANG = 65; EAVE = 3.4; TOTAL = 6.3
WALL = [0.86, 0.83, 0.74, 1]; ROOF = [0.55, 0.53, 0.48, 1]
ACCENT = [0.16, 0.2, 0.2, 1]; TEXTURE = "shingle"
ANCHOR = (-157.824134, 21.30508216666667)
WKB = "01030000000100000007000000d63a71395eba63c0c3d32b65194e3540b80721205fba63c0a452ec681c4e35402331410d5fba63c092b3b0a71d4e3540b1169f0260ba63c05419c6dd204e35401c261aa460ba63c0c53bc093164e3540ac730cc85eba63c0815f2349104e3540d63a71395eba63c0c3d32b65194e3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def double_hip(s, u0, u1, v0, v1, eave, bh, top, over=0.9, bi=0.55, ri=2.4):
    """Hawaiian double-pitched hip: flared shallow lower tier (frustum from
    deep eaves to the pitch break) + steep upper hip."""
    o = (u0-over, u1+over, v0-over, v1+over)
    i = (u0+bi, u1-bi, v0+bi, v1-bi)
    for a, b, c, d in [((o[0],o[2]),(o[1],o[2]),(i[1],i[2]),(i[0],i[2])),
                       ((o[1],o[3]),(o[0],o[3]),(i[0],i[3]),(i[1],i[3])),
                       ((o[1],o[2]),(o[1],o[3]),(i[1],i[3]),(i[1],i[2])),
                       ((o[0],o[3]),(o[0],o[2]),(i[0],i[2]),(i[0],i[3]))]:
        s.B.roof_quad("roof", (s.T(*a), eave), (s.T(*b), eave),
                      (s.T(*c), bh), (s.T(*d), bh))
    s.roof_hip(i[0], i[1], i[2], i[3], bh, top, inset=ri, over=0.14)


def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: U opening west (u-), single storey ON GRADE at the front
    # (Photo 1/text); second storey only underneath the centre block on the
    # downhill (east/rear) side, extent inferred. Grade slab masks the
    # lower level on the street/court side.
    s.walls(-2,7.2,-6,6,-2.5,0)                      # lower storey, centre only
    s.box(-12.7,-1.9,-6.0,6.0,-0.16,0,"trim")        # court grade surface only, between the wings
    s.walls(-12.2,2,6,13.0,0,EAVE)                   # north (mauka) wing
    s.walls(-12.2,2,-12.8,-6,0,EAVE)                 # south (makai) wing
    s.walls(-2,7.2,-6,6,0,EAVE)                      # centre living/dining/sun block
    # One clean double-pitched hip per block: flared lower tier, steep upper.
    for (a,b,c,d,top) in ((-12.2,2,6,13.0,5.9),(-12.2,2,-12.8,-6,5.9),
                          (-2,7.2,-6,6,TOTAL)):
        double_hip(s,a,b,c,d,EAVE,EAVE+0.75,top,over=0.65,ri=2.3)  # tighter eaves: wings/centre read as separate hips
    # Openings: paired casements in wing ends/sides, oriental entry, rear picture window
    # Tall grouped 8-light casements on the wing fronts (Photo 1: four-light
    # group on the projecting wing, tall band on the other).
    for seg in (((-12.2,6),(-12.2,13.0)),((-12.2,-12.8),(-12.2,-6))):
        for t in (0.24,0.5,0.76): s.win(seg,t,0.95,0.85,2.95)
    for seg in (((-12.2,13.0),(2,13.0)),((2,-12.8),(-12.2,-12.8))):
        for t in (0.22,0.38,0.62,0.78): s.win(seg,t,0.95,0.85,2.95)  # paired casements
    # Right-of-centre oriental entry in the centre bay, at grade, with
    # flanking pilasters and a lintel (doorway rendered in oriental manner).
    entry=((-2,6),(-2,-6))
    s.win(entry,0.38,1.3,0.05,2.75,"door")
    s.win(entry,0.72,1.7,0.95,2.9)
    for v in (0.65,2.75):
        s.box(-2.22,-1.98,v-0.14,v+0.14,0,3.05,"trim")
    s.box(-2.26,-1.94,0.35,3.05,2.82,3.08,"trim")   # entry lintel
    rear=((7.2,-6),(7.2,6)); s.win(rear,0.5,3.2,0.95,3.0)  # rear picture window
    s.win(rear,0.15,0.9,1.05,2.9); s.win(rear,0.85,0.9,1.05,2.9)  # flanking 1x1 sash
    for t in (0.28,0.52,0.76): s.win(rear,t,1.0,-1.9,-0.6)  # lower-storey (downhill) windows
    # Materials/refinement: ventilator band under eaves, rafter brackets, trim
    # Screened attic ventilators: subtle light band + small screened vents,
    # not black bands; carved exposed rafter ends under the deep eaves.
    for (a,b,c,d) in ((-12.2,2,6,13.0),(-12.2,2,-12.8,-6),(-2,7.2,-6,6)):
        s.band(a,b,c,d,EAVE-0.34,EAVE-0.1,mat="trim",off=0.05)
    for u in (-10,-7,-4,-1):
        s.box(u-0.35,u+0.35,12.98,13.1,EAVE-0.32,EAVE-0.12,"accent")
        s.box(u-0.35,u+0.35,-12.9,-12.78,EAVE-0.32,EAVE-0.12,"accent")
    s.brackets(((-12.2,13.0),(2,13.0)),EAVE-0.02,n=12)
    s.brackets(((2,-12.8),(-12.2,-12.8)),EAVE-0.02,n=12)
    s.brackets(((-12.2,6),(-12.2,13.0)),EAVE-0.02,n=6)
    s.brackets(((-12.2,-12.8),(-12.2,-6)),EAVE-0.02,n=6)
    s.band(-2,7.2,-6,6,-2.5,-2.0,mat="accent",off=0.07)  # lower-storey base
    # Shingle-siding coursing + pitch-break fascia on the wing fronts.
    for (a,b,c,d) in ((-12.2,2,6,13.0),(-12.2,2,-12.8,-6)):
        for z in (1.15,2.05): s.band(a,b,c,d,z,z+0.09,mat="trim",off=0.04)
    s.box(-12.98,-12.8,5.6,13.4,EAVE-0.14,EAVE+0.04,"trim")
    s.box(-12.98,-12.8,-13.2,-5.6,EAVE-0.14,EAVE+0.04,"trim")
    s.box(-2.78,-2.6,-6.4,6.4,EAVE-0.14,EAVE+0.04,"trim")  # centre eave fascia
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / total 6.3 m (stage-6 fix); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
