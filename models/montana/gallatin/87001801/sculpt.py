#!/usr/bin/env python3
"""MANUAL bespoke: Holy Rosary Church Rectory (87001801), 1912, Fred F.
Willson, 220 W Main, Bozeman. Read nomination text + Photos p.1
(caption: looking south, Apr 1987).
Evidence: two-story brick Neo-Gothic Revival rectory, rectangular plan,
symmetrical facade, central front entrance with Gothic arched door marked
by small crenelated overdoor protrusion, small double-hung Gothic arched
window above entrance, two sets of one-over-one arched windows with stone
keystones on each level (paired each side of centre, photo), Gothic window
heads + stone lintels, parapet with corbeled blind arcade + stone coping,
roof axis perpendicular to street (ridge N-S behind parapet). Photo:
dark brick, parapet slightly stepped/gabled in profile, low roof behind,
church (neighbour, foreground right/west) NOT modeled, low east connector
with one square window noted as gap.
FOOTPRINT FLAG (MAJOR): Overture GERS polygon is the whole Holy Rosary
complex 41x53m (church + rectory + annexes merged). Model is the rectory
only, placed on the set-back east block of the polygon (x 12.0..22.3,
front/north plane y=13.0, depth to y=-0.2; 10.3x13.2m), consistent with
photo (rectory set back east of the foreground church). Block identity is
interpretation, flagged. Heights: Overture ML 9.27m approx parapet;
parapet 8.8m, roof ridge 9.65m by photo proportion (manifest total
12.47m rejected as too tall for 2 stories + low roof).
Plan: x east, y north; front at +y.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'629ced3d-1a61-4831-8ac6-cffaa0049235','version':2,
  'outline':[[-111.0409689,45.6789142],[-111.0409697,45.6791657],[-111.0411795,45.6791654],[-111.0411786,45.678877],[-111.0412648,45.6788769],[-111.0412643,45.6787167],[-111.0411837,45.6787168],[-111.04113,45.6786896],[-111.0410818,45.6786896],[-111.0409885,45.6787634],[-111.0407732,45.6787638],[-111.0407737,45.6789086],[-111.0407341,45.6789087],[-111.0407345,45.6790286],[-111.0408667,45.6790284],[-111.0408664,45.6789143],[-111.0409689,45.6789142]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "87001801", "629ced3d-1a61-4831-8ac6-cffaa0049235"
PARAPET, RIDGE = 8.8, 9.65
X0, X1, Y0, Y1 = 12.0, 22.3, -0.2, 13.0     # east block of merged polygon
CX = (X0 + X1) / 2

def build():
    pts, b = footprint(GERS)
    # centroid of model rect (not merged polygon) for outward normals
    B = Builder([[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]])
    N = ([X0, Y1], [X1, Y1]); S = ([X0, Y0], [X1, Y0])
    E = ([X1, Y0], [X1, Y1]); W = ([X0, Y0], [X0, Y1])
    def tx(x): return (x - X0) / (X1 - X0)
    def ty(y): return (y - Y0) / (Y1 - Y0)
    # stone base + brick walls to parapet (front/sides), rear slightly lower
    for seg, h in [(N, PARAPET), (E, PARAPET - 0.25), (W, PARAPET - 0.25), (S, PARAPET - 0.45)]:
        B.wall(seg[0], seg[1], h, "wall", 0)
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)
    # low gable roof behind parapet, ridge N-S (axis perpendicular to street)
    B.gable(X0 + 0.25, X1 - 0.25, Y0 + 0.25, Y1 - 0.25, 8.35, RIDGE,
            axis="y", mat="roof", over=0.05, gable_mat="wall")
    # stone coping + corbeled blind arcade on front parapet
    B.strip(N[0], N[1], PARAPET - 0.18, PARAPET + 0.05, "trim", 0.14)
    B.strip(N[0], N[1], 7.95, 8.62, "wall", 0.10)
    for i in range(15):
        t = (i + 0.5) / 15
        B.rect(N[0], N[1], t, 0.3, 8.02, 8.55, mat="roof", trim=False, mullions=0)
    for seg in (E, W):
        B.strip(seg[0], seg[1], PARAPET - 0.42, PARAPET - 0.2, "trim", 0.12)
        B.strip(seg[0], seg[1], 7.7, 8.35, "wall", 0.09)
    # stepped parapet corners (photo profile)
    for x in (X0 + 0.35, X1 - 0.35):
        B.box("wall", x - .35, x + .35, Y1 - .45, Y1 + .08, PARAPET - .1, PARAPET + 0.24)
        B.box("trim", x - .42, x + .42, Y1 - .5, Y1 + .14, PARAPET + 0.24, PARAPET + 0.36)
    # ---- central crenelated overdoor protrusion
    B.box("wall", CX - 1.15, CX + 1.15, Y1 - 0.1, Y1 + 0.38, 0, 4.55)
    for i in range(5):   # merlons
        x = CX - 0.92 + i * 0.46
        B.box("wall", x - .15, x + .15, Y1 + 0.02, Y1 + 0.4, 4.55, 4.95)
    B.box("trim", CX - 1.22, CX + 1.22, Y1 - 0.12, Y1 + 0.44, 4.42, 4.58)
    # Gothic arched entrance (light door in photo) + steps
    door_face = ([CX - 1.15, Y1 + 0.38], [CX + 1.15, Y1 + 0.38])
    B.gothic(door_face[0], door_face[1], 0.5, 0.95, 0.35, 3.3, mat="trim")
    B.gothic(door_face[0], door_face[1], 0.5, 0.85, 1.55, 3.1, mat="accent")
    B.steps(N[0], N[1], 0.5, w=1.9, top=0.35, n=2)
    # small Gothic window above entrance
    B.gothic(N[0], N[1], 0.5, 0.62, 5.85, 7.15)
    # ---- paired arched windows each side, both levels, stone keystones
    for dx in (-3.55, -2.35, 2.35, 3.55):
        for h0, h1 in [(1.35, 3.85), (5.05, 7.45)]:
            B.gothic(N[0], N[1], tx(CX + dx), 0.8, h0, h1)
            B.rect(N[0], N[1], tx(CX + dx), 0.24, h1 - 0.02, h1 + 0.34,
                   mat="trim", trim=False, mullions=0)   # keystone
            B.rect(N[0], N[1], tx(CX + dx), 1.2, h0 - 0.18, h0 - 0.04,
                   mat="trim", trim=False, mullions=0)   # stone sill
    # floor band
    B.strip(N[0], N[1], 4.42, 4.62, "trim", 0.06)
    # ---- side elevations: arched windows in pairs (inferred rhythm)
    for seg in (E, W):
        for y in (10.2, 7.4, 4.2, 1.4):
            B.gothic(seg[0], seg[1], ty(y), 0.9, 5.05, 7.35)
            B.gothic(seg[0], seg[1], ty(y), 0.9, 1.4, 3.75)
    # side door west near front
    B.door(W[0], W[1], ty(11.6), w=0.95, h0=0.35, h1=2.7, transom=False)
    # ---- rear: regular arched windows + door
    for dx in (-3.4, -1.7, 1.7, 3.4):
        B.gothic(S[0], S[1], tx(CX + dx), 0.9, 5.0, 7.3)
        B.gothic(S[0], S[1], tx(CX + dx), 0.9, 1.4, 3.7)
    B.door(S[0], S[1], 0.5, w=1.0, h0=0.35, h1=2.75, transom=True)
    # brick chimney on ridge rear
    B.chimney(CX + 1.6, 2.2, 8.6, 10.75, w=0.75, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Holy Rosary Church Rectory", GERS, B,
                [0.48, 0.30, 0.24, 1], [0.30, 0.28, 0.27, 1], [0.28, 0.36, 0.42, 1],
                PARAPET, RIDGE,
                "Manual bespoke from nomination text + Photos p.1 viewed (looking south). "
                "Two-story brick Neo-Gothic Revival rectory, symmetrical front, central "
                "Gothic arched entrance in crenelated overdoor protrusion, small Gothic "
                "window above, paired one-over-one arched windows with stone keystones "
                "both levels, corbeled blind-arcade parapet with stone coping, low N-S "
                "gable roof behind parapet. MAJOR footprint flag: GERS polygon is whole "
                "41x53m Holy Rosary complex merged; model is rectory only on set-back "
                "east block (10.3x13.2m, front y=13) per photo. Parapet 8.8m, ridge "
                "9.65m (manifest total 12.47m rejected). Church neighbour not modeled. "
                "No generator, no photo textures.",
                texture="brick")
