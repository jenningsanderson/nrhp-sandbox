#!/usr/bin/env python3
"""MANUAL bespoke: Hellgate Lodge 383 BPOE / Elks Lodge (90000661), Missoula.
Read S7 + Photos p.1 (view NE: west gallery facade left, south Front St
facade right, ELKS sign, ivory ground floor) + p.3 (west facade close:
4 Ionic fluted columns, 3 gallery bays, arched 2nd windows, paired 3rd
windows w/ balconies, dentil cornice, ornamental central parapet, entry
canopy slab). Evidence: square 3-story brick+terra cotta, flat roof,
dentilated terra cotta cornice w/ modillions + scrolled brackets, centered
ornamental parapet 'BPOE' (modeled w/o lettering), polychrome quoined
corners, recessed arcaded gallery upper two stories, wrought-iron arcade
railing, terra tile window surrounds w/ scrolled brackets, flanking 3/1
(3rd) + 1/1 (2nd) windows, south side identical minus gallery + steel fire
escape, north alley stretcher brick w/ header-relief arched windows, two
Tudor-arch 2nd openings, some infilled, north fire escape, ground floor
1950 ivory high-fire brick, glass-block windows, protruding entry w/ plate
glass doors/windows, flat aluminum canopy, stacked perpendicular ELKS sign
(modeled w/o lettering).
Principal facade west on Pattee St; south secondary on Front St (text).
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is a 55x51m rotated hexagon
covering the whole block incl neighbours, not the square lodge. Model is
29m (Front) x 27m (Pattee) placed at the polygon SW corner (Front/Pattee
intersection) aligned to its perpendicular street edges; rest of polygon
left empty. Height Overture 13.48m retained as cornice/parapet zone.
Local: u east along Front St edge, v north along Pattee St edge, origin at
polygon SW vertex inset 0.6m."""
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
 {'gersId':'d9cbee4d-bf70-48ab-825d-a89ac5b52f12','version':3,
  'outline':[[-113.9933414,46.8702265],[-113.9929054,46.8701053],[-113.9928094,46.8702642],[-113.9927179,46.8702424],[-113.9926205,46.8704113],[-113.9931437,46.8705623],[-113.9933414,46.8702265]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000661", "d9cbee4d-bf70-48ab-825d-a89ac5b52f12"
EU = (0.927, -0.374); EV = (0.374, 0.927)      # Front St / Pattee St axes
ORIGIN = (-25.2, -11.4)                        # inset from SW polygon vertex
def T(u, v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U1, V1 = 29.0, 27.0
GND, CORN, TOP = 4.3, 12.55, 13.48
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(U1/2, V1/2))
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    faces = {"south": S(0,0,U1,0), "east": S(U1,0,U1,V1),
             "north": S(U1,V1,0,V1), "west": S(0,V1,0,0)}
    for name, seg in faces.items():
        if name == "west":
            # flanking piers full height; centre open gallery above ground floor
            for (v0, v1) in ((0, 7), (20, V1)):
                s2 = S(0, v1, 0, v0); B.wall(s2[0], s2[1], CORN, "wall")
            s2 = S(0, 20, 0, 7); B.wall(s2[0], s2[1], GND+0.55, "wall")          # below gallery
            B.wall(s2[0], s2[1], CORN, "wall", CORN-0.35, 0)                      # entablature above
        else:
            B.wall(seg[0], seg[1], CORN, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    # flat roof slab + parapet
    g.quad("roof", P(T(0.4,0.4),12.7), P(T(U1-0.4,0.4),12.7),
           P(T(U1-0.4,V1-0.4),12.7), P(T(0.4,V1-0.4),12.7), u=6, v=6, normal=[0,1,0])
    for seg in faces.values():
        B.strip(seg[0], seg[1], CORN, TOP-0.35, "wall", 0.10)
        B.strip(seg[0], seg[1], TOP-0.5, TOP-0.35, "trim", 0.22)   # cornice cap
        B.strip(seg[0], seg[1], CORN-0.35, CORN, "trim", 0.20)      # dentil band backing
        # dentils
        n = int(28/0.55)
        for i in range(n):
            B.rect(seg[0], seg[1], (i+0.5)/n, 0.26, CORN-0.33, CORN-0.05, mat="trim", trim=False, mullions=0)
        # terra banding + medallion frieze between ground and 2nd (W/S mainly)
    for name in ("west", "south"):
        seg = faces[name]
        # segmented strips (avoid large-quad depth artifacts in review renderer)
        for i in range(8):
            a = [seg[0][0]+(seg[1][0]-seg[0][0])*i/8, seg[0][1]+(seg[1][1]-seg[0][1])*i/8]
            bb = [seg[0][0]+(seg[1][0]-seg[0][0])*(i+1)/8, seg[0][1]+(seg[1][1]-seg[0][1])*(i+1)/8]
            B.strip(a, bb, GND, GND+0.55, "trim", 0.14)
            B.strip(a, bb, 0.5, GND, "trim", 0.09)                    # ivory ground floor
        for i in range(12):
            B.disc(seg[0], seg[1], (i+0.5)/12, 0.34, GND+0.28, "wall", 0.17)
    # quoined corners (alternating polychrome blocks, upper floors)
    for (u, v) in ((0,0),(U1,0),(U1,V1),(0,V1)):
        for i in range(9):
            h = GND+0.6+i*0.86
            lbox("trim", u-0.34, u+0.34, v-0.34, v+0.34, h, h+0.42)
    # ---- WEST principal facade: recessed gallery v 7..20, back wall u=2.3
    wf = faces["west"]  # from (0,V1) to (0,0): t = 1 - v/V1
    def wt(v): return 1 - v/V1
    # gallery recess: open between piers, back wall + returns
    back = S(2.3, 20, 2.3, 7)
    B.wall(back[0], back[1], CORN-0.35, "wall", GND+0.55, 0)
    for v in (7, 20):
        ret = S(0, v, 2.3, v); B.wall(ret[0], ret[1], CORN-0.35, "wall", GND+0.55, 0)
    def bt(v): return (20-v)/13.0
    for v in (9.2, 13.5, 17.8):   # 3 gallery bays
        B.arch(back[0], back[1], bt(v), 2.5, 5.6, 8.6)                 # 2nd large arched
        B.rect(back[0], back[1], bt(v), 2.5, 8.75, 9.25, mat="trim", trim=False, mullions=2)  # transom band
        B.rect(back[0], back[1], bt(v), 1.9, 9.7, 11.9, mullions=1)    # 3rd paired
        # balcony slab + railing at 3rd window, scrolled bracket below
        lbox("trim", 1.55, 2.35, v-1.25, v+1.25, 9.45, 9.62)
        lbox("accent", 1.58, 1.66, v-1.25, v+1.25, 10.35, 10.45)
        B.disc(back[0], back[1], bt(v), 0.4, 9.15, "trim", 0.1)
    # 4 Ionic columns + capitals, arcade railing, gallery floor slab/canopy
    for v in (7.3, 11.35, 15.65, 19.7):
        c = T(0.45, v); B.column(c[0], c[1], GND+0.55, CORN-0.75, r=0.42, mat="trim")
        lbox("trim", 0.0, 0.95, v-0.55, v+0.55, CORN-0.85, CORN-0.4)
    lbox("trim", -0.55, 2.35, 6.6, 20.4, GND+0.28, GND+0.58)            # slab over entry
    lbox("accent", 0.18, 0.28, 7.0, 20.0, GND+1.45, GND+1.55)           # iron railing top
    for i in range(26):
        lbox("accent", 0.19, 0.27, 7.2+i*0.5, 7.28+i*0.5, GND+0.58, GND+1.45)
    # flanking west bays
    for v in (3.6, 23.4):
        B.rect(wf[0], wf[1], wt(v), 1.25, 5.7, 8.5, mullions=0)         # 2nd 1/1
        B.rect(wf[0], wf[1], wt(v), 1.25, 9.7, 11.9, mullions=0)        # 3rd 3/1
        B.disc(wf[0], wf[1], wt(v), 0.38, 9.25, "trim", 0.1)            # scrolled bracket disc
    # ornamental central parapet (no lettering) + crest
    lbox("trim", -0.15, 0.55, 10.2, 16.8, TOP-0.35, TOP+0.55)
    B.rect(wf[0], wf[1], wt(13.5), 4.6, TOP-0.05, TOP+0.38, mat="wall", trim=False, mullions=0)
    c = T(0.2, 13.5); g.cylinder("trim", [c[0], TOP+0.55, -c[1]], 0.55, 0.75, segments=12)
    # west ground: protruding entry, plate glass, canopy, sign, glass block
    lbox("trim", -1.25, 0.1, 10.6, 16.4, 0.5, 3.55)
    entry = S(-1.25, 16.4, -1.25, 10.6)
    B.rect(entry[0], entry[1], 0.5, 2.7, 0.55, 3.15, mullions=1)
    B.rect(entry[0], entry[1], 0.5, 4.6, 3.2, 3.55, mat="accent", trim=False, mullions=2)
    lbox("accent", -2.1, 0.15, 10.1, 16.9, 3.62, 3.78)                  # aluminum canopy
    for v in (5.2, 8.2, 18.8, 21.8):
        B.rect(wf[0], wf[1], wt(v), 0.85, 1.5, 3.3, mat="trim", mullions=0)  # glass block
    # stacked perpendicular ELKS sign (blank panels, no lettering)
    lbox("trim", -2.3, -0.5, 5.7, 5.9, 5.5, 7.3)
    lbox("accent", -2.3, -0.5, 5.7, 5.9, 4.55, 5.4)
    # ---- SOUTH facade: 6 upper bays, ivory ground, fire escape
    sf = faces["south"]
    for i in range(6):
        t = (i+0.5)/6
        B.rect(sf[0], sf[1], t, 1.3, 5.7, 8.5, mullions=0)
        B.rect(sf[0], sf[1], t, 1.3, 9.7, 11.9, mullions=0)
        B.disc(sf[0], sf[1], t, 0.36, 9.25, "trim", 0.1)
        B.rect(sf[0], sf[1], t, 1.5, 1.3, 3.35, mullions=1)
    # south fire escape near east end (u 23..27.5)
    for h in (4.9, 8.9):
        lbox("accent", 23.0, 27.6, -1.05, -0.12, h, h+0.12)
        lbox("accent", 23.0, 27.6, -1.05, -0.95, h+0.95, h+1.05)
    for i in range(9):
        lbox("accent", 23.3+i*0.48, 23.75+i*0.48, -0.95, -0.2, 8.75-i*0.44, 8.88-i*0.44)
        lbox("accent", 23.3+i*0.48, 23.75+i*0.48, -0.95, -0.2, 4.75-i*0.52, 4.88-i*0.52)
    # ---- NORTH alley facade: arched windows, 2 Tudor, infill, fire escape
    nf = faces["north"]  # (U1,V1)->(0,V1), t = 1-u/U1
    for i, u in enumerate((4.5, 9.5, 14.5, 19.5, 24.5)):
        t = 1-u/U1
        if i in (1, 3):
            B.arch(nf[0], nf[1], t, 2.0, 5.5, 8.7)                      # Tudor-arch openings
        elif i == 2:
            B.rect(nf[0], nf[1], t, 1.25, 5.7, 8.5, mat="wall", trim=True, mullions=0)  # brick infill
        else:
            B.arch(nf[0], nf[1], t, 1.25, 5.7, 8.5)
        B.arch(nf[0], nf[1], t, 1.25, 9.7, 11.9)
        B.rect(nf[0], nf[1], t, 1.1, 1.2, 3.2, mullions=0)
    for h in (4.9, 8.9):
        lbox("accent", 11.0, 15.6, V1+0.12, V1+1.05, h, h+0.12)
    for i in range(9):
        lbox("accent", 11.3+i*0.48, 11.75+i*0.48, V1+0.2, V1+0.95, 8.75-i*0.44, 8.88-i*0.44)
    # ---- EAST rear: plain regular windows (inferred, unseen)
    ef = faces["east"]
    for i in range(5):
        t = (i+0.5)/5
        B.rect(ef[0], ef[1], t, 1.25, 5.7, 8.5, mullions=0)
        B.rect(ef[0], ef[1], t, 1.25, 9.7, 11.9, mullions=0)
        B.rect(ef[0], ef[1], t, 1.25, 1.3, 3.35, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hellgate Lodge 383 BPOE", GERS, B,
        [0.52,0.34,0.27,1], [0.36,0.34,0.32,1], [0.15,0.19,0.24,1], CORN, TOP+1.3,
        "Manual bespoke from S7+Photos pp.1,3 viewed. Square 3-story brick/terra-cotta Neoclassical, "
        "flat roof, dentil cornice, ornamental west parapet (no lettering), recessed 3-bay arcaded "
        "gallery w/ 4 Ionic columns + iron railing + balconies, quoined corners, ivory 1950 ground "
        "floor, protruding plate-glass entry + canopy + blank stacked sign, south 6-bay facade + fire "
        "escapes, north alley arched/Tudor/infilled windows. Cornice 12.55m parapet ~13.5m (Overture "
        "13.48m retained), crest 14.78m. FOOTPRINT MAJOR MISMATCH: polygon 55x51m whole block; "
        "29x27m lodge at SW Front/Pattee corner. No generator, no photo textures.",
        texture="brick")

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/d9cbee4d-bf70-48ab-825d-a89ac5b52f12/model.gltf",
        _here.parent / "models-by-gers/d9cbee4d-bf70-48ab-825d-a89ac5b52f12.gltf",
        _repo / "public/models/montana/90000661.gltf",
        _here / "model.gltf",
        _here / "90000661.gltf",
        _here / "d9cbee4d-bf70-48ab-825d-a89ac5b52f12.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000661 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000661 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
