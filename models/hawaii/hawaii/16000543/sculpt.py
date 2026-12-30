#!/usr/bin/env python3
"""Seishiro Hasegawa Ltd. Store Building (16000543). Evidence summary in README.md.
Local frame u at -18 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "16000543"; NAME = "Seishiro Hasegawa Ltd. Store Building"
GERS = "0390e2ab-bc0d-4221-8e2b-d924a113026a"
FOOTPRINTS=[
 {'gersId': '0390e2ab-bc0d-4221-8e2b-d924a113026a', 'version': 2, 'outline': [[-155.467763, 20.0789555], [-155.4681208, 20.0790623], [-155.4681536, 20.0789655], [-155.4677957, 20.0788588], [-155.467763, 20.0789555]]},
]
ANG = -18; EAVE = 6.4; TOTAL = 8.0
WALL = [0.82, 0.76, 0.64, 1]; ROOF = [0.45, 0.42, 0.38, 1]
ACCENT = [0.16, 0.2, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.467958275, 20.078960525)
WKB = "01030000000100000005000000ec681ceaf76e63c0de567a6d361434407ad278d8fa6e63c0b7d8486d3d1434402630421dfb6e63c02503401537143440b416b02ef86e63c076001f1730143440ec681ceaf76e63c0de567a6d36143440"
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

    # Massing: two-story wood commercial block filling footprint; low hip roof
    # whose eaves extend as a bracketed cornice (Historic Hawaii summary;
    # NPS PDFs are placeholder/not digitized, so roof form AND storefront
    # bay count/width are INFERRED, labelled here and in README, stage-5).
    s.walls(-19.6,19.6,-5.7,5.7,0,EAVE)
    s.roof_hip(-19.6,19.6,-5.7,5.7,EAVE,TOTAL,inset=5.5,over=0.85)
    s.box(-19.6,19.6,5.7,6.15,0,0.35,"trim")  # storefront sidewalk plinth
    # Openings: Mamane St front is +v (NE). Ground commercial bays, upper
    # single/double double-hung windows; sides windows both stories.
    front=((-19.6,5.7),(19.6,5.7)); back=((19.6,-5.7),(-19.6,-5.7))
    for i,u in enumerate((-16.5,-11.0,-5.5,0.0,5.5,11.0,16.5)):
        # Stage-5 fix: glazing narrowed 3.4 -> 2.6 m so it clears the
        # doors in the piers between bays (judge: door/window overlap).
        s.win(front,(u+19.6)/39.2,2.6,0.55,3.05)  # plate-glass storefront (inferred)
        s.win(front,(u+19.6)/39.2,1.5 if i%2 else 0.95,4.05,5.95)
    for u in (-13.75,-2.75,8.25):
        # Doors centred in the piers between bays, 1.0 m wide: with the
        # narrowed glazing (bay edge at u+/-1.3) a clear pier of wall
        # remains on both sides of every door; no opening intersects.
        s.win(front,(u+19.6)/39.2,1.0,0.35,3.05,"door")
    for i in range(9):
        u=-17.6+i*4.4
        s.win(back,(19.6-u)/39.2,1.05,1.0,2.9); s.win(back,(19.6-u)/39.2,1.05,4.05,5.95)
    for seg in (((19.6,-5.7),(19.6,5.7)),((-19.6,5.7),(-19.6,-5.7))):
        for t in (0.28,0.72):
            s.win(seg,t,1.05,1.0,2.9); s.win(seg,t,1.05,4.05,5.95)
    # Materials/refinement: bevel siding palette, cornice brackets evenly
    # spaced (documented), concrete foundation band. Stage-5: the
    # undocumented storefront piers (three of which sat directly in
    # front of the doors) and the sign/floor band are removed as
    # complexity without evidence (judge regression pass).
    s.band(-19.6,19.6,-5.7,5.7,0,0.45,mat="trim",off=0.07)
    s.band(-19.6,19.6,-5.7,5.7,6.05,6.4,mat="trim",off=0.12)
    s.brackets(front,6.05,n=18); s.brackets(back,6.05,n=18)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.4 m / total 8.0 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge (see README)"}))
