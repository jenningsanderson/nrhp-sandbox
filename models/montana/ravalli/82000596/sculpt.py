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
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'f974ff15-0a8f-4bff-89c0-7a0449b20a20','version':2,
  'outline':[[-114.0845822,46.5088711],[-114.0845756,46.5089037],[-114.0847624,46.5089216],[-114.084784,46.5088148],[-114.0845591,46.5087932],[-114.0845441,46.5088675],[-114.0845822,46.5088711]]},
]
footprints.use(FOOTPRINTS, name='May, George, House')
from _t4_helpers import F, finish
# George May House, Stevensville. Text: 2st neo-classical frame, concrete
# block foundation half basement, soft cream, dark chocolate storm windows,
# gable roof composition shingles, double-stack chimney, fanlights in 3
# gable ends attic, 3 bay windows beveled glass, colonnaded veranda 12
# ornate pillars wraps 3 sides balustrade intact, 2 veranda doors, 2nd
# floor north porch 5 pillars, kitchen S/E 7 arched windows. Photos
# SW/W/S 1910-82: cream, cross gables fanlight+diamond attic windows,
# wraparound veranda, bay windows. Footprint 18.4x14.2/197m2 incl veranda.
b = B("82000596", wall=(0.92,0.88,0.78), roof=(0.38,0.34,0.30),
      trim=(0.95,0.93,0.88), accent=(0.30,0.20,0.14))
b.colors["brick"] = (0.52,0.34,0.28)
f = F(b, -7.6)  # u east; front = -u (west)
f.walls(-0.3, 0, 12.2, 10.2, 0.85, mat="stone")          # concrete block/half basement
f.walls(-0.3, 0, 12.2, 10.2, 6.75, 0.8)
# cross gables: main ridge u (W+E ends), cross ridge v over east part (S end)
f.gable(-0.3, 0, 12.2, 10.2, 6.75, 9.85, axis="u", over=0.5)
f.gable(2.4, -0.6, 7.2, 10.2, 6.75, 9.45, axis="v", over=0.45, ends=("neg",))
# fanlights in 3 gable ends
f.panels(-0.3, 0, 12.2, 10.2, "-u", 1, 7.35, 8.35, w=1.55, arch=True)
f.panels(-0.3, 0, 12.2, 10.2, "+u", 1, 7.35, 8.35, w=1.55, arch=True)
f.panels(2.4, -0.6, 7.2, 10.2, "-v", 1, 7.25, 8.15, w=1.4, arch=True)
# wraparound veranda W/N/S: slab roofs, pillars, balustrade (porch helper)
f.porch(-0.3, 0, 12.2, 10.2, "-u", h=3.35, depth=2.15, posts=5, frac=0.98)
f.porch(-0.3, 0, 12.2, 10.2, "+v", h=3.35, depth=2.15, posts=7, frac=0.98)
f.porch(-0.3, 0, 12.2, 10.2, "-v", h=3.35, depth=2.15, posts=7, frac=0.98)
# 2nd-floor north porch: pillars + slab over veranda roof
for du in (-5.2, -2.9, -0.6, 1.7, 4.0):
    f.box("trim", du, 7.05, 3.6, 6.45, 0.24, 0.24)
f.box("roof", -0.6, 6.35, 6.50, 6.68, 11.6, 2.5)  # indep: thinner 2nd-porch roof
f.panels(-0.3, 0, 12.2, 10.2, "+v", 1, 3.75, 6.1, w=1.0, door_at=0, ts=[0.5])
# bay windows W/N/S (3) with beveled glass panels
f.walls(-6.75, -2.6, 0.95, 3.4, 3.3); f.hip(-6.75, -2.6, 0.95, 3.4, 3.3, 4.0, over=0.28, ridge_frac=0.3)
f.panels(-6.75, -2.6, 0.95, 3.4, "-u", 3, 1.25, 2.95, w=0.64, arch=True)
f.walls(1.8, 5.45, 3.6, 0.95, 3.3); f.hip(1.8, 5.45, 3.6, 0.95, 3.3, 4.0, over=0.28, ridge_frac=0.4)
f.panels(1.8, 5.45, 3.6, 0.95, "+v", 3, 1.25, 2.95, w=0.8)
f.walls(0.6, -5.45, 3.6, 0.95, 3.3); f.hip(0.6, -5.45, 3.6, 0.95, 3.3, 4.0, over=0.28, ridge_frac=0.4)
f.panels(0.6, -5.45, 3.6, 0.95, "-v", 3, 1.25, 2.95, w=0.72, arch=True)  # indep: arched kitchen/bay sash
# fenestration: west doors/windows, floors; south/east arched kitchen
f.panels(-0.3, 0, 12.2, 10.2, "-u", 3, 1.15, 3.25, w=1.05, ts=[0.22, 0.52, 0.82], door_at=1)
f.panels(-0.3, 0, 12.2, 10.2, "-u", 3, 4.35, 6.35, w=1.05)
f.panels(-0.3, 0, 12.2, 10.2, "+v", 4, 4.35, 6.35, w=1.0)
f.panels(-0.3, 0, 12.2, 10.2, "-v", 4, 4.35, 6.35, w=1.0)
f.panels(-0.3, 0, 12.2, 10.2, "-v", 4, 1.25, 3.15, w=0.92, arch=True, ts=[0.62, 0.74, 0.86, 0.96])
f.panels(-0.3, 0, 12.2, 10.2, "+u", 3, 1.25, 3.15, w=0.92, arch=True)
f.panels(-0.3, 0, 12.2, 10.2, "+u", 3, 4.35, 6.35, w=1.0)
f.box("brick", 3.9, 1.05, 8.3, 10.30, 0.58, 0.58)  # indep: double stack as two flues
f.box("brick", 3.9, 1.75, 8.3, 10.30, 0.58, 0.58)
# indep: curved SW veranda corner + round pillars + diamond attic windows
# indep render3 iterate: curved-corner discs removed (detached in render)
for du,dv in [(-8.55,-7.25),(-8.55,0),(-8.55,7.25),(-3.5,-7.25),(2.5,-7.25),(-3.5,7.25),(2.5,7.25)]:
    f.prism("trim", du, dv, 0.17, 0.35, 3.35, n=10)
for dv in (-2.6, 2.6):
    c=f.pt(-6.52, dv); b.box("glass", c[0], c[1], 5.55, 6.25, 0.62, 0.12, yaw=f.yaw+0.785)  # diamond attic window approx
finish(b, eave=6.75, total=10.30,
  height_source="2st + attic cross gables from text/photos; Overture height 6.17m approx eave",
  quotes=["Text: 2st neo-classical frame cream, concrete block half-basement, gable roof, fanlights 3 gable ends, 3 bay windows, colonnaded veranda 12 pillars wraps 3 sides balustrade, 2nd north porch 5 pillars, kitchen 7 arched windows S/E, double-stack chimney",
          "Photos SW/W/S viewed: cream cross-gabled, fanlight+diamond attic, wraparound veranda pillars/rail, bays"],
  gaps=["Ornate pillar/balustrade detail simplified; diamond attic windows as fanlight panels",
        "Barn/garage contributing outbuildings outside footprint omitted"],
  mismatch="Footprint 197m2 incl wraparound veranda; main inset, veranda to envelope",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '197m2 incl wraparound veranda fits main+veranda; publishable', 'changes': ['Curved SW veranda corner + round pillars added (photo wraparound)', 'Diamond attic windows + arched bay sash; double-stack chimney as two flues', 'Veranda balusters via porch helper; 2nd-porch roof thinned'], 'gaps': ['Ornate pillar/balustrade detail simplified']},
  held=False,
  photo_pages="Photos PDF pp.1,3,5 exterior SW/W/S; interiors pp.7-11 not used for massing")


# --- county_package candidate ---
# Legacy sculpt.py writes its model to by-gers/ or county models-by-gers/,
# which pipeline.county_package does not reliably locate (it checks
# candidate.gltf first, then public/, then an unkeyed models-by-gers glob
# that can pick another building's model). Copy THIS building's model
# (keyed by its GERS id from README.md) to candidate.gltf so the package
# contains the correct geometry. Quality/held status unchanged.
if __name__ == "__main__":
    import re as _re
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _readme = (_here / "README.md").read_text(errors="ignore") if (_here / "README.md").exists() else ""
    _m = _re.search(r"gers_id:\s*'?([0-9a-f-]{36})", _readme)
    _gers = _m.group(1) if _m else None
    _srcs = []
    if _gers:
        _srcs += [_repo / "models/montana/by-gers" / _gers / "model.gltf",
                  _here.parent / "models-by-gers" / f"{_gers}.gltf"]
    _srcs.append(_repo / f"public/models/montana/{_here.name}.gltf")
    _cand = _here / "candidate.gltf"
    if _cand.exists():
        _cand.unlink()
    for _s in _srcs:
        if _s.exists():
            _cand.write_bytes(_s.read_bytes())
            break
