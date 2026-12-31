#!/usr/bin/env python3
"""Teiji Yamatsuka Store (100001415). Evidence: 1936 single-story store, 38x48 ft, 1,824 sq ft, false front with elevated center section ('1936 T. Yamatsuka Bldg.' raised letters, not modelled as text) and four symmetrically placed Art Deco pilasters with canted tops, shallow totan pent-roof awning across facade, totan shed roof sloping to rear, concrete foundation, T&G walls Waipio/rear, totan siding Hilo side, shiplap above awning, five-bay facade/two units: plate-glass display windows end bays + slightly left-of-center, recessed canted doorways flanking it (single + double door), paneled kick plates, fixed transoms. Photos in Text PDF viewed (front, sides, rear, aerial). Photos PDF placeholder. Residence behind (makai) is second contributing building.
Local frame u at 169 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100001415"; NAME = "Teiji Yamatsuka Store"
GERS = "3c8eeefa-501b-4f19-88bc-ee73160498de"
FOOTPRINTS=[
 {'gersId': '3c8eeefa-501b-4f19-88bc-ee73160498de', 'version': 1, 'outline': [[-155.4681787, 20.0793819], [-155.4683187, 20.0794086], [-155.4683435, 20.079294], [-155.4682035, 20.0792672], [-155.4681787, 20.0793819]]},
]
ANG = 169; EAVE = 4.2; TOTAL = 6.1
WALL = [0.93, 0.89, 0.78, 1]; ROOF = [0.58, 0.6, 0.57, 1]
ACCENT = [0.3, 0.18, 0.14, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.4682611, 20.079337925)
WKB = "01030000000100000005000000e2a5e551fb6e63c0f464485f521434405e937f77fc6e63c06a053c1f541434406af981abfc6e63c0dfc4909c4c143440ed0be885fb6e63c03fa5efda4a143440e2a5e551fb6e63c0f464485f52143440"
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
    # Massing / roof

    s.walls(-7.5,7.5,-6.5,6.5,0,EAVE)
    s.roof_shed_v(-7.5,7.5,-6.5,6.5,3.8,4.6,over=0.25)  # totan shed roof to rear
    s.box(-7.5,7.5,6.15,6.62,EAVE,5.6,"wall")    # false front parapet
    s.box(-3.1,3.1,6.15,6.62,5.6,TOTAL,"wall")   # elevated center section
    s.roof_shed_v(-7.3,7.3,6.5,8.15,3.55,3.05,over=0.05)  # pent-roof awning

    # Openings / features

    front=((-7.5,6.5),(7.5,6.5)); rear=((7.5,-6.5),(-7.5,-6.5))
    for u in (-5.6,-0.9,5.6):  # plate-glass display windows, end + center-left bays
        s.win(front,(u+7.5)/15.0,2.3,0.55,2.95)
    s.win(front,(-3.4+7.5)/15.0,1.15,0.1,2.95,"door")   # recessed single door
    s.win(front,(2.9+7.5)/15.0,1.7,0.1,2.95,"door")     # recessed double door
    waipio=((7.5,6.5),(7.5,-6.5))
    s.win(waipio,0.22,0.95,2.2,3.4); s.win(waipio,0.36,0.95,2.2,3.4)  # jalousie pair
    for t in (0.22,0.5,0.78):
        s.win(rear,t,1.0,1.3,2.9)
    s.win(rear,0.08,0.95,0.1,2.3,"door"); s.win(rear,0.92,0.95,0.1,2.3,"door")

    # Materials / refinement

    for u in (-6.7,-2.25,2.25,6.7):  # four Art Deco pilasters, canted caps approx.
        s.box(u-0.28,u+0.28,6.45,6.78,0,5.75,"trim")
        s.box(u-0.34,u+0.34,6.45,6.78,5.75,5.95,"trim")
    s.box(-7.5,7.5,6.5,6.66,2.95,3.3,"trim")     # transom band above storefront
    s.box(-7.5,7.5,6.5,6.66,0,0.55,"trim")       # paneled kick plate / foundation
    s.band(-7.5,7.5,-6.5,6.5,0,0.4,mat="trim",off=0.05)  # concrete foundation

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.2 m / total 6.1 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
