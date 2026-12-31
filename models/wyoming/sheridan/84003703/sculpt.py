#!/usr/bin/env python3
"""Wissler, Susan, House, 406 Main St, Dayton (84003703).
Evidence: nomination Section 7 and July 1983 Photos (front) viewed.
1885 frame false-front commercial building, 1.5/2 storeys, grey
shiplap siding, gable roof hidden by frame facade, large storefront
windows flanking a central entry with sidelights, two original
double-hung upper windows with later shutters, small one-storey
shed-roofed rear addition, rock foundation since sided over.
Match REASSIGNED + MERGED footprint: NRHP point sits 187 m south of
the Overture/OSM footprint named 'Susan Wissler House' (45241aa0,
135.2 m2); nearest candidates there (69.7/337.4 m2) have no name or
address convergence. The named footprint is beside 408 Main St
(Dayton Mercantile, adjacent address), supporting the northern site.
Its outline is a merged Main St row: the modelled west unit
(7.3 x 7.2 m + rear shed leg) matches the photo width and the
documented rear addition; the 10.4 m east block is a neighbour and
is NOT modelled. Segment identity provisional, anchor unverified.
u=east, v=north, front faces south. No arguments."""
FOOTPRINTS=[
 {'gersId': '45241aa0-728f-4203-8de2-4b38ea1bc6ca', 'version': 1, 'outline': [[-107.263067, 44.8759195], [-107.2631445, 44.8759193], [-107.2631442, 44.8758685], [-107.2631154, 44.8758685], [-107.2631152, 44.8758389], [-107.2630229, 44.8758391], [-107.263023, 44.8758489], [-107.2628914, 44.8758493], [-107.2628917, 44.875904], [-107.2630669, 44.8759035], [-107.263067, 44.8759195]]},
]
import math, sys
from pathlib import Path

REF = "84003703"; NAME = "Wissler, Susan, House"
GERS = "45241aa0-728f-4203-8de2-4b38ea1bc6ca"
ANG = 0; EAVE = 5.7; TOTAL = 7.3
WALL = [0.67, 0.68, 0.65, 1]; ROOF = [0.37, 0.34, 0.31, 1]
ACCENT = [0.15, 0.20, 0.16, 1]; TEXTURE = "clapboard"  # accent=shutters/door, distinct from roof
ANCHOR = (-107.26304822, 44.87587595)
WKB = "0103000000010000000b0000000a6af816d6d05ac0df3653211e704640d367075cd7d05ac0b5b7a51f1e7046407448c55ad7d05ac05d8c81751c704640bc84f9e1d6d05ac05d8c81751c70464027c522e1d6d05ac04508347d1b7046405766005ed5d05ac06f87e17e1b70464022c66b5ed5d05ac069de16d11b70464094597336d3d05ac0bcdc71d41b704640f378b537d3d05ac0c1374d9f1d7046403f0a8d16d6d05ac0d9791b9b1d7046400a6af816d6d05ac0df3653211e704640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    s.B.c = s.T(-1.6, -0.5)
    # Stage 5 (judge fixes 2-5): west unit of the merged outline
    # only (identity provisional, footprintProblem one-of-several
    # kept honest). Substantial shiplap false front hiding the
    # gable from the front; roof lowered/retreated behind it.
    s.walls(-5.28, 2.0, -4.1, 3.05, 0, EAVE)
    s.roof_gable(-5.28, 2.0, -3.55, 3.05, EAVE, 6.9, axis="v", over=0.12)
    s.seg((-5.28, -4.34), (2.0, -4.34), 0, TOTAL, "wall", off=0.0)  # false-front facade
    s.box(-5.28, 2.0, -4.34, -4.06, TOTAL - 0.18, TOTAL, "wall")    # facade cap/return
    for u in (-5.28, 2.0):
        s.box(u - 0.06, u + 0.06, -4.34, -4.06, 0, TOTAL, "wall")   # facade side returns
    # Rear shed addition follows the outline leg (west offset is
    # outline-derived, segment provisional); rear/side fenestration
    # not evidenced, so plain (stage-3 rear window/door removed).
    s.walls(-7.6, -1.47, 3.05, 4.81, 0, 2.7, sides="NEW")
    s.roof_shed_v(-7.6, -1.47, 3.05, 4.81, 3.05, 2.65, over=0.18)
    # Front openings (July 1983 photos). West side wall is BLANK
    # shiplap as photographed (4 invented stage-3 windows removed).
    F = ((-5.28, -4.34), (2.0, -4.34))
    s.win(F, 0.5, 1.1, 0.15, 2.75, "door", mat="accent")         # central entry
    for t in (0.375, 0.625):
        s.win(F, t, 0.38, 0.5, 2.6, mat="roof")                  # narrow sidelights
    for t in (0.17, 0.83):
        s.win(F, t, 1.9, 0.75, 2.55, mat="roof")                 # storefront glazing
        s.win(F, t, 1.9, 2.58, 2.92, mat="roof")                 # transom band
    for t in (0.38, 0.62):                                       # closer upper pair (photo)
        s.win(F, t, 0.9, 4.05, 5.85, mat="roof")
    # Storefront bulkheads, protective grillework (Section 7),
    # pilasters, floor band, cornice.
    for cu in (-4.04, 0.76):
        s.box(cu - 0.95, cu + 0.95, -4.42, -4.34, 0, 0.75, "accent")   # bulkhead
        for du in (-0.72, -0.36, 0.0, 0.36, 0.72):                     # grille bars
            s.box(cu + du - 0.02, cu + du + 0.02, -4.46, -4.41, 0.75, 2.92, "accent")
        s.box(cu - 0.95, cu + 0.95, -4.46, -4.41, 1.62, 1.68, "accent")
    for u in (-5.15, -3.09, -0.19, 1.87):                        # pilasters
        s.box(u - 0.11, u + 0.11, -4.46, -4.32, 0, 3.3, "trim")
    s.seg((-5.28, -4.38), (2.0, -4.38), 3.05, 3.35, "trim", off=0.03)   # storefront fascia
    s.seg((-5.4, -4.38), (2.12, -4.38), TOTAL - 0.18, TOTAL, "trim", off=0.03)  # cornice
    # Later shutters on OUTER sides only (photo): left of left
    # window, right of right window.
    s.box(-3.28, -2.92, -4.44, -4.36, 4.05, 5.85, "accent")
    s.box(-0.36, 0.0, -4.44, -4.36, 4.05, 5.85, "accent")
    # Rock foundation sided over: siding to grade, no pale band
    # (stage-3 band removed). Entry step kept (photo sidewalk grade).
    s.steps(((-5.28, -4.34), (2.0, -4.34)), 0.5, w=1.6, top=0.18, n=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Grey shiplap false-front, eave 5.7 m, gable ridge 6.9 m retreated behind 7.3 m false front, from July 1983 photo proportion; merged footprint, west unit only.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage-3 mean 2.5, stage-5 PENDING-REJUDGE; reassigned to named footprint 187 m north of NRHP point, merged Main St row west unit modelled (footprintProblem one-of-several), segment provisional, anchor unverified"}))
