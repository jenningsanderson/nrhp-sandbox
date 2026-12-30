#!/usr/bin/env python3
"""MANUAL bespoke: Corey House (87001219), Bridger, 1906-07 Arts and Crafts.
Read S7 (OCR partly garbled mid-description) + Photo p.1 (caption p.2: looking northwest,
Feb 1987 - camera SE, sees south long elevation + east front gable).
Evidence: oriented east with full-width front porch spanning front facade, locally quarried
sandstone block foundation to first-floor sill level wrapping building, forming foundations/
side walls for both porches, exterior sandstone chimney on east elevation, asbestos siding
over original shingle sheathing (owners uncovering shingles), front porch enclosed 1920s
as sun room with large windows giving open appearance, large fixed-pane cottage windows
flank exterior entry + one on south side, entry with bevelled-glass sidelights + tripartite
leaded bevel-glass transom, tall narrow fixed leaded windows either side of sandstone
fireplace in sun room, two shed-roof dormers from gable roof plane on front portion, three
dormers from rear hipped roof, 1/1 double-hung sash, decorative mottled-glass window with
14 small lights around large panes. Photo: steep east front gable with paired upper windows,
enclosed porch/sunroom below with large windows + central entry, stone base to sill, light
siding, large south roof slope with shed dormer, polygonal turret bay at west end of south
elevation with pyramidal/hipped roof + tall windows both floors, lower west wing with
dormer + door, stone chimney. Companion Glidden House next door is separate - not modeled.
Footprint 19.7x11.9m ML polygon: east main + SW lower wing, modeled as such; turret bay
protrudes south of ML edge (evidence form, flagged). Heights keep Overture/manifest
eave 5.45 total 9.64 (consistent with photo/story proportion), chimney 10.4."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'75363cb5-3059-4d44-ad9f-22fa3d31007d','version':4,
  'outline':[[-108.9068954,45.2959405],[-108.9068985,45.2960449],[-108.9071061,45.2960418],[-108.9071046,45.2959921],[-108.9071475,45.2959915],[-108.9071459,45.2959368],[-108.9068954,45.2959405]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001219", "75363cb5-3059-4d44-ad9f-22fa3d31007d"
EAVE, RIDGE = 5.45, 9.64
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -7.2, 8.8, -5.4, 5.9
    S = ([X0, Y0], [X1, Y0]); E = ([X1, Y0], [X1, Y1]); N = ([X1, Y1], [X0, Y1]); W = ([X0, Y1], [X0, Y0])
    for seg in (S, E, N, W):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.25, "roof", 0.12)      # sandstone to sill level
        B.strip(seg[0], seg[1], 5.15, EAVE, "trim", 0.15)   # eave
    # roof: ridge EW, east gable front, west hip rear
    RY = 0.25
    B.roof_quad("roof", ([X0-0.35, Y0-0.4], EAVE), ([X1+0.45, Y0-0.4], EAVE),
                ([X1+0.45, RY], RIDGE), ([X0+2.6, RY], RIDGE))
    B.roof_quad("roof", ([X1+0.45, Y1+0.4], EAVE), ([X0-0.35, Y1+0.4], EAVE),
                ([X0+2.6, RY], RIDGE), ([X1+0.45, RY], RIDGE))
    g.triangle("roof", P([X0-0.35, Y1+0.4], EAVE), P([X0-0.35, Y0-0.4], EAVE), P([X0+2.6, RY], RIDGE))
    g.triangle("wall", P([X1, Y0], EAVE), P([X1, Y1], EAVE), P([X1, RY], RIDGE))  # east gable
    # east front: enclosed porch/sunroom, entry w/ sidelights+transom, cottage windows,
    # tall narrow leaded windows flanking exterior sandstone chimney, paired gable windows
    B.door(E[0], E[1], 0.42, w=1.15, h0=0.55, h1=2.95, transom=True)
    for t in (0.30, 0.54):
        B.rect(E[0], E[1], t, 0.42, 0.7, 2.95, mullions=0)          # bevelled sidelights
    for t in (0.13, 0.68):
        B.rect(E[0], E[1], t, 1.7, 1.35, 3.35, mullions=2)          # large cottage windows
    B.box("roof", X1, X1+0.42, 3.25, 4.15, 0, 8.6)                    # exterior sandstone chimney
    B.box("trim", X1, X1+0.52, 3.15, 4.25, 8.45, 8.65)
    for t in (0.80, 0.95):
        B.rect(E[0], E[1], t, 0.5, 1.5, 3.6, mullions=0)            # tall narrow leaded
    for t in (0.38, 0.56):
        B.rect(E[0], E[1], t, 1.05, 5.9, 7.9, mullions=1)           # gable pair (photo)
    B.rect(E[0], E[1], 0.47, 2.6, 3.95, 5.05, mullions=2)           # upper front windows
    B.steps(E[0], E[1], 0.42, w=2.0, top=0.5, n=3)
    # turret bay, west end of south elevation: polygonal, two-story, pyramidal roof
    bay = [([-6.6, Y0], [-6.1, -6.9]), ([-6.1, -6.9], [-3.9, -6.9]), ([-3.9, -6.9], [-3.3, Y0])]
    for seg in bay:
        B.wall(seg[0], seg[1], 6.1, "wall"); B.strip(seg[0], seg[1], 0, 1.25, "roof", 0.10)
        B.rect(seg[0], seg[1], 0.5, 1.15, 1.5, 3.55, mullions=2)     # mottled-glass lower
        B.rect(seg[0], seg[1], 0.5, 1.15, 4.15, 5.95, mullions=1)
    B.hip(-6.7, -3.2, -7.05, Y0+0.2, 6.1, 7.95, 1.35, over=0.22)
    # south elevation windows between turret and east sunroom
    for t in (0.38, 0.55, 0.72, 0.90):
        B.rect(S[0], S[1], t, 1.25, 1.45, 3.45, mullions=1)
    B.rect(S[0], S[1], 0.46, 1.0, 4.1, 5.05)                        # small upper window (photo)
    for t in (0.30, 0.62, 0.88):                                    # basement in stone base
        B.rect(S[0], S[1], t, 0.75, 0.3, 0.95, trim=False)
    # north elevation regular windows
    for t in (0.15, 0.38, 0.62, 0.85):
        B.rect(N[0], N[1], t, 1.05, 1.5, 3.5); B.rect(N[0], N[1], t, 1.05, 4.0, 5.1)
    # shed dormers: two south (front portion), three north (rear hip)
    def shed_dormer(cx, side):
        yf = Y0 + 0.55 if side < 0 else Y1 - 0.55
        B.box("wall", cx-1.15, cx+1.15, min(yf, yf-side*1.7), max(yf, yf-side*1.7), 5.2, 7.15)
        B.box("roof", cx-1.35, cx+1.35, min(yf+side*0.25, yf-side*1.9), max(yf+side*0.25, yf-side*1.9), 7.15, 7.38)
        face = ([cx-1.15, yf], [cx+1.15, yf]) if side < 0 else ([cx+1.15, yf], [cx-1.15, yf])
        B.rect(face[0], face[1], 0.32, 0.8, 5.55, 6.95); B.rect(face[0], face[1], 0.68, 0.8, 5.55, 6.95)
    shed_dormer(1.2, -1); shed_dormer(5.2, -1)
    shed_dormer(-2.5, 1); shed_dormer(1.5, 1); shed_dormer(5.5, 1)
    # lower west wing (footprint SW), dormer + door south
    B.box("wall", -10.4, X0, -5.6, 0.3, 0, 3.55)
    B.box("roof", -10.4, X0, -5.6, 0.3, 0, 1.15)
    B.gable(-10.4, X0, -5.6, 0.3, 3.55, 5.55, axis="x", mat="roof", over=0.32, gable_mat="wall")
    wf = ([-10.4, -5.6], [X0, -5.6])
    B.door(wf[0], wf[1], 0.28, w=1.0, h0=0.5, h1=2.7, transom=False)
    B.rect(wf[0], wf[1], 0.68, 1.1, 1.35, 2.95, mullions=1)
    B.box("wall", -9.9, -8.1, -5.15, -3.6, 3.4, 4.75)               # wing shed dormer
    B.box("roof", -10.05, -7.95, -5.35, -3.45, 4.75, 4.95)
    B.rect([-9.9, -5.15], [-8.1, -5.15], 0.5, 1.15, 3.65, 4.6, mullions=1)
    B.rect([-10.4, 0.3], [-10.4, -5.6], 0.5, 1.0, 1.35, 2.95)
    B.steps(wf[0], wf[1], 0.28, w=1.6, top=0.45, n=3)
    # main chimney near turret ridge
    B.chimney(-4.9, RY, 7.6, 10.4, w=0.85, mat="roof")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Corey House", GERS, B,
        [0.78, 0.73, 0.64, 1], [0.33, 0.31, 0.30, 1], [0.15, 0.19, 0.24, 1], EAVE, 10.4,
        "Manual bespoke from S7+Photo p.1 viewed (looking NW). Light shingle/asbestos siding, sandstone base to sill + exterior east chimney, steep EW ridge eave 5.45m ridge 9.64m (Overture/manifest kept), east gable front with enclosed sunroom porch, cottage windows, sidelight/transom entry, polygonal turret bay SW with pyramidal roof protruding south of ML footprint (flagged), shed dormers 2S+3N, lower west wing. Glidden House separate, not modeled. No generator, no photo textures.",
        texture="clapboard")
