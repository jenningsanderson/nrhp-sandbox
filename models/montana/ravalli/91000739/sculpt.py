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
 {'gersId':'cd3e8caa-22ce-4b6e-8bd1-14c909d06fd1','version':2,
  'outline':[[-114.0907756,46.5120034],[-114.0908425,46.5120116],[-114.0908716,46.5118994],[-114.0907653,46.5118863],[-114.0907642,46.5118908],[-114.0907453,46.5118885],[-114.0907352,46.5119273],[-114.0907537,46.5119296],[-114.0907523,46.5119351],[-114.0907921,46.5119399],[-114.0907756,46.5120034]]},
]
footprints.use(FOOTPRINTS, name='Fisher, Joseph, House')
from _t4_helpers import F, finish
# Joseph Fisher House, Stevensville. Text: wood frame 1st pyramidal cottage,
# square massing pyramidal roof basically symmetrical, narrow clapboard
# corner boards, concrete foundation, asphalt shingles, exposed rafters
# overhanging eaves, beadboard frieze band, 3 dormers (front gabled, 2 shed)
# wood-shingle sided, pedimented window heads, east front deeply recessed
# central porch entry in north porch wall, window each side + 3 bands in
# recess, gabled dormer above porch, north central 2/2 flanked fixed,
# south 2 symmetrical 1/1 + shed dormer, west small central hip projection,
# SW enclosed porch lower hip band windows. Photo E/S: mid-dark walls,
# light trim, pyramidal roof, E gable dormer, S shed dormer.
# Footprint 10.4x13.9/89m2 notched E = recessed porch; walls as-is.
b = B("91000739", wall=(0.58,0.50,0.44), roof=(0.34,0.31,0.29),
      trim=(0.90,0.88,0.82), accent=(0.40,0.32,0.27))
f = F(b, -12)  # u east-ish (front +u); v north-ish
f.walls(-0.3, 0, 9.2, 9.2, 0.45, mat="stone")  # indep: square massing per text/photo
f.walls(-1.05, 0, 7.7, 9.2, 3.35, 0.4)  # indep z-render: recess carved, not solid east wall
for _dv in (-3.35, 3.35): f.walls(3.55, _dv, 1.5, 2.5, 3.35, 0.4)  # east wings flanking recess
f.walls(-0.3, 0, 9.38, 9.38, 3.38, 3.02, mat="trim")  # beadboard frieze band
f.hip(-0.3, 0, 9.2, 9.2, 3.35, 6.30, over=0.70, ridge_frac=0.08)  # indep: true pyramidal over square plan
# east recessed porch: dark inset, posts, entry north wall, band windows
f.box("accent", 2.82, 0.4, 0.05, 3.05, 0.18, 4.3)  # recess back wall
f.panels(2.82, 0.4, 0.18, 4.3, "+u", 3, 1.15, 2.6, w=0.70)
f.panels(3.55, 2.1, 1.5, 0.18, "-v", 1, 0.05, 2.55, w=0.92, door_at=0)  # entry in north porch wall
for dv in (-1.55, 2.35):
    f.box("trim", 4.55, dv, 0, 3.1, 0.24, 0.24)  # porch posts at east face

f.panels(-0.3, 0, 9.2, 9.2, "+u", 2, 1.1, 2.7, w=0.85, arch=True, ts=[0.14, 0.86])
# north: central 2/2 flanked fixed; south: 2 symmetrical 1/1
f.panels(-0.3, 0, 9.2, 9.2, "+v", 3, 1.1, 2.7, w=0.85, arch=True, ts=[0.28, 0.5, 0.72])
f.panels(-0.3, 0, 9.2, 9.2, "-v", 2, 1.1, 2.7, w=0.85, arch=True, ts=[0.32, 0.68])
# west hip projection + SW enclosed porch band windows
f.walls(-5.25, 0.6, 1.05, 3.0, 2.95)
f.hip(-5.25, 0.6, 1.05, 3.0, 2.95, 3.75, over=0.32, ridge_frac=0.3)
f.panels(-5.25, 0.6, 1.05, 3.0, "-u", 1, 1.05, 2.6, w=0.85)
f.walls(-4.55, -4.15, 2.9, 2.1, 2.8)
f.hip(-4.55, -4.15, 2.9, 2.1, 2.8, 3.65, over=0.35, ridge_frac=0.4)
f.panels(-4.55, -4.15, 2.9, 2.1, "-v", 3, 1.55, 2.55, w=0.66)
f.panels(-4.55, -4.15, 2.9, 2.1, "-u", 1, 0.05, 2.45, w=0.9, door_at=0)
# dormers: east gabled above porch, south+north shed, shingle sided
f.dormer(3.35, 0.4, "+u", 3.65, w=1.30, hgt=1.30)  # indep: dormer scale
f.dormer(-0.3, -3.65, "-v", 3.65, w=1.55, hgt=1.20, shed=True)
f.dormer(-0.3, 3.65, "+v", 3.65, w=1.55, hgt=1.20, shed=True)
finish(b, eave=3.35, total=6.30,
  height_source="1st + pyramidal roof/dormers from text/photo; Overture height 2.37m is eave underestimate",
  quotes=["Text: 1st pyramidal cottage square, clapboard corner boards, overhanging eaves exposed rafters beadboard frieze, dormers front gabled + 2 shed shingle-sided, east recessed porch entry north wall, north 2/2 flanked fixed, south 2 symmetrical, west hip projection, SW enclosed porch band windows",
          "Photo E/S viewed: mid-dark walls light trim, pyramidal roof, east gable dormer, south shed dormer, recessed porch"],
  gaps=["Wall hue inferred from B&W photo value only (warm gray-brown), labeled",
        "Pedimented heads/exposed rafters simplified; rear garage noncontributing omitted"],
  mismatch="Footprint 89m2 notched east = recessed porch form; pyramidal roof over local envelope",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '89m2 notched footprint fits square cottage + recessed porch; publishable', 'changes': ['Square 9.2x9.2 massing + true pyramidal roof (was elongated footprint extrusion)', 'East porch genuinely recessed with side cheeks/posts (was protruding glass box)', 'Dormers scaled down, pedimented heads added'], 'gaps': ['Wall hue still inferred from B&W value']},
  held=False,
  photo_pages="Photos PDF p.1 east+south (p.2 caption)")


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
