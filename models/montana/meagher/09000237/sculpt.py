#!/usr/bin/env python3
"""MANUAL bespoke: Parberry Block East, White Sulphur Springs (09000237),
1891. Photos PDF is NPS not-digitized placeholder (1p, viewed); sculpted
from nomination Section 7 + continuation text only, labelled as such.
No generic generator.
Evidence: two-story rectangular brick, approx 40x80ft, two storefronts +
second-story rooms over full basement, south side E Main St, alley east,
common wall west (Parberry Building). Low-slope half-gable roof sloping
south, rolled asphalt, parapet surround N/E/W decorative brick capped
pressed iron, skylight centre, gutter/downspout south. North street facade:
4 brick pilasters with sandstone blocks dividing narrow central bay flanked
by wider bays; cast-iron storefront lintels with 4 rosettes each; corbelled
brick cornice at floor junction; west storefront centred entry flanked
large two-light display windows, 3 wood steps, recessed 1-light 6-panel
door, tall transom; central narrow bay multi-panel door + tall transom,
1 concrete step; east storefront remodelled similar, 3 concrete steps,
two-light windows canted at entry, brick half-walls, T-111 over clerestory,
1994/95 open porch shed roof over sidewalk on 4 bracketed round posts;
second story 6 one-over-one windows (3 east, 1 centre, 2 west), sandstone
belt sill course, rough granite lintel course, round arches of soldiered
brick with carved stone panels in arch, central large sandstone keystone,
narrow sandstone course + corbelled cap flanked recessed crosses above,
corbelled cornice below parapet, pilasters pressed-iron pedimented capitals
with paired small columns. East alley: stepped parapet, 10 boarded second
windows, 4 boarded first fixed windows jack-arch lintels, door south end,
faded painted ads. South rear stucco-covered, 2 ground + 4 second windows
covered, 2 doors. West common wall plain.
FOOTPRINT: Overture 13.28x25.04m vs text 12.19x24.38m (40x80ft), close;
rooted to footprint, flagged minor. Height not stated (manifest area
default rejected): storefront floor + second floor + parapet set eave/
parapet 8.5m, central pediment cap 9.35m by proportion of described floors.
Local: x east, y north (north facade y=+12.52); rotate -0.4deg.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'0cc567af-9735-4808-b13a-a326fde4b0eb','version':1,
  'outline':[[-110.9027508,46.5480925],[-110.9029242,46.5480933],[-110.9029263,46.5478668],[-110.902753,46.5478661],[-110.9027508,46.5480925]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "09000237", "0cc567af-9735-4808-b13a-a326fde4b0eb"
THETA = math.radians(-0.4)
X0, X1, Y0, Y1 = -6.64, 6.64, -12.52, 12.52
PARAPET, TOTAL = 8.5, 9.35

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            v = bucket[key]
            for i in range(0, len(v), 3):
                px, py = v[i], -v[i + 2]
                v[i], v[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    ctr = [0, 0]
    # main brick block to parapet; south wall stucco overlay (trim)
    for a, b in [([X0, Y1], [X1, Y1]), ([X1, Y1], [X1, Y0]),
                 ([X1, Y0], [X0, Y0]), ([X0, Y0], [X0, Y1])]:
        B.wall(a, b, PARAPET, "wall", 0, 0, ref=ctr)
    B.strip([X1, Y0], [X0, Y0], 0, 7.9, "trim", 0.05, ref=ctr)       # stucco south
    # half-gable low-slope roof sloping south behind parapet + skylight
    g.quad("roof", P([X0 + 0.15, Y1 - 0.15], 8.25), P([X1 - 0.15, Y1 - 0.15], 8.25),
           P([X1 - 0.15, Y0 + 0.1], 7.45), P([X0 + 0.15, Y0 + 0.1], 7.45), u=4, v=6)
    g.box("accent", [0, 8.15, 0.5], [2.2, 0.55, 3.0])                # skylight
    g.box("trim", [0, 8.48, 0.5], [2.45, 0.14, 3.25])
    # parapet pressed-iron cap N/E/W + corbelled cornice below parapet N/E
    for a, b in [([X0, Y1], [X1, Y1]), ([X1, Y1], [X1, Y0]), ([X0, Y0], [X0, Y1])]:
        B.strip(a, b, PARAPET - 0.16, PARAPET + 0.08, "accent", 0.13, ref=ctr)
        B.strip(a, b, PARAPET - 0.62, PARAPET - 0.34, "wall", 0.16, ref=ctr)
        B.strip(a, b, PARAPET - 0.34, PARAPET - 0.16, "wall", 0.24, ref=ctr)
    # east stepped parapet blocks
    for yy in (9.5, 4.5, -0.5, -5.5, -10.0):
        g.box("wall", [X1 + 0.05, PARAPET + 0.12, -yy], [0.42, 0.34, 2.6])
        g.box("accent", [X1 + 0.05, PARAPET + 0.32, -yy], [0.5, 0.09, 2.75])
    north = ([X0, Y1], [X1, Y1])
    def tn(x): return (x - X0) / (X1 - X0)
    # pilasters with sandstone blocks at each story + pedimented capitals
    for x in (-6.25, -1.35, 1.35, 6.25):
        B.pilaster(north[0], north[1], tn(x), 0.62, 0.15, PARAPET - 0.55, ref=ctr)
        for hh in (4.35, 7.75):
            B.rect(north[0], north[1], tn(x), 0.78, hh, hh + 0.42, "trim", 0.20, ref=ctr)
        # pedimented capital: small triangle prism at parapet
        g.triangle("accent", P([x - 0.5, Y1 + 0.18], PARAPET - 0.55),
                   P([x + 0.5, Y1 + 0.18], PARAPET - 0.55), P([x, Y1 + 0.18], PARAPET + 0.05))
        for dx in (-0.22, 0.22):   # paired small columns under capital
            B.column([x + dx, Y1 + 0.20], 0.07, PARAPET - 1.15, PARAPET - 0.55)
    # corbelled cornice at storey junction + cast-iron lintels with rosettes
    B.strip(north[0], north[1], 4.42, 4.78, "wall", 0.18, ref=ctr)
    B.strip(north[0], north[1], 4.78, 4.95, "wall", 0.26, ref=ctr)
    for cx in (-3.8, 3.8):
        B.rect(north[0], north[1], tn(cx), 4.3, 3.95, 4.42, "accent", 0.14, ref=ctr)
        for dx in (-1.6, -0.55, 0.55, 1.6):
            B.disc(north[0], north[1], tn(cx + dx), 0.34, 4.18, "trim", 0.17, ref=ctr)
    # storefronts west + east: centred door, two-light display windows
    for cx, halfwall in [(-3.8, False), (3.8, True)]:
        B.door(north[0], north[1], tn(cx), w=1.15, h0=0.45, h1=3.05, ref=ctr, transom_h=0.75)
        B.steps(north[0], north[1], tn(cx), w=1.9, top=0.45, nsteps=3, ref=ctr)
        for dx in (-1.55, 1.55):
            B.window(north[0], north[1], tn(cx + dx), 1.75, 0.75, 3.85, mullions=1, ref=ctr)
            if halfwall:   # east brick half-walls below windows
                B.rect(north[0], north[1], tn(cx + dx), 1.85, 0.1, 0.72, "wall", 0.10, ref=ctr)
    # T-111 band over east clerestory
    B.rect(north[0], north[1], tn(3.8), 4.3, 3.62, 3.95, "trim", 0.11, ref=ctr)
    # central narrow bay door + step
    B.door(north[0], north[1], 0.5, w=1.05, h0=0.22, h1=3.0, ref=ctr, transom_h=0.85)
    B.steps(north[0], north[1], 0.5, w=1.5, top=0.22, nsteps=1, ref=ctr)
    # 1994/95 open porch over east storefront sidewalk
    g.quad("roof", P([1.55, Y1 + 2.05], 3.32), P([6.05, Y1 + 2.05], 3.32),
           P([6.05, Y1], 3.78), P([1.55, Y1], 3.78), u=3, v=1)
    g.box("wall", [3.8, 3.28, -(Y1 + 2.0)], [4.6, 0.22, 0.18])       # beam
    for x in (1.85, 3.15, 4.45, 5.75):
        B.column([x, Y1 + 1.95], 0.15, 0.0, 3.3, mat="wall", seg=10)
    # second story: 6 arched 1/1 windows (2W + centre + 3E), belt + lintel
    B.strip(north[0], north[1], 5.28, 5.52, "trim", 0.12, ref=ctr)   # sandstone sill belt
    B.strip(north[0], north[1], 7.42, 7.68, "trim", 0.10, ref=ctr)   # granite lintel course
    for x in (-5.15, -2.95, 0.0, 2.75, 4.35, 5.85):
        B.arch(north[0], north[1], tn(x), 0.98, 5.55, 7.55, ref=ctr, mullion=True)
        if x == 0.0:  # large sandstone keystone, central arch
            B.rect(north[0], north[1], 0.5, 0.34, 7.30, 7.85, "trim", 0.13, ref=ctr)
        B.rect(north[0], north[1], tn(x), 0.5, 7.12, 7.40, "trim", 0.10, ref=ctr)  # carved panel
    # central pressed-iron pediment + corbelled cap + recessed crosses
    g.triangle("accent", P([-1.15, Y1 + 0.20], PARAPET - 0.5),
               P([1.15, Y1 + 0.20], PARAPET - 0.5), P([0, Y1 + 0.20], TOTAL))
    B.rect(north[0], north[1], 0.5, 1.7, 7.78, 8.02, "trim", 0.14, ref=ctr)
    for dx in (-0.95, 0.95):   # recessed crosses (trim inlay)
        B.rect(north[0], north[1], tn(dx), 0.14, 7.95, 8.42, "trim", 0.10, ref=ctr)
        B.rect(north[0], north[1], tn(dx), 0.42, 8.12, 8.26, "trim", 0.10, ref=ctr)
    # east alley elevation: 10 boarded upper, 4 boarded lower, door S end
    east = ([X1, Y1], [X1, Y0])
    def te(y): return (Y1 - y) / (Y1 - Y0)
    for i in range(10):
        y = 10.6 - i * 2.25
        B.window(east[0], east[1], te(y), 0.92, 5.55, 7.45, mat="trim", ref=ctr)
    for y in (8.5, 4.0, -0.5, -5.0):
        B.window(east[0], east[1], te(y), 0.95, 1.5, 3.5, mat="trim", ref=ctr)
        B.rect(east[0], east[1], te(y), 1.15, 3.55, 3.85, "wall", 0.10, ref=ctr)  # jack arch
    B.door(east[0], east[1], te(-10.2), w=1.05, h0=0.15, h1=2.9, ref=ctr)
    # faded painted ads omitted as geometry (lettering not fabricated; see REVIEW)
    # south rear: covered windows (2+4) + 2 doors, gutter/downspout
    south = ([X1, Y0], [X0, Y0])
    def ts(x): return (X1 - x) / (X1 - X0)
    for x in (-4.2, -1.4, 1.4, 4.2):
        B.window(south[0], south[1], ts(x), 0.95, 5.55, 7.45, mat="trim", ref=ctr)
    for x in (-4.2, 4.2):
        B.window(south[0], south[1], ts(x), 0.95, 1.5, 3.5, mat="trim", ref=ctr)
    for x in (-1.6, 1.6):
        B.door(south[0], south[1], ts(x), w=1.05, h0=0.15, h1=2.9, ref=ctr)
    g.box("accent", [0, 7.55, -(Y0 - 0.18)], [X1 - X0, 0.16, 0.16])  # gutter
    g.box("accent", [5.9, 3.75, -(Y0 - 0.18)], [0.14, 7.5, 0.14])    # downspout
    # west common wall: plain, parapet only (no openings invented)
    rotate(B)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Parberry Block East", GERS, B,
                [0.52, 0.30, 0.22, 1], [0.34, 0.33, 0.32, 1], [0.18, 0.20, 0.23, 1],
                PARAPET, TOTAL,
                "Manual bespoke from nomination Section 7 text only (Photos PDF is NPS "
                "not-digitized placeholder). Two-story brick Western Commercial block: "
                "pilastered north storefront facade, cast-iron lintels/rosettes, central "
                "bay pressed-iron pediment, 6 arched second windows, east porch, boarded "
                "east alley windows, stucco south rear, half-gable roof behind parapet; "
                "parapet 8.5m pediment 9.35m estimated. Footprint 13.3x25.0m vs text "
                "40x80ft flagged minor. No generator, no photo textures.",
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
        _repo / "models/montana/by-gers/0cc567af-9735-4808-b13a-a326fde4b0eb/model.gltf",
        _here.parent / "models-by-gers/0cc567af-9735-4808-b13a-a326fde4b0eb.gltf",
        _repo / "public/models/montana/09000237.gltf",
        _here / "model.gltf",
        _here / "09000237.gltf",
        _here / "0cc567af-9735-4808-b13a-a326fde4b0eb.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 09000237 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 09000237 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
