#!/usr/bin/env python3
"""Lyman, Rev. D. B., House (78001012). Evidence summary in README.md.
Local frame u at 32 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "78001012"; NAME = "Lyman, Rev. D. B., House"
GERS = "20e7fc45-d4d6-4eef-9303-0ce948e5502a"
FOOTPRINTS=[
 {'gersId': '20e7fc45-d4d6-4eef-9303-0ce948e5502a', 'version': 1, 'outline': [[-155.0904275, 19.7242503], [-155.0905345, 19.7241871], [-155.0904375, 19.7240418], [-155.0904707, 19.724022], [-155.0905045, 19.7240018], [-155.0904495, 19.7239193], [-155.0904105, 19.7239425], [-155.0902755, 19.7240226], [-155.0904275, 19.7242503]]},
]
ANG = 32; EAVE = 6.8; TOTAL = 9.6
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.55, 0.56, 0.54, 1]
ACCENT = [0.2, 0.32, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.090438775, 19.724048425)
WKB = "01030000000100000009000000176536c8e46263c0429eb87768b933401c959ba8e56263c062af665364b93340a01a2fdde46263c0ddefabcd5ab93340e137cf22e56263c0a3957b8159b933408274b169e56263c0c13e952e58b93340118e59f6e46263c0767176c652b93340e1968fa4e46263c03aafb14b54b9334029047289e36263c09d908c8b59b93340176536c8e46263c0429eb87768b93340"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing (stage-5, judge's largest discrepancy): ONLY the documented
    # historic house -- main two-story+attic block (SE front at v=-11.5)
    # and the one-story gabled wing projecting from its east end
    # (northward, u 7.0-12.8 / v -0.7-6.3, inside the footprint's
    # northern arm but far smaller than it). The two large northern
    # complex masses modelled at stage 3 are REMOVED: they read as
    # non-historic/museum fabric, not the Lyman house, and the rest of
    # the L-shaped footprint is left unmodelled rather than filled.
    s.walls(-8.5,13.0,-11.5,-0.7,0,EAVE)
    s.roof_gable(-8.5,13.0,-11.5,-0.7,EAVE,TOTAL,axis="u",over=0.55)
    s.walls(7.0,12.8,-0.7,6.3,0,3.4)  # one-story end wing
    s.roof_gable(7.0,12.8,-0.7,6.3,3.4,5.1,axis="v",over=0.4)
    # Wide two-story verandah across SE front: decks + posts. Stage-5:
    # the separate shed roof at 6.55-7.05 m is removed (it double-roofed
    # the upper verandah); instead the main gable's front slope is
    # continued in its own plane over the verandah, eave edge at
    # v=-13.85 / h=6.12, so the main roof covers the upper verandah as
    # photographed.
    s.box(-8.5,13.0,-13.6,-11.4,0.75,0.95,"trim")
    s.box(-8.5,13.0,-13.6,-11.4,3.85,4.02,"trim")
    s.B.roof_quad("roof", (s.T(-9.05,-12.05),EAVE), (s.T(13.55,-12.05),EAVE),
                  (s.T(13.55,-13.85),6.12), (s.T(-9.05,-13.85),6.12))
    # Openings: double-hung sashes (20-pane first floor), paneled doors,
    # green louvered shutters implied by accent; wing windows.
    front=((-8.5,-11.5),(13.0,-11.5))
    for i,u in enumerate((-6.0,-2.5,1.0,8.0,11.0)):
        s.win(front,(u+8.5)/21.5,1.15,1.35,3.45); s.win(front,(u+8.5)/21.5,1.15,4.55,6.45)
    s.win(front,(4.5+8.5)/21.5,1.25,0.95,3.45,"door")
    s.win(front,(4.5+8.5)/21.5,1.15,4.55,6.45)
    for seg in (((13.0,-11.5),(13.0,-0.7)),((-8.5,-0.7),(-8.5,-11.5))):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.35,3.45); s.win(seg,t,1.1,4.55,6.45)
    # Three small attic windows in the east gable end (photographed).
    gable=((13.0,-11.5),(13.0,-0.7))
    for t in (0.34,0.5,0.66): s.win(gable,t,0.55,7.25,8.25)
    # Main rear wall (was almost blank): regular sash both stories,
    # clear of the end wing.
    rear=((6.5,-0.7),(-8.5,-0.7))
    for u in (-6.0,-2.5,1.0,4.5):
        s.win(rear,(6.5-u)/15.0,1.1,1.35,3.45); s.win(rear,(6.5-u)/15.0,1.1,4.55,6.45)
    # End-wing windows: north gable end + east side.
    wing=((7.0,6.3),(12.8,6.3))
    for u in (8.6,11.2): s.win(wing,(u-7.0)/5.8,1.05,1.1,2.9)
    for t in (0.3,0.7): s.win(((12.8,-0.7),(12.8,6.3)),t,1.05,1.1,2.9)
    # Materials/refinement: verandah posts both levels, rails, steps,
    # siding/trim bands, shutter panels flanking front windows.
    for u in [x*2.68-8.5 for x in range(9)]:
        s.column(u,-13.35,0.95,3.85,r=0.11); s.column(u,-13.35,4.02,6.18,r=0.10)
    s.rail(((-8.5,-13.55),(13.0,-13.55)),0.95,1.85,n=24)
    s.rail(((-8.5,-13.55),(13.0,-13.55)),4.02,4.92,n=24)
    s.steps(((-8.5,-13.6),(13.0,-13.6)),(4.5+8.5)/21.5,w=2.2,top=0.95,n=4)
    s.band(-8.5,13.0,-11.5,-0.7,0,0.7,mat="trim",off=0.06)
    # Stage-5: shutters reduced from oversized solid slabs to louvered-
    # shutter proportions flanking (not covering) the sash: 0.32 m wide,
    # inner edge clear of the 1.15 m sash, with thin horizontal louver
    # slats proud of the green panel.
    for u in (-6.0,-2.5,1.0,8.0,11.0):
        for du in (-0.79,0.79):
            for h0,h1 in ((1.45,3.35),(4.65,6.35)):
                s.box(u+du-0.16,u+du+0.16,-11.60,-11.46,h0,h1,"accent")
                for k in range(5):
                    hh=h0+0.22+k*(h1-h0-0.4)/4
                    s.box(u+du-0.14,u+du+0.14,-11.63,-11.58,hh,hh+0.045,"trim")

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.8 m / total 9.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge (see README)"}))
