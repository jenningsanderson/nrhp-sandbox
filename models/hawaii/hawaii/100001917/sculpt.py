#!/usr/bin/env python3
"""ILWU Jack Wayne Hall Building (100001917). Evidence: Section 7 + photos in Text PDF viewed (Photos PDF placeholder). Stran Steel Arched Rib 40 Quonset hut 40x100ft, 24.4ft high, totan corrugated cladding on raised concrete foundation, tongue-and-groove stepped-gable false front on highway (south) end with 3 jalousie windows, one-story 40x20ft office at south end with shed roof, green makai (north) end wall with pent awning and basement doors, covered walk Hilo side, covered lanai Waipio side, 2 double doors + 6 pairs 1x1 sash per side wall. Point-in-footprint f7008dd4 (36.3m long incl office+side covers, 19.1m wide incl lanai/walk; Quonset core 12.2m wide modeled v=1.0..13.2). u along length toward makai/north (76 deg), office at u=-21.8, makai end u=14.6."""
import math, sys
from pathlib import Path
REF = "100001917"; NAME = "International Longshore and Warehouse Union (ILWU) Jack Wayne Hall Building"
GERS = "f7008dd4-e945-4a48-a6ae-48ad70bba28a"
FOOTPRINTS=[
 {'gersId': 'f7008dd4-e945-4a48-a6ae-48ad70bba28a', 'version': 1, 'outline': [[-155.4717865, 20.0804216], [-155.4719637, 20.0804621], [-155.4720462, 20.0801433], [-155.471869, 20.0801029], [-155.4718238, 20.0802776], [-155.471742, 20.080259], [-155.4717174, 20.0803539], [-155.4717992, 20.0803726], [-155.4717865, 20.0804216]]},
]
ANG = 76; EAVE = 3.4; TOTAL = 7.44
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.6, 0.63, 0.64, 1]
ACCENT = [0.16, 0.34, 0.26, 1]; TEXTURE = "corrugated"
ANCHOR = (-155.471843475, 20.080299125)
WKB = "01030000000100000009000000388600e0186f63c05ae48d8296143440c60c9e531a6f63c04611082a991434406fe6a1001b6f63c0577e744584143440e15f048d196f63c094d0a79f811434402fcf392e196f63c0f399a2128d143440cac4ad82186f63c0ad3594da8b14344088be164f186f63c0269bbc1292143440edc8a2fa186f63c0977e784c93143440388600e0186f63c05ae48d8296143440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: office block (south) + Quonset arch core + side covers within footprint
    s.walls(-21.8,-15.7,1.0,13.2,0,3.4)  # one-story office, 40x20 ft
    s.roof_shed_u(-21.8,-15.7,1.0,13.2,3.85,3.4,over=0.35,mat="trim")  # pale/white office shed roof
    s.box(-22.05,-21.55,1.0,13.2,0,4.9,"wall")  # false front, main field
    s.box(-22.05,-21.55,3.9,10.3,4.9,6.1,"wall")  # single central raised step (judge stage-5; was 3 tiers)
    # Quonset arch: explicit profile across v (12.2 m span), springing 1.2 m, crown 7.44 m
    prof=[(1.0,1.2),(1.7,3.1),(3.0,4.9),(4.8,6.25),(7.1,7.44),(9.4,6.25),(11.2,4.9),(12.5,3.1),(13.2,1.2)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(-15.7,v0),h0),(s.T(14.6,v0),h0),(s.T(14.6,v1),h1),(s.T(-15.7,v1),h1))
    for u,mat in ((-15.7,"wall"),(14.6,"accent")):  # arch end walls (makai end painted green)
        for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
            s.B.g.triangle(mat,P(s.T(u,7.1),1.2),P(s.T(u,v0),h0),P(s.T(u,v1),h1))
    s.walls(-15.7,14.6,1.0,13.2,0,1.2,sides="EW")  # raised concrete foundation sides (approx via end walls below)
    s.box(-15.7,14.6,0.85,1.15,0,1.2,"trim"); s.box(-15.7,14.6,13.05,13.35,0,1.2,"trim")
    # Hilo covered-walk roof weathered/dark (accent; rust tone not in the
    # 4-material palette), lanai roof silver-grey totan like the arch
    s.roof_shed_v(-14.0,13.5,13.2,16.5,3.55,3.0,over=0.1,mat="accent")
    s.roof_shed_v(-12.0,12.0,-2.6,1.0,2.95,3.5,over=0.1)  # Waipio-side lanai pent roof
    # Openings/features. Side openings are re-seated on the arch profile
    # (judge stage-5 largest discrepancy): each opening plane follows the
    # 40 ft semicircular section (centre v=7.1, r=6.1, centre h=1.34 on the
    # ~4 ft foundation), inset as height rises, never outside the skin.
    def arch_v(h, side):
        if h <= 1.2: return 1.0 if side < 0 else 13.2
        dv = math.sqrt(max(6.1**2 - (h - 1.34)**2, 0.0))
        return 7.1 + side * dv
    def arch_opening(uc, w, h0, h1, side, door=False):
        for mat, ww, a0, a1, off in (("trim", w+0.18, h0-0.06, h1+0.06, 0.035),
                                     ("accent", w, h0, h1, 0.07)):
            pts = [(uc-ww/2, arch_v(a0, side)+side*off, a0),
                   (uc+ww/2, arch_v(a0, side)+side*off, a0),
                   (uc+ww/2, arch_v(a1, side)+side*off, a1),
                   (uc-ww/2, arch_v(a1, side)+side*off, a1)]
            s.B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts])
        # centre mullion + mid rail, also following the arch inset
        for ww, a0, a1 in ((0.07, h0, h1), (w, (h0+h1)/2-0.035, (h0+h1)/2+0.035)):
            pts = [(uc-ww/2, arch_v(a0, side)+side*0.09, a0),
                   (uc+ww/2, arch_v(a0, side)+side*0.09, a0),
                   (uc+ww/2, arch_v(a1, side)+side*0.09, a1),
                   (uc-ww/2, arch_v(a1, side)+side*0.09, a1)]
            s.B.g.quad("trim", *[P(s.T(u, v), h) for u, v, h in pts])
    south=((-21.8,1.0),(-21.8,13.2))
    for t in (0.38,0.50,0.62): s.win(south,t,0.95,5.05,5.85)  # three jalousie windows in central step
    s.box(-22.18,-22.02,3.7,10.5,4.12,4.72,"accent")  # 'ILWU Jack Wayne Hall' sign field
    s.win(south,0.50,2.6,1.0,2.9)  # office picture window, highway side
    # Office side elevations: picture window + flanking sliders + hinged door
    office_hilo=((-21.8,13.2),(-15.7,13.2)); office_waipio=((-15.7,1.0),(-21.8,1.0))
    for seg in (office_hilo, office_waipio):
        s.win(seg,0.52,1.9,1.05,2.75)  # picture window
        s.win(seg,0.28,0.85,1.05,2.75); s.win(seg,0.76,0.85,1.05,2.75)  # flanking sliders
    s.win(office_hilo,0.10,0.95,0.15,2.45,"door")  # hinged entrance door, Hilo side
    for side in (1, -1):  # Hilo / Waipio arch sides
        for t in (0.30,0.72):  # two double doors per side
            arch_opening(-15.7 + 30.3 * t, 1.7, 0.25, 2.75, side, door=True)
        for i in range(6):  # six pairs 1x1 sash per side
            arch_opening(-15.7 + 30.3 * (0.10 + i * 0.16), 1.15, 1.65, 3.05, side)
    makai=((14.6,1.0),(14.6,13.2))
    s.box(14.55,14.72,2.2,11.9,0.05,2.42,"accent")  # recessed basement-door shadow bay under awning
    s.win(makai,0.30,1.7,0.15,2.2,"door"); s.win(makai,0.68,1.7,0.15,2.2,"door")  # basement double doors
    s.win(makai,0.50,0.95,0.15,2.2,"door")
    for t in (0.20,0.40,0.60,0.80):  # four screened louver openings, makai end
        s.win(makai,t,0.8,3.35,4.15)
        v = 1.0 + 12.2 * t
        for h in (3.6,3.85): s.box(14.6,14.72,v-0.42,v+0.42,h,h+0.06,"trim")
    # Covered-walk / lanai 4x4 post rhythm (denser than stage 3)
    for i in range(9):
        u = -13.0 + i * 3.25; s.box(u-0.08,u+0.08,16.17,16.33,0,3.05,"trim")
    for i in range(8):
        u = -11.4 + i * 3.25; s.box(u-0.08,u+0.08,-2.43,-2.27,0,2.98,"trim")
    # Lanai lava-rock low wall + screen slats along the outer edge
    s.box(-12.0,12.0,-2.62,-2.42,0,0.85,"accent")
    for i in range(33):
        u = -11.8 + i * 0.74; s.box(u,u+0.22,-2.56,-2.48,0.85,2.35,"trim")
    s.box(-12.0,12.0,-2.6,-2.44,2.3,2.42,"trim")
    # Materials/refinement
    s.box(-22.2,-21.4,0.8,13.4,4.82,5.0,"trim"); s.box(-22.2,-21.4,3.75,10.45,6.02,6.2,"trim")
    s.roof_shed_u(14.6,16.1,1.6,12.6,3.15,2.55,over=0.05,mat="accent")  # makai pent awning, green
    s.band(-21.8,-15.7,1.0,13.2,0,0.45,mat="trim",off=0.05)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Quonset total 7.44 m (24.4 ft stated); office eave 3.4 m.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held; stage-5 judge fixes applied, re-judge pending; point-in-footprint"}))
