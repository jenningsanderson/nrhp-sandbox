#!/usr/bin/env python3
"""Calhoun Hotel (13000208), Seattle — individual manual sculpt.
Evidence read/seen: S7: 8-story, rectangular 60x108ft, Beaux Arts 3-part, brown-purple veneer brick + cream terra cotta, segmental arched bays 4W/7S, base+mezzanine storefronts, prominent cornice, U light court N. Photos PDF not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS add3f2cf-30ea-4087-af4c-696e35af80b9, plan 32.4x22.9 m, fill 0.99, azimuth 41.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 27.5 m, total 28.6 m. 8 stories x3.4m; Overture h9.4 rejected (partial).
Gaps: Photos not digitized (labelled text-only); light court not cut; terra cotta ornament simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'add3f2cf-30ea-4087-af4c-696e35af80b9','version':1,
  'outline':[[-122.3426197,47.6139755],[-122.3428492,47.6141108],[-122.3431327,47.6138904],[-122.3429027,47.6137549],[-122.3426197,47.6139755]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000208', 'add3f2cf-30ea-4087-af4c-696e35af80b9', 'Calhoun Hotel'
WALL, ROOF, ACCENT = (0.42, 0.3, 0.3, 1), (0.3, 0.28, 0.26, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 27.5, 28.6

def build():
    f = Frame(GERS, 41.2)  # u along principal facade azimuth, v depth
    # main mass: 32.4 x 22.9 m, eave 27.5 m (8 stories)
    f.walls_rect(-16.22, 16.22, -11.46, 11.44, 27.5)
    f.flat_roof(-16.22, 16.22, -11.46, 11.44, 27.5)
    f.walls_rect(-16.22, 16.22, -11.46, 11.44, 28.0, mat="trim", h0=27.5)  # parapet
    # openings: front 7 bays, side 4 bays, 8 floors (bay rhythm from evidence/photo)
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.12, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.247, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.373, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.5, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.627, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.753, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 0.35, 4.6, mullions=2)  # front storefront
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 4.39, 6.29, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 7.83, 9.73, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 11.27, 13.17, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 14.71, 16.61, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 18.15, 20.05, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 21.59, 23.49, mullions=2)  # front
    f.rect([-16.22, -11.46], [16.22, -11.46], 0.88, 1.5, 25.03, 26.93, mullions=2)  # front
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 0.35, 4.6, mullions=2)  # side storefront
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 4.39, 6.29, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 7.83, 9.73, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 11.27, 13.17, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 14.71, 16.61, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 18.15, 20.05, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 21.59, 23.49, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.12, 1.5, 25.03, 26.93, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 0.35, 4.6, mullions=2)  # side storefront
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 4.39, 6.29, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 7.83, 9.73, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 11.27, 13.17, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 14.71, 16.61, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 18.15, 20.05, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 21.59, 23.49, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.373, 1.5, 25.03, 26.93, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 0.35, 4.6, mullions=2)  # side storefront
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 4.39, 6.29, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 7.83, 9.73, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 11.27, 13.17, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 14.71, 16.61, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 18.15, 20.05, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 21.59, 23.49, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.627, 1.5, 25.03, 26.93, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 0.35, 4.6, mullions=2)  # side storefront
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 4.39, 6.29, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 7.83, 9.73, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 11.27, 13.17, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 14.71, 16.61, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 18.15, 20.05, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 21.59, 23.49, mullions=2)  # side
    f.rect([16.22, -11.46], [16.22, 11.44], 0.88, 1.5, 25.03, 26.93, mullions=2)  # side
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 4.39, 6.29, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 7.83, 9.73, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 11.27, 13.17, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 14.71, 16.61, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 18.15, 20.05, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 21.59, 23.49, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.12, 1.5, 25.03, 26.93, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 4.39, 6.29, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 7.83, 9.73, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 11.27, 13.17, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 14.71, 16.61, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 18.15, 20.05, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 21.59, 23.49, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.373, 1.5, 25.03, 26.93, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 4.39, 6.29, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 7.83, 9.73, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 11.27, 13.17, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 14.71, 16.61, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 18.15, 20.05, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 21.59, 23.49, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.627, 1.5, 25.03, 26.93, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 0.95, 2.85, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 4.39, 6.29, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 7.83, 9.73, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 11.27, 13.17, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 14.71, 16.61, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 18.15, 20.05, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 21.59, 23.49, mullions=2)  # back
    f.rect([16.22, 11.44], [-16.22, 11.44], 0.88, 1.5, 25.03, 26.93, mullions=2)  # back
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 4.39, 6.29, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 7.83, 9.73, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 11.27, 13.17, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 14.71, 16.61, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 18.15, 20.05, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 21.59, 23.49, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.12, 1.5, 25.03, 26.93, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 4.39, 6.29, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 7.83, 9.73, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 11.27, 13.17, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 14.71, 16.61, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 18.15, 20.05, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 21.59, 23.49, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.373, 1.5, 25.03, 26.93, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 4.39, 6.29, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 7.83, 9.73, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 11.27, 13.17, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 14.71, 16.61, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 18.15, 20.05, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 21.59, 23.49, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.627, 1.5, 25.03, 26.93, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 0.95, 2.85, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 4.39, 6.29, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 7.83, 9.73, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 11.27, 13.17, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 14.71, 16.61, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 18.15, 20.05, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 21.59, 23.49, mullions=2)  # other
    f.rect([-16.22, 11.44], [-16.22, -11.46], 0.88, 1.5, 25.03, 26.93, mullions=2)  # other
    f.door([-16.22, -11.46], [16.22, -11.46], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.22, -11.46], [16.22, -11.46], 0.5, w=2.3, top=0.5, n=3)
    # feature: penthouse [8, 6, 2.6] (evidence)
    f.walls_rect(-4.0, 4.0, -3.01, 2.99, 30.1, h0=27.5)  # roof penthouse
    f.flat_roof(-4.0, 4.0, -3.01, 2.99, 30.1)
    f.walls_rect(-16.22, 16.22, -11.46, 11.44, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.strip([-16.22, -11.46], [16.22, -11.46], 5.2, 5.42, "trim", 0.07)  # belt course front
    f.strip([16.22, -11.46], [16.22, 11.44], 5.2, 5.42, "trim", 0.07)
    f.strip([-16.22, -11.46], [16.22, -11.46], 26.95, 27.45, "trim", 0.16)  # cornice front
    f.strip([16.22, -11.46], [16.22, 11.44], 26.95, 27.45, "trim", 0.16)  # cornice side
    f.strip([16.22, 11.44], [-16.22, 11.44], 26.95, 27.45, "trim", 0.16)
    f.strip([-16.22, 11.44], [-16.22, -11.46], 26.95, 27.45, "trim", 0.16)
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '8 stories x3.4m; Overture h9.4 rejected (partial).'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Photos not digitized (labelled text-only); light court not cut; terra cotta ornament simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
