#!/usr/bin/env python3
"""Century 21-Washington State Coliseum (100002406), Seattle — individual manual sculpt.
Evidence read/seen: S7: square plan ~400ft, hyperbolic paraboloid roof spanning 340ft, aluminium panels, cruciform monitor at apex, tripodal buttresses mid-facade, V piers corners, glass curtain walls recessed under edge beams. Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 6b84f241-cc2a-429a-800f-8afba3e46d34, plan 183.2x181.5 m, fill 0.54, azimuth 0 deg; footprint includes International Plaza; coliseum square centred on anchor.
Height: eave 17.0 m, total 32.0 m. Roof apex ~32m from S7 proportions/Overture h35 (plaza structures).
Gaps: Hyperbolic paraboloid approximated by shallow pyramid; footprint polygon includes plaza (183m), square 104m form centred; curtain-wall canting simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100002406', '6b84f241-cc2a-429a-800f-8afba3e46d34', 'Century 21-Washington State Coliseum'
WALL, ROOF, ACCENT = (0.62, 0.68, 0.7, 1), (0.75, 0.76, 0.75, 1), (0.35, 0.45, 0.5, 1)
EAVE, TOTAL = 17.0, 32.0

def build():
    f = Frame(GERS, 0)  # u along principal facade azimuth, v depth
    # main mass: 104.0 x 104.0 m, eave 17.0 m (3 stories)
    f.walls_rect(-52.0, 52.0, -52.0, 52.0, 17.0)
    f.hip_roof(-52.0, 52.0, -52.0, 52.0, 17.0, 30.0, 51.9, over=0.3)
    # openings: front 12 bays, side 12 bays, 3 floors (bay rhythm from evidence/photo)
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.12, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.12, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.12, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.189, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.189, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.189, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.258, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.258, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.258, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.327, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.327, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.327, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.396, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.396, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.396, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.465, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.465, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.465, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.535, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.535, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.535, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.604, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.604, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.604, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.673, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.673, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.673, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.742, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.742, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.742, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.811, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.811, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.811, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.88, 4.5, 2.0, 9.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.88, 4.5, 7.0, 14.0, mullions=2)  # front
    f.rect([-52.0, -52.0], [52.0, -52.0], 0.88, 4.5, 12.0, 16.7, mullions=2)  # front
    f.rect([52.0, -52.0], [52.0, 52.0], 0.12, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.12, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.12, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.189, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.189, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.189, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.258, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.258, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.258, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.327, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.327, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.327, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.396, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.396, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.396, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.465, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.465, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.465, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.535, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.535, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.535, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.604, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.604, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.604, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.673, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.673, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.673, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.742, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.742, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.742, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.811, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.811, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.811, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.88, 4.5, 2.0, 9.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.88, 4.5, 7.0, 14.0, mullions=2)  # side
    f.rect([52.0, -52.0], [52.0, 52.0], 0.88, 4.5, 12.0, 16.7, mullions=2)  # side
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.12, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.12, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.12, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.189, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.189, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.189, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.258, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.258, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.258, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.327, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.327, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.327, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.396, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.396, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.396, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.465, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.465, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.465, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.535, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.535, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.535, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.604, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.604, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.604, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.673, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.673, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.673, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.742, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.742, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.742, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.811, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.811, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.811, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.88, 4.5, 2.0, 9.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.88, 4.5, 7.0, 14.0, mullions=2)  # back
    f.rect([52.0, 52.0], [-52.0, 52.0], 0.88, 4.5, 12.0, 16.7, mullions=2)  # back
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.12, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.12, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.12, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.189, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.189, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.189, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.258, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.258, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.258, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.327, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.327, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.327, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.396, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.396, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.396, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.465, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.465, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.465, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.535, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.535, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.535, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.604, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.604, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.604, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.673, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.673, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.673, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.742, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.742, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.742, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.811, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.811, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.811, 4.5, 12.0, 16.7, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.88, 4.5, 2.0, 9.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.88, 4.5, 7.0, 14.0, mullions=2)  # other
    f.rect([-52.0, 52.0], [-52.0, -52.0], 0.88, 4.5, 12.0, 16.7, mullions=2)  # other
    # feature: buttresses [3] (evidence)
    f.box("wall", -42.0, -41.2, -52.7, -52.0, 0.0, 13.6)  # buttress
    f.box("wall", -0.4, 0.4, -52.7, -52.0, 0.0, 13.6)  # buttress
    f.box("wall", 41.2, 42.0, -52.7, -52.0, 0.0, 13.6)  # buttress
    # feature: clerestory [22, 22, 4.0] (evidence)
    f.walls_rect(-11.0, 11.0, -11.0, 11.0, 21.0, mat="accent", h0=17.0)  # clerestory/monitor glazing
    f.flat_roof(-11.0, 11.0, -11.0, 11.0, 21.0)
    # feature: penthouse [14, 14, 5.0] (evidence)
    f.walls_rect(-7.0, 7.0, -7.0, 7.0, 22.0, h0=17.0)  # roof penthouse
    f.flat_roof(-7.0, 7.0, -7.0, 7.0, 22.0)
    f.walls_rect(-52.0, 52.0, -52.0, 52.0, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('ashlar')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Roof apex ~32m from S7 proportions/Overture h35 (plaza structures).'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Hyperbolic paraboloid approximated by shallow pyramid; footprint polygon includes plaza (183m), square 104m form centred; curtain-wall canting simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
