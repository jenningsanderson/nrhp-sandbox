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
 {'gersId':'2c14e7ea-e664-4262-8f99-53ffcf9c7848','version':2,
  'outline':[[-114.0819562,46.5124435],[-114.0824018,46.5124629],[-114.0824243,46.5122183],[-114.0819505,46.5121977],[-114.0819372,46.5123424],[-114.0819654,46.5123437],[-114.0819562,46.5124435]]},
]
footprints.use(FOOTPRINTS, name='Bitter Root Cooperative Creamery')
from _t4_helpers import F, finish
# Bitter Root Cooperative Creamery, Stevensville. Text: 1911 original N
# single-story gable 32x108ft rock-faced cast concrete block painted gray,
# corrugated metal roof, 2 large pressed-metal ventilators at apex, round
# metal chimney far west south of peak, north principal facade gabled wall
# dormer east of center, 6 irregular 1/1 windows E 3/4, doors infilled;
# post-1944 connector (asbestos upper/multi brick lower, loading dock
# freight door); ca1920 S 2st brick common bond corbelled cornice, low
# gable (orig flat), 1/1 relieving arches, metal loading shed east, shed
# additions south, south 3 bays pilasters. Photos N/E 1911 + S/E 1920.
# Footprint 37x29/961m2 = whole merged complex; 3 parts composed inside.
b = B("91000726", wall=(0.62,0.62,0.60), roof=(0.52,0.52,0.50),
      trim=(0.80,0.79,0.75), accent=(0.45,0.40,0.36))
b.colors["brick"] = (0.56,0.34,0.28)
f = F(b, -3.5)  # u east; north facade = +v
# 1911 concrete-block building, north strip
f.walls(0, 9.3, 32.9, 9.75, 4.85)
f.gable(0, 9.3, 32.9, 9.75, 4.85, 7.65, axis="u", over=0.4)
for hh in (0.9,1.8,2.7,3.6,4.5):  # indep: horizontal block courses, not vertical stripes
    f.box("accent", 0, 14.22, hh, hh+0.09, 32.9, 0.07)
f.panels(0, 9.3, 32.9, 9.75, "+v", 6, 1.55, 3.55, w=1.05, ts=[0.55, 0.63, 0.71, 0.79, 0.87, 0.95])
f.panels(0, 9.3, 32.9, 9.75, "+v", 3, 0.05, 3.1, w=1.1, ts=[0.59, 0.75, 0.83], door_at=0)
f.dormer(3.2, 13.80, "+v", 4.35, w=3.8, hgt=2.10)  # indep: wall dormer flush w/ north facade, E of center
f.panels(0, 9.3, 32.9, 9.75, "+u", 2, 1.4, 3.4, w=1.0, ts=[0.35, 0.72], door_at=0)
f.panels(0, 9.3, 32.9, 9.75, "+u", 1, 5.15, 6.55, w=0.95)  # gable-end window
f.panels(0, 9.3, 32.9, 9.75, "-u", 3, 1.4, 3.4, w=0.95, ts=[0.28, 0.52, 0.78], door_at=0)
f.box("accent", -16.65, 6.9, 2.95, 3.18, 0.35, 4.6)      # west metal awning, south half
for du in (-8.2, 8.2):  # indep: taller pressed-metal ventilators w/ louver ring
    f.prism("accent", du, 9.3, 0.68, 7.45, 8.80, n=12)
    f.prism("trim", du, 9.3, 0.82, 8.15, 8.35, n=12)
    f.prism("roof", du, 9.3, 1.02, 8.80, 9.30, n=12)
f.prism("accent", -14.8, 7.9, 0.34, 6.4, 8.9, n=10)      # round metal chimney W
# connector (post-1944, noncontributing): brick lower, asbestos upper
f.walls(1.5, 0.4, 19.0, 7.6, 3.1, mat="brick")
f.walls(1.5, 0.4, 19.0, 7.6, 6.15, 3.05, mat="trim")
f.box("roof", 1.5, 0.4, 6.15, 6.42, 19.5, 8.1)
f.panels(1.5, 0.4, 19.0, 7.6, "+u", 1, 0.35, 2.95, w=1.9, mat="accent", door_at=0)  # freight door
f.box("stone", 11.9, 0.4, 0.05, 0.95, 1.9, 4.6)          # brick loading dock approx
f.panels(1.5, 0.4, 19.0, 7.6, "+v", 2, 4.15, 5.55, w=1.15, mat="accent")  # pair of vents
# ca.1920 brick building, south strip, 2st low gable
f.walls(2.5, -9.2, 23.0, 9.4, 7.05, mat="brick")
f.walls(2.5, -9.2, 23.4, 9.8, 7.08, 6.65, mat="brick")  # indep: corbel band walls-only
f.gable(2.5, -9.2, 23.0, 9.4, 7.05, 8.45, axis="u", over=0.4)
f.panels(2.5, -9.2, 23.0, 9.4, "-v", 6, 4.35, 6.25, w=0.90, arch=True)
f.panels(2.5, -9.2, 23.0, 9.4, "-v", 3, 1.35, 3.3, w=0.90, arch=True, ts=[0.25,0.5,0.75])  # indep: south ground floor
f.panels(2.5, -9.2, 23.0, 9.4, "+v", 6, 4.35, 6.25, w=1.05, arch=True)
f.panels(2.5, -9.2, 23.0, 9.4, "+u", 2, 1.35, 3.3, w=1.05, arch=True, ts=[0.32, 0.72])
f.panels(2.5, -9.2, 23.0, 9.4, "+u", 2, 4.35, 6.25, w=1.05, arch=True, ts=[0.32, 0.72])
for du in (-8.6, -1.2, 6.2, 13.4):                        # south pilasters, 3 bays
    f.box("brick", du, -14.02, 0.1, 6.9, 0.85, 0.28)
# metal loading shed east of connector+1920; shed additions south
f.walls(14.6, -4.4, 2.6, 16.5, 3.25, mat="accent")
f.box("roof", 14.6, -4.4, 3.25, 3.5, 3.0, 17.0)
f.walls(-3.5, -14.35, 9.0, 1.5, 2.85, mat="accent")
f.box("roof", -3.5, -14.35, 2.85, 3.08, 9.4, 1.85)
finish(b, eave=4.85, total=9.30,
  height_source="1911 1st gable 32x108ft documented; 1920 2st; ventilator tops highest; Overture height 5.58m complex average approx",
  quotes=["Text: 1911 N 1st gable 32x108ft rock-faced concrete block gray, corrugated roof, 2 pressed-metal ventilators, round chimney W, north gabled wall dormer + 6 windows; connector asbestos/brick loading dock; ca1920 S 2st brick corbelled cornice low gable relieving-arch windows, loading shed E, south pilasters",
          "Photos N/E 1911 + S/E 1920 viewed: long gable concrete block w/ dormer+ventilators, 2st brick w/ low gable"],
  gaps=["Connector is noncontributing post-1944, modeled as found and labeled",
        "Infilled/plywood-covered openings shown as panels; block texture simplified"],
  mismatch="Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single building; composed as 3 parts inside envelope",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '961m2 merged complex = 1911+connector+1920+sheds as documented; publishable as complex, not single building', 'changes': ['Block coursing horizontal (was vertical stripes)', 'Wall dormer flush/enlarged; ventilators taller with louver ring', '1920 cornice slab removed, south ground-floor windows added'], 'gaps': ['Merged-complex footprint: connector/sheds modeled as found, noncontributing labeled']},
  held=False,
  photo_pages="Photos PDF pp.1,3 (1911 N/E, 1920 S/E)")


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
