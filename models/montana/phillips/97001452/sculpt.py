#!/usr/bin/env python3
"""MANUAL bespoke: Saco Mercantile, Saco (97001452).
Read Section 7 + continuation p.1, viewed Photos pp.1,3,5,7 (cache-first).
Evidence: 2-story brick Western Commercial, stone foundation, south front
symmetrical bipartite: central entrance flanked by display windows, lower
panel, transom across top, engaged pilasters enframing storefront + third
pilaster dividing upper into two parts each 2 double-hung windows, flat
brick arches, continuous stone sill, ornate metal+brick cornice (corbeled
stretcher, recessed panels, projecting metal cornice w/ garland frieze),
short brick parapet to secondary cornice, brick coping, 3 pilaster caps.
Side walls plainer, flat arches, lug sills, 1/1 sash; west 2nd-floor
doorway at midpoint (stair gone), rear door+pair windows, painted sign
'Lee/Union-Alls-Overalls/WHIZITS' (panel modeled, lettering not textured);
east historically abutted 1-story (lean-to in photo p.5 not subject);
parapets step down to rear. Rear (north): double doorway NE corner
(elevator), center single door tall transom, window east of center, pair
west, upper 3 windows center dropped (stair light). Alterations photo p.1:
storefront glazing replaced, entry at plane, brick bulkhead, transom
covered corrugated, upper front windows boarded, corrugated band across
mid-facade. Sculpted as photographed (boarded/corrugated), flagged.
FOOTPRINT MISMATCH MAJOR: Overture/OSM w340734407 local u=ESE,v=NNE
(rot -31.3deg) merges a western neighbour (u -11.47..-2.26) and notches
the mercantile NW quadrant; photos/text show exposed west wall + full-width
rear. Sculpted full rectangle u -2.55..11.17 (13.72m) x v -13.25..16.77
(30.02m); west-neighbour footprint left empty, NW quadrant beyond notch
inferred. No Overture height; parapet 8.7m by photo ratio vs 13.72m front."""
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
 {'gersId':'91301958-9d1f-403b-b4bf-6b04e171213c','version':1,
  'outline':[[-107.3433948,48.4567672],[-107.3434974,48.4568097],[-107.3436934,48.4566015],[-107.3435908,48.456559],[-107.3434356,48.4564959],[-107.3434309,48.4565009],[-107.3432206,48.4567262],[-107.3432926,48.4567557],[-107.3433586,48.4566853],[-107.3434401,48.4567191],[-107.3433948,48.4567672]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "97001452", "91301958-9d1f-403b-b4bf-6b04e171213c"
ANG = math.radians(-31.3); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
U0, U1, V0, V1 = -2.55, 11.17, -13.25, 16.77
PAR, COR = 8.70, 7.75  # parapet / cornice base

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    C((U0+U1)/2, (V0+V1)/2)
    E = {"S": seg(U0, V0, U1, V0), "E": seg(U1, V0, U1, V1),
         "N": seg(U1, V1, U0, V1), "W": seg(U0, V1, U0, V0)}
    for s in "SENW":
        B.wall(*E[s], PAR, "wall", 0.0)
        B.strip(*E[s], 0, 0.65, "trim", 0.09)          # stone foundation
    # flat roof behind parapet
    box("roof", U0+0.25, U1-0.25, V0+0.25, V1-0.25, PAR-0.95, PAR-0.82)
    # stepped side parapets: cap strips stepping down to rear (photo/text)
    for s, (a, b) in [("W", (U0, V0)), ("E", (U1, V0))]:
        pass
    for i, (v0, v1, h) in enumerate([(V0, -3, PAR), (-3, 7, PAR-0.35), (7, V1, PAR-0.70)]):
        C((U0+U1)/2, (v0+v1)/2)
        B.strip(*seg(U0, v1, U0, v0), h-0.22, h, "trim", 0.14)
        B.strip(*seg(U1, v0, U1, v1), h-0.22, h, "trim", 0.14)
    C((U0+U1)/2, (V0+V1)/2)
    B.strip(*E["N"], PAR-0.92, PAR-0.70, "trim", 0.14)
    # --- front cornice stack ---
    B.strip(*E["S"], COR-0.28, COR, "wall", 0.20)      # corbeled stretcher
    for i in range(24):
        B.poly(*E["S"], (i+0.5)/24, 0.22, [(-.5, COR-0.28), (.5, COR-0.28), (.5, COR), (-.5, COR)], "trim", 0.24)
    B.strip(*E["S"], COR, COR+0.42, "wall", 0.10)      # recessed panels band
    for u in (0.9, 7.7):                              # recessed brick panels
        B.poly(*E["S"], (u-U0)/(U1-U0), 4.6, [(-.5, COR+0.06), (.5, COR+0.06), (.5, COR+0.36), (-.5, COR+0.36)], "roof", 0.13)
    B.strip(*E["S"], COR+0.42, COR+0.68, "trim", 0.34) # projecting metal cornice
    for i in range(12):                               # garlands on frieze
        B.disc(*E["S"], (i+0.5)/12, 0.42, COR+0.55, "wall", 0.37, seg=10)
    B.strip(*E["S"], PAR-0.20, PAR, "trim", 0.16)      # secondary cornice/coping
    # pilasters: corners + center, full height, caps
    for u, h0 in [(U0+0.42, 0.65), ((U0+U1)/2, 4.92), (U1-0.42, 0.65)]:  # center pilaster upper only
        B.poly(*E["S"], (u-U0)/(U1-U0), 0.78, [(-.5, h0), (.5, h0), (.5, PAR-0.20), (-.5, PAR-0.20)], "wall", 0.16)
        B.poly(*E["S"], (u-U0)/(U1-U0), 0.98, [(-.5, PAR-0.20), (.5, PAR-0.20), (.5, PAR+0.12), (-.5, PAR+0.12)], "trim", 0.20)
    # upper front: 4 boarded windows, flat arches, continuous sill
    B.strip(*E["S"], 4.92, 5.08, "trim", 0.18)
    for u in (-0.55, 2.05, 6.57, 9.17):
        t = (u-U0)/(U1-U0)
        B.poly(*E["S"], t, 1.18, [(-.5, 7.28), (.5, 7.28), (.5, 7.48), (-.5, 7.48)], "trim", 0.10)  # flat arch
        B.rect(*E["S"], t, 0.92, 5.08, 7.28, "trim", True, 0)  # boarded
    # storefront: corrugated band (alteration), transom, displays, center doors
    B.strip(*E["S"], 4.18, 4.92, "roof", 0.12)         # corrugated metal band
    for i in range(36):
        B.poly(*E["S"], (i+0.5)/36, 0.09, [(-.5, 4.20), (.5, 4.20), (.5, 4.90), (-.5, 4.90)], "accent", 0.15)
    B.strip(*E["S"], 3.52, 4.18, "trim", 0.10)         # covered transom
    B.strip(*E["S"], 0, 0.72, "wall", 0.12)            # brick bulkhead
    for u in (0.75, 7.87):
        B.rect(*E["S"], (u-U0)/(U1-U0), 3.20, 0.78, 3.48, "accent", True, 2)
    B.door(*E["S"], 0.5, w=1.85, h0=0.08, h1=3.48, double=True, transom=False)
    for u in (2.95, 5.67):                            # sidelights
        B.rect(*E["S"], (u-U0)/(U1-U0), 0.62, 0.78, 3.48, "accent", True, 0)
    # --- west wall: upper row, mid 2nd-floor door, Lee sign panel, rear door+pair ---
    def vwin(face, vc, v0, v1, w=0.92, h0=5.05, h1=7.25, mat="accent"):
        B.rect(*face, (vc-v0)/(v1-v0), w, h0, h1, mat, True, 0)
        B.poly(*face, (vc-v0)/(v1-v0), w+0.22, [(-.5, h1), (.5, h1), (.5, h1+0.18), (-.5, h1+0.18)], "trim", 0.10)
    for v in (-10.5, -6.8, 5.2, 8.6, 11.8, 14.8):
        vwin(E["W"], v, V1, V0, mat="trim" if v < 0 else "accent")  # front pair boarded (photo)
    B.door(*E["W"], (1.7-V1)/(V0-V1), w=0.95, h0=4.55, h1=7.25, transom=False)  # stairless door
    # painted sign panel (lettering not textured)
    B.poly(*E["W"], (1.0-V1)/(V0-V1), 8.6, [(-.5, 1.25), (.5, 1.25), (.5, 3.25), (-.5, 3.25)], "trim", 0.08)
    B.poly(*E["W"], (1.0-V1)/(V0-V1), 8.6, [(-.5, 1.25), (.5, 1.25), (.5, 1.45), (-.5, 1.45)], "accent", 0.11)
    vwin(E["W"], 12.6, V1, V0, h0=1.55, h1=3.55); vwin(E["W"], 14.3, V1, V0, h0=1.55, h1=3.55)
    B.door(*E["W"], (10.2-V1)/(V0-V1), w=0.95, h0=0.10, h1=2.75, transom=False)
    # --- east wall: upper row, white-painted lower (photo p.5), few lower ---
    B.strip(*E["E"], 0.65, 3.95, "trim", 0.06)
    for v in (-10.5, -6.8, -3.1, 0.6, 4.3, 8.0, 11.7, 14.9):
        vwin(E["E"], v, V0, V1)
    for v in (-8.5, 9.5, 13.5):
        vwin(E["E"], v, V0, V1, h0=1.55, h1=3.55)
    B.door(*E["E"], (-1.0-V0)/(V1-V0), w=0.95, h0=0.10, h1=2.75, transom=False)
    # --- rear: double NE, center door+transom, window E, pair W, upper 3 center dropped ---
    def twin(uc, **kw):
        B.rect(*E["N"], (uc-U1)/(U0-U1), kw.pop("w", 0.95), kw.pop("h0", 5.05), kw.pop("h1", 7.25), "accent", True, 0)
    twin(9.6); twin(4.31, h0=4.55, h1=6.75); twin(-0.9)   # upper, center dropped
    B.door(*E["N"], (9.9-U1)/(U0-U1), w=1.85, h0=0.08, h1=2.95, double=True, transom=False)
    B.door(*E["N"], (4.31-U1)/(U0-U1), w=0.98, h0=0.08, h1=2.65, transom=True)
    twin(6.9, h0=1.55, h1=3.55); twin(1.2, h0=1.55, h1=3.55); twin(-0.6, h0=1.55, h1=3.55)
    # chimney NW rear corner (photo p.7 right = west)
    box("wall", U0+0.15, U0+0.95, V1-1.05, V1-0.25, PAR-0.7, PAR+0.85)
    box("trim", U0+0.05, U0+1.05, V1-1.15, V1-0.15, PAR+0.72, PAR+0.92)
    return B

def main():
    B = build()
    write_model(REF, "Saco Mercantile", GERS, B,
                [0.60, 0.38, 0.27, 1], [0.42, 0.42, 0.44, 1], [0.15, 0.16, 0.18, 1],
                PAR, PAR+0.92,
                "Manual bespoke from NRHP Section 7+continuation and Photos pp.1,3,5,7 viewed; "
                "parapet 8.7m photo ratio (no Overture height), chimney 9.62m. Footprint merges west neighbour "
                "and notches NW quadrant - full rectangle sculpted per text/photos, flagged. Boarded/corrugated "
                "alterations as photographed. No generic generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()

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
        _repo / "models/montana/by-gers/91301958-9d1f-403b-b4bf-6b04e171213c/model.gltf",
        _here.parent / "models-by-gers/91301958-9d1f-403b-b4bf-6b04e171213c.gltf",
        _repo / "public/models/montana/97001452.gltf",
        _here / "model.gltf",
        _here / "97001452.gltf",
        _here / "91301958-9d1f-403b-b4bf-6b04e171213c.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 97001452 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 97001452 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
