#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office and Courthouse--Billings (86000678).
Read nomination S7 (.cache-nrhp-text/86000678.txt) + Photos PDF pp.1,3,5
(captions 2,4,6: view to east / to south / to southeast, Apr 1984).
Evidence: three-story structure on raised basement, flat roof, reinforced
concrete/steel, brick and stone exterior; front (north) facade symmetrical,
seven bays - five in slightly projecting central salient, one in each end
wing; horizontally rusticated limestone first story, molded belt course,
undifferentiated dressed limestone second/third stories; balustraded parapet
(terra cotta) atop projecting cornice; segmental arches with rusticated
voussoirs frame five central first-story bays (three entry bays flanked by
windows, double glass doors, arched transoms, lanterns between); round-arch
window bays through second/third stories over central bays, flat pilasters
with fluted capitals, fret molding, entablature with dentils; end wings large
second-floor + smaller third-floor windows; east facade (N. 26th St) flat,
limestone, 11 window bays, paired sash, pilasters, same entablature/parapet,
rustication continued; west facade same motif, rear half recessed ~15 ft,
buff brick second/third front + all rear, rusticated limestone front half
first floor; rear buff brick, loading platform with flat metal roof/marquee,
six window bays over it, solid parapet with balustraded ends; SE corner
three-story buff-brick emergency stair well (1965), plain, single windows.
1932 wings raised to three stories + rear expansion; 1940 rear addition.
Photos: p.5 front - 5 round-arch bays, rusticated ground story, entries,
balustrade; p.3 corner - east 11-bay facade + front, parapet; p.1 view east
- front + west facade, large rooftop penthouse block set back near west/front
(not in text synthesis; modeled from photo).
FOOTPRINT: OSM polygon in building axes (u NE along east facade, v SW across
front) is accurate: front u~18.5 v[-17.3,20.4] (37.7 m, salient v[-12,15]
projecting), east v=-17.3 u[-19,18] (37 m), west front v=20.4 / rear half
recessed to v=14.9 (5.5 m ~ 15-18 ft, cf. text), rear u=-19, SE stair
protrusion u[-22.9,-19]. Used as rooted, no mismatch.
Heights: no Overture height (area-default 6.5 m placeholder rejected).
Raised basement + 3 tall stories + entablature/parapet: cornice 12.9 m,
parapet 13.85 m, penthouse 16.0 m by photo proportion.
Wall material is buff brick; limestone front/east are trim-material overlays
(single wall texture in glTF writer - rear/west brick vs limestone contrast
is by overlay, noted in REVIEW).
Local axes: u = NE (-0.567,0.824), v = SW (-0.824,-0.567) plan metres.
"""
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
 {'gersId':'7c61744c-2ed2-4465-8547-5e20f9436a64','version':2,
  'outline':[[-108.5036804,45.7829476],[-108.5037365,45.7829208],[-108.5035986,45.7827803],[-108.5035409,45.7828079],[-108.503407,45.7826715],[-108.5031575,45.7827906],[-108.5031301,45.7827627],[-108.5030461,45.7828028],[-108.5030734,45.7828306],[-108.5030629,45.7828356],[-108.5033349,45.7831126],[-108.5033899,45.7830863],[-108.5033941,45.7830906],[-108.5036846,45.7829519],[-108.5036804,45.7829476]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86000678", "7c61744c-2ed2-4465-8547-5e20f9436a64"
A, Bv = (-0.567, 0.824), (-0.824, -0.567)
YAW = math.atan2(-A[1], A[0])
CORNICE, PARAPET = 12.9, 13.85
OUTLINE = [(18.0, -17.3), (18.6, -12.2), (18.8, 15.1), (18.2, 15.1),
           (18.2, 20.4), (-0.6, 20.4), (-0.6, 14.9), (-19.0, 14.9),
           (-19.0, -8.5), (-22.9, -8.5), (-22.9, -16.4), (-19.0, -16.4),
           (-19.0, -17.3)]

def T(u, v): return [u * A[0] + v * Bv[0], u * A[1] + v * Bv[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=YAW)
    segs = []
    for i in range(len(OUTLINE)):
        u0, v0 = OUTLINE[i]; u1, v1 = OUTLINE[(i + 1) % len(OUTLINE)]
        seg = S(u0, v0, u1, v1); segs.append(seg)
        B.wall(seg[0], seg[1], CORNICE, "wall")
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.08)            # raised basement
        B.strip(seg[0], seg[1], CORNICE - 0.55, CORNICE, "trim", 0.30)  # projecting cornice
        B.strip(seg[0], seg[1], CORNICE - 0.95, CORNICE - 0.55, "trim", 0.16)  # entablature/dentils
    # limestone overlays: front salient + end wings + east facade
    front = S(18.8, -12.2, 18.8, 15.1)
    wing_e = S(18.0, -17.3, 18.6, -12.2)   # approx front plane of east wing
    wing_w = S(18.2, 15.1, 18.2, 20.4)
    east = S(-19.0, -17.3, 18.0, -17.3)
    for seg in (front, wing_w, east):
        B.wall(seg[0], seg[1], CORNICE - 0.95, "trim", 0, 0.045)
    # rusticated first story: horizontal grooves front + east, belt course
    for seg in (front, wing_w, east):
        for i in range(7):
            h = 1.15 + i * 0.58
            B.strip(seg[0], seg[1], h, h + 0.13, "wall", 0.075)
        B.strip(seg[0], seg[1], 5.05, 5.38, "trim", 0.14)         # molded belt course
    # balustraded parapet front + east + west-front; solid elsewhere
    def balustrade(seg, n):
        B.strip(seg[0], seg[1], PARAPET - 0.22, PARAPET, "trim", 0.14)
        B.strip(seg[0], seg[1], CORNICE + 0.02, CORNICE + 0.22, "trim", 0.14)
        for i in range(n):
            B.rect(seg[0], seg[1], (i + .5) / n, 0.16, CORNICE + 0.22, PARAPET - 0.22,
                   mat="trim", trim=False, mullions=0)
    balustrade(front, 54); balustrade(east, 72); balustrade(wing_w, 10)
    west_f = S(18.2, 20.4, -0.6, 20.4); balustrade(west_f, 36)
    for seg in (S(-0.6, 14.9, -19.0, 14.9), S(-19.0, 14.9, -19.0, -8.5)):
        B.strip(seg[0], seg[1], CORNICE, PARAPET - 0.15, "wall", 0.10)  # solid rear parapet
    # flat roof slabs (main + west wing + stair), below parapet
    box_uv("roof", -19.0, 18.4, -17.3, 14.9, CORNICE - 0.25, CORNICE - 0.05)
    box_uv("roof", -0.6, 18.2, 14.9, 20.4, CORNICE - 0.25, CORNICE - 0.05)
    box_uv("roof", -22.9, -19.0, -16.4, -8.5, CORNICE - 0.25, CORNICE - 0.05)
    # rooftop penthouse near west/front (photo p.1/p.3), set back from parapets
    box_uv("wall", 7.0, 15.0, 8.5, 16.5, CORNICE - 0.1, 15.75)
    box_uv("trim", 6.8, 15.2, 8.3, 16.7, 15.75, 16.0)
    ph_f = S(15.0, 8.5, 15.0, 16.5); ph_w = S(15.0, 16.5, 7.0, 16.5)
    for seg, ts in ((ph_f, (0.3, 0.7)), (ph_w, (0.3, 0.7))):
        for t in ts:
            B.rect(seg[0], seg[1], t, 1.0, 13.7, 15.1, mullions=1)
    # --- front central 5 bays
    centers = [-9.45, -4.0, 1.45, 6.9, 12.35]
    def ft(v): return (v + 12.2) / 27.3
    for i, v in enumerate(centers):
        t = ft(v)
        if i in (1, 2, 3):                                        # three entry bays
            B.arch(front[0], front[1], t, 2.3, 1.05, 4.75)
            B.steps(front[0], front[1], t, w=3.0, top=1.05, n=4)
        else:
            B.arch(front[0], front[1], t, 1.9, 1.45, 4.75)
        B.arch(front[0], front[1], t, 2.45, 5.65, 11.85)          # round-arch bay 2nd-3rd
        B.rect(front[0], front[1], t, 2.45, 8.75, 9.15,
               mat="trim", trim=False, mullions=0)                # panel between floors
    for v in (-12.0, -6.7, -1.3, 4.2, 9.6, 14.9):                # flat pilasters + capitals
        B.rect(front[0], front[1], ft(v), 0.75, 5.4, 11.95,
               mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], ft(v), 1.0, 11.55, 11.95,
               mat="trim", trim=False, mullions=0)
    for v in (-6.7, 4.2):                                         # lanterns by entries
        c = T(19.15, v); g.box("accent", [c[0], 3.6, -c[1]], [0.28, 0.7, 0.28], yaw=YAW)
    # end wings: ground small, 2nd large, 3rd small
    for seg in (wing_w,):
        B.rect(seg[0], seg[1], 0.5, 1.5, 1.6, 4.2, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.7, 6.0, 9.3, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 1.4, 10.0, 11.8, mullions=1)
    ew = S(18.0, -17.3, 18.6, -12.2)   # actual OSM east-wing front segment
    B.wall(ew[0], ew[1], CORNICE - 0.95, "trim", 0, 0.045)
    for i in range(7):
        h = 1.15 + i * 0.58
        B.strip(ew[0], ew[1], h, h + 0.13, "wall", 0.075)
    B.strip(ew[0], ew[1], 5.05, 5.38, "trim", 0.14)
    balustrade(ew, 10)
    B.rect(ew[0], ew[1], 0.5, 1.5, 1.6, 4.2, mullions=1)
    B.rect(ew[0], ew[1], 0.5, 1.7, 6.0, 9.3, mullions=1)
    B.rect(ew[0], ew[1], 0.5, 1.4, 10.0, 11.8, mullions=1)
    # --- east facade 11 bays
    for i in range(11):
        u = -16.4 + i * 3.25; t = (u + 19.0) / 37.0
        B.rect(east[0], east[1], t, 1.55, 1.55, 4.45, mullions=1)
        B.rect(east[0], east[1], t, 1.55, 5.9, 9.25, mullions=1)
        B.rect(east[0], east[1], t, 1.55, 9.25, 9.65, mat="trim", trim=False, mullions=0)
        B.rect(east[0], east[1], t, 1.4, 9.95, 11.8, mullions=1)
    for i in range(12):
        u = -18.0 + i * 3.25; t = (u + 19.0) / 37.0
        if 0 < t < 1:
            B.rect(east[0], east[1], t, 0.6, 5.4, 11.95, mat="trim", trim=False, mullions=0)
    # --- west facades (buff brick, plainer) + recess face
    west_r = S(-0.6, 14.9, -19.0, 14.9)
    for seg, us, span in ((west_f, [15.5, 12.2, 8.9, 5.6, 2.3], (18.2, -0.6)),
                          (west_r, [-3.5, -6.8, -10.1, -13.4, -16.7], (-0.6, -19.0))):
        for u in us:
            t = (span[0] - u) / (span[0] - span[1])
            B.rect(seg[0], seg[1], t, 1.5, 1.55, 4.45, mullions=1)
            B.rect(seg[0], seg[1], t, 1.5, 5.9, 9.25, mullions=1)
            B.rect(seg[0], seg[1], t, 1.4, 9.95, 11.8, mullions=1)
        B.strip(seg[0], seg[1], 5.05, 5.38, "trim", 0.12)
    recess = S(-0.6, 20.4, -0.6, 14.9)
    B.rect(recess[0], recess[1], 0.5, 1.4, 5.9, 9.25, mullions=1)
    # --- rear: loading platform + marquee, 6 upper bays, doors
    rear = S(-19.0, 14.9, -19.0, -8.5)
    box_uv("trim", -21.2, -19.0, -4.0, 10.0, 0, 1.05)             # loading platform
    box_uv("roof", -21.6, -19.0, -4.4, 10.4, 4.55, 4.8)           # marquee canopy
    for i in range(6):
        v = -5.5 + i * 3.6; t = (14.9 - v) / 23.4
        B.rect(rear[0], rear[1], t, 1.5, 5.9, 9.25, mullions=1)
        B.rect(rear[0], rear[1], t, 1.4, 9.95, 11.8, mullions=1)
    for v in (0.0, 6.0):
        B.door(rear[0], rear[1], (14.9 - v) / 23.4, w=2.0, h0=1.05, h1=4.2,
               double=True, transom=False)
    # SE stair tower small windows (east + rear faces)
    st_e = S(-22.9, -16.4, -19.0, -16.4); st_r = S(-22.9, -8.5, -22.9, -16.4)
    for seg in (st_e, st_r):
        for h0 in (1.8, 6.2, 10.1):
            B.rect(seg[0], seg[1], 0.5, 0.95, h0, h0 + 1.7, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office and Courthouse--Billings", GERS, B,
        [0.72, 0.58, 0.42, 1], [0.36, 0.35, 0.33, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, 16.0,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Three stories on raised "
        "basement, flat roof, rusticated limestone first story + dressed "
        "limestone upper front/east (trim overlay on buff-brick wall), 7-bay "
        "front with 5 round-arch central bays + pilasters, 11-bay east facade, "
        "balustraded parapet 13.85m (area-default 6.5m rejected), west rear "
        "recess, rear loading platform, SE stair tower, rooftop penthouse "
        "16.0m from photos. OSM footprint used as rooted. No generator, no "
        "photo textures.", texture="brick")
