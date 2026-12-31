#!/usr/bin/env python3
"""The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co. (100010125). Evidence: NOT DIGITIZED: NPS Text and Photos both returned a 1,965-byte PNG placeholder (no nomination text/photos available). Form inferred only from the L-shaped Overture footprint, Overture height 3.60 m, 271 Front St address, and 2025 listing with IS_EXTANT=True (post-2023-fire listing, so extant at listing). Plantation-house massing/lanai/openings are explicitly inferred, not documented.
Local frame u at 26 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100010125"; NAME = "The Bookkeeper's House, Pioneer Mill-Lahaina Ice Co."
GERS = "33a749bd-cf2d-4522-a5fd-40c54d65238f"
FOOTPRINTS=[
 {'gersId': '33a749bd-cf2d-4522-a5fd-40c54d65238f', 'version': 4, 'outline': [[-156.670315, 20.862513], [-156.67035, 20.862579], [-156.670384, 20.862563], [-156.670412, 20.862615], [-156.670507, 20.862572], [-156.670445, 20.862454], [-156.670315, 20.862513]]},
]
ANG = 26; EAVE = 3.25; TOTAL = 5.5
WALL = [0.80,0.76,0.66,1]; ROOF = [0.58,0.59,0.57,1]
ACCENT = [0.15,0.19,0.18,1]; TEXTURE = "clapboard"
ANCHOR = (-156.67040216666666, 20.862549333333334)
WKB = "0103000000010000000700000095607138739563c0f65fe7a6cddc3440f5dbd781739563c0653733fad1dc3440607825c9739563c05abdc3edd0dc344012dbdd03749563c0ff092e56d4dc3440a69718cb749563c00072c284d1dc344089981249749563c0ec4d0cc9c9dc344095607138739563c0f65fe7a6cddc3440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=2.6 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (judge stage-4 defect, all Maui tranche A).
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof
    s.walls(-8.65,2.3,-7.55,7.0,0.45,EAVE)  # main block (footprint west portion)
    s.walls(2.3,6.35,-7.55,0.55,0.45,3.0)  # side wing (footprint SE portion)
    s.box(-8.65,6.35,-8.1,-7.55,0.25,0.5,"trim")  # inferred lanai deck, shallow strip
    s.roof_hip(-8.65,2.3,-7.55,7.0,EAVE,TOTAL,inset=6.8,over=0.6)
    s.roof_hip(2.3,6.35,-7.55,0.55,3.0,4.7,inset=3.6,over=0.5)

    # Openings / features
    front=((-8.65,-7.55),(6.35,-7.55)); back=((2.3,7.0),(-8.65,7.0))
    s.win(front,0.42,1.15,0.5,2.85,"door")  # inferred entry
    for t in (0.12,0.26,0.58,0.74,0.9):
        s.win(front,t,1.0,1.05,2.8)
    for t in (0.2,0.5,0.8):
        s.win(back,t,1.0,1.05,2.8)
    for seg in (((-8.65,7.0),(-8.65,-7.55)),((6.35,-7.55),(6.35,0.55))):
        for t in (0.3,0.7):
            s.win(seg,t,1.0,1.05,2.8)
    for u in range(-8,7,2):  # inferred lanai posts on the shallow deck
        s.column(float(u),-7.95,0.5,3.0,r=0.1,mat="trim")

    # Materials / refinement
    s.band(-8.65,2.3,-7.55,7.0,0,0.45,mat="trim",off=0.05)  # base skirt, L-shaped
    s.band(2.3,6.35,-7.55,0.55,0,0.45,mat="trim",off=0.05)  # (no notch protrusion)
    s.steps(((-3.4,-8.1),(-1.0,-8.1)),0.5,w=1.7,top=0.5,n=3)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.25 m / total 5.5 m; see README for evidence and match decision.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "NOT-DIGITIZED nomination; form inferred from footprint only; pending judge; Lahaina fire: extant at 2025 listing"}))
