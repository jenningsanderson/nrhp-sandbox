#!/usr/bin/env python3
"""MANUAL bespoke: US Customs Building (91000152), 1935, Dutch Colonial
Revival, Sweetgrass border station. Read S7 (3 pp.) + Photos pp.1,3
(captions pp.2,4 blank).
Evidence: brick, gambrel roof + gables running north-south, front looks
west across highway, two stories + basement on slope (front/rear basement
doors at grade), English bond cream mortar, brick quoining projecting
1/2in at corners of building AND garages, green asbestos shingles, two
false chimneys with concrete caps, ten wooden gable dormers (5/side) with
pediments + relief pilasters painted white, roundheaded 8/8 dormer windows
with Gothic tracery, gable-end roundhead windows off-center toward front,
two wooden louvers high on each gable end, small 9-pane casement on back
(east) between two northernmost dormers, first-story straight soldier-brick
lintels + white keystones, paired front doors + transom, rear single door
with wooden pediment + steps, rear basement paired doors + windows in
exposed concrete foundation. Two four-car garage wings extend from either
gabled end running north-south, rear flush with main rear, hipped roofs,
four doorways each with round segmented arches in continuous arcade of
brick piers, four rear windows each, paired end windows with central
keystone, two basement garage doors rear of south garage. 1986 metal
addition rear of north garage (incompatible, p.1 right) NOT modelled;
removed 1956 automobile canopy NOT modelled (historic, gone at listing).
Photo p.3 front (west): 5 dormers, paired doors centre, paired windows,
4 arched garage doors each wing. Photo p.1 rear (east): 5 dormers + small
casement north, rear door elevated centre, wing rear windows, south-wing
basement garage doors, metal addition obscuring north wing rear.
FOOTPRINT FLAG (MAJOR/PARTIAL): Overture polygon 17.4 (N-S) x 11.5m (E-W)
is the MAIN BLOCK ONLY; garage wings (~14m each by photo proportion vs
main) are absent from the matched footprint. Model sculpts the full
evidence form extending ~14m north and south beyond the polygon; do not
fabricate to fit. Heights: manifest area-default 5.0/6.6m rejected;
modelled gambrel spring 5.6m, ridge 9.6m, false chimneys 10.7m, wing
eave 4.3m/hip 5.7m by photo proportion vs doors.
Local: u northward (main -8.7..8.7, wings to +/-22.7), v eastward
(-5.75 west front .. +5.75 east rear; wings v -3.6..5.75 rear-flush).
Axes from footprint (near axis-aligned).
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
 {'gersId':'4de21dad-cfab-45a2-ad1f-7505e905de0a','version':1,
  'outline':[[-111.9594559,48.998217],[-111.9595054,48.9982165],[-111.9595018,48.9980607],[-111.959454,48.9980611],[-111.9593474,48.9980622],[-111.9593511,48.9982181],[-111.9594559,48.998217]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000152", "4de21dad-cfab-45a2-ad1f-7505e905de0a"
EAVE, RIDGE = 5.6, 9.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # local frame: origin footprint centroid (0,0), u=north(y), v=east(x)
    def T(u, v): return [v, u]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def roofquad(a, bb, c, d, mat="roof"):
        B.roof_quad(mat, (a[0], a[1]), (bb[0], bb[1]), (c[0], c[1]), (d[0], d[1]))
    MU, MV = 8.7, 5.75           # main half-length / half-depth
    WU, WV0 = 22.7, -3.6         # wing outer end / wing front (rear flush +MV)
    # ---------- main block ----------
    front = S(-MU,-MV,MU,-MV); rear = S(MU,MV,-MU,MV)
    gable_n = S(MU,-MV,MU,MV); gable_s = S(-MU,MV,-MU,-MV)
    for seg in (front, rear, gable_n, gable_s):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)        # concrete foundation
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.10) # eave cornice
    # brick quoining at main corners (alternating trim blocks)
    for u, v in [(-MU,-MV),(MU,-MV),(-MU,MV),(MU,MV)]:
        for i in range(9):
            h = 0.65 + i*0.55
            seg = S(u, v, u, v + (0.55 if v < 0 else -0.55))
            B.rect(seg[0], seg[1], 0.5, 0.5, h, h+0.34, mat="trim", trim=False, mullions=0)
    # gambrel roof: lower steep slope to v+/-3.35@8.25, upper to ridge
    for sgn in (-1, 1):
        roofquad((T(-MU-0.25, sgn*(MV+0.3)),EAVE),(T(MU+0.25, sgn*(MV+0.3)),EAVE),
                 (T(MU+0.25, sgn*3.35),8.25),(T(-MU-0.25, sgn*3.35),8.25))
        roofquad((T(-MU-0.25, sgn*3.35),8.25),(T(MU+0.25, sgn*3.35),8.25),
                 (T(MU+0.25, 0),RIDGE),(T(-MU-0.25, 0),RIDGE))
    # gambrel gable-end wall profiles (fan)
    for u in (-MU, MU):
        prof = [(-MV,EAVE),(-3.35,8.25),(0,RIDGE),(3.35,8.25),(MV,EAVE)]
        cen = (T(u,0), 7.4)
        for (v0,h0),(v1,h1) in zip(prof, prof[1:]):
            g.triangle("wall", P(T(u,v0),h0), P(T(u,v1),h1), P(cen[0],cen[1]))
        # gable-end roundhead window off-center toward front (west, v<0)
        seg = S(u,-MV,u,MV) if u > 0 else S(u,MV,u,-MV)
        t = (-2.2+MV)/(2*MV) if u > 0 else 1-(-2.2+MV)/(2*MV)
        B.arch(seg[0], seg[1], t, 1.05, 6.15, 7.95, keystone=True)
        # two wooden louvers high on gable end
        for vv in (-1.5, 1.5):
            tt = (vv+MV)/(2*MV) if u > 0 else 1-(vv+MV)/(2*MV)
            B.rect(seg[0], seg[1], tt, 0.55, 8.35, 9.05, mat="trim", mullions=0)
    # ten gable dormers, five per slope, white pediment + pilasters
    def dormer(u, sgn):
        # dormer front plane at v=sgn*5.05, cheeks back into slope
        seg = S(u-0.75, sgn*5.05, u+0.75, sgn*5.05)
        if sgn > 0: seg = (seg[1], seg[0])
        B.wall(seg[0], seg[1], 7.85, "trim", 5.55, 0)
        B.arch(seg[0], seg[1], 0.5, 0.92, 5.95, 7.55)
        for du in (-0.68, 0.68):   # relief pilasters
            B.rect(seg[0], seg[1], 0.5+du/1.5, 0.16, 5.8, 7.7, mat="trim", trim=False, mullions=0)
        # pediment + gable roof back to gambrel slope
        g.triangle("trim", P(T(u-0.85,sgn*5.12),7.85), P(T(u+0.85,sgn*5.12),7.85),
                   P(T(u,sgn*5.12),8.45))
        roofquad((T(u-0.85,sgn*5.12),7.85),(T(u,sgn*5.12),8.45),
                 (T(u,sgn*3.2),8.6),(T(u-0.85,sgn*3.2),8.15))
        roofquad((T(u,sgn*5.12),8.45),(T(u+0.85,sgn*5.12),7.85),
                 (T(u+0.85,sgn*3.2),8.15),(T(u,sgn*3.2),8.6))
    for u in (-6.4,-3.2,0,3.2,6.4):
        dormer(u, -1); dormer(u, 1)
    # small casement on east slope between two northernmost dormers (text)
    seg = S(4.35, 4.55, 5.25, 4.55)
    B.rect((seg[1],seg[0])[0], (seg[1],seg[0])[1], 0.5, 0.62, 6.6, 7.45, mullions=2)
    # two false chimneys at ridge ends, concrete caps
    for u in (-7.7, 7.7):
        B.chimney(0, u, 8.6, 10.7, w=1.15, mat="wall")
    # front (west): paired doors centre, paired windows toward ends, keystones
    def atu(u): return (u+MU)/(2*MU)
    B.door(front[0], front[1], 0.5, w=1.9, h0=0.4, h1=2.95, double=True, transom=True)
    B.steps(front[0], front[1], 0.5, w=2.6, top=0.4, n=2)
    B.rect(front[0], front[1], 0.5, 0.3, 3.65, 4.05, mat="trim", trim=False, mullions=0)
    for u in (-7.3,-5.7,-2.6,2.6,5.7,7.3):
        B.rect(front[0], front[1], atu(u), 1.05, 1.25, 3.55, mullions=2)
        B.rect(front[0], front[1], atu(u), 0.26, 3.6, 3.98, mat="trim", trim=False, mullions=0)
    # rear (east): elevated single door + pediment, 4 windows, basement level
    def atr(u): return (MU-u)/(2*MU)
    B.door(rear[0], rear[1], 0.5, w=1.15, h0=1.45, h1=3.85, transom=True)
    g.triangle("trim", P(T(-0.95,MV+0.35),4.45), P(T(0.95,MV+0.35),4.45), P(T(0,MV+0.35),4.95))
    B.strip(S(-0.95,MV,0.95,MV)[0], S(-0.95,MV,0.95,MV)[1], 4.28, 4.45, "trim", 0.32)
    B.steps(rear[0], rear[1], 0.5, w=1.8, top=1.45, n=6)
    for u in (-6.2,-3.4,3.4,6.2):
        B.rect(rear[0], rear[1], atr(u), 1.05, 1.7, 3.95, mullions=2)
        B.rect(rear[0], rear[1], atr(u), 0.26, 4.0, 4.35, mat="trim", trim=False, mullions=0)
    # exposed basement rear: paired doors west(south) end + windows
    B.door(rear[0], rear[1], atr(-6.6), w=1.7, h0=0.05, h1=1.35, double=True, transom=False)
    for u in (-4.2, 2.8, 5.2):
        B.rect(rear[0], rear[1], atr(u), 0.85, 0.35, 1.25, mullions=2)
    # ---------- garage wings (beyond footprint, evidence form) ----------
    for sgn in (-1, 1):
        u0, u1 = (MU, WU) if sgn > 0 else (-WU, -MU)
        wf = S(u0, WV0, u1, WV0); wr = S(u1, MV, u0, MV)
        we = S(u1, WV0, u1, MV) if sgn > 0 else S(u1, MV, u1, WV0)
        for seg in (wf, wr, we):
            B.wall(seg[0], seg[1], 4.3, "wall")
            B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
            B.strip(seg[0], seg[1], 4.02, 4.3, "trim", 0.10)
        # hipped roof
        vm = (WV0+MV)/2; inset = 3.4
        ru0, ru1 = u0+ (inset if sgn<0 else 0.6), u1-(0.6 if sgn<0 else inset)
        roofquad((T(u0-0.25,WV0-0.3),4.3),(T(u1+0.25,WV0-0.3),4.3),(T(ru1,vm),5.7),(T(ru0,vm),5.7))
        roofquad((T(u1+0.25,MV+0.3),4.3),(T(u0-0.25,MV+0.3),4.3),(T(ru0,vm),5.7),(T(ru1,vm),5.7))
        g.triangle("roof", P(T(u1+0.25,WV0-0.3),4.3), P(T(u1+0.25,MV+0.3),4.3), P(T(ru1,vm),5.7))
        g.triangle("roof", P(T(u0-0.25,MV+0.3),4.3), P(T(u0-0.25,WV0-0.3),4.3), P(T(ru0,vm),5.7))
        # front arcade: 4 arched garage doors + brick piers between
        for i in range(4):
            uc = u0 + (i+0.5)*(u1-u0)/4
            t = (uc-u0)/(u1-u0)
            B.arch(wf[0], wf[1], t, 2.55, 0.08, 3.55, mat="trim")
            B.rect(wf[0], wf[1], t, 2.3, 0.08, 2.55, mat="trim", trim=False, mullions=0)
            for dt in (-0.045, 0, 0.045):
                B.rect(wf[0], wf[1], t+dt, 0.07, 0.08, 2.55, mat="accent", trim=False, mullions=0)
        for i in range(5):
            uc = u0 + i*(u1-u0)/4
            B.rect(wf[0], wf[1], (uc-u0)/(u1-u0), 0.55, 0.5, 4.02, mat="wall", trim=False, mullions=0)
        # rear: 4 windows (p.1); south wing basement garage doors
        for i in range(4):
            uc = u0 + (i+0.5)*(u1-u0)/4
            B.rect(wr[0], wr[1], 1-(uc-u0)/(u1-u0), 1.05, 1.7, 3.6, mullions=2)
        if sgn < 0:
            for uc in (-19.5, -15.8):
                B.rect(wr[0], wr[1], 1-(uc-u0)/(u1-u0), 2.4, 0.05, 1.45, mat="accent", mullions=2)
        # end: paired windows, central keystone
        for vv in (-0.6, 1.6):
            t = (vv-WV0)/(MV-WV0) if sgn > 0 else 1-(vv-WV0)/(MV-WV0)
            B.rect(we[0], we[1], t, 1.0, 1.7, 3.6, mullions=2)
        t = (0.5-WV0)/(MV-WV0) if sgn > 0 else 1-(0.5-WV0)/(MV-WV0)
        B.rect(we[0], we[1], t, 0.3, 3.65, 4.0, mat="trim", trim=False, mullions=0)
        # quoining at outer wing corners
        for v in (WV0, MV):
            for i in range(6):
                h = 0.6 + i*0.55
                seg = S(u1, v, u1, v + (0.55 if v < 0 else -0.55))
                B.rect(seg[0], seg[1], 0.5, 0.5, h, h+0.34, mat="trim", trim=False, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Customs Building", GERS, B,
        [0.50,0.30,0.23,1], [0.30,0.42,0.34,1], [0.16,0.20,0.24,1], EAVE, 10.7,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Dutch Colonial Revival brick: "
        "gambrel roof green shingles, 10 white pedimented dormers (5/side) roundhead "
        "windows, false chimneys, quoining, keystones, paired front doors, rear pedimented "
        "door + exposed basement, two 4-car garage wings with arched arcade doors + hip "
        "roofs. Spring 5.6m ridge 9.6m chimneys 10.7m by photo proportion (area-default "
        "rejected). FOOTPRINT PARTIAL: polygon is main block only, wings sculpted beyond "
        "it per evidence. 1986 metal addition + removed canopy omitted. No generator/textures.",
        texture="brick")
