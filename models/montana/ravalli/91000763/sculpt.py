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
 {'gersId':'0319b817-ef6e-4731-b845-367436ef4bdc','version':2,
  'outline':[[-114.0964751,46.5099268],[-114.0965261,46.5099324],[-114.0965445,46.5098524],[-114.0963391,46.50983],[-114.0963178,46.5099226],[-114.0964722,46.5099395],[-114.0964751,46.5099268]]},
]
footprints.use(FOOTPRINTS, name='Stevensville Mercantile Company Oil Storage Building')
from _t4_helpers import F, finish
# Stevensville Mercantile Oil Storage Building. Text: rectangular 1st
# gabled, irregular random-course rubble stone very thick walls, NO door/
# window openings other than historic diagonally slatted door center north
# elevation, oriented parallel gable line facing north Third St, wood roof
# beams wood shingles deteriorated, gable end clapboard siding. Photo N/W:
# stone walls, steep gable, clapboard gable, single door.
# Footprint 17.4x12.1/160m2 ML-inflated for 'diminutive' building; stone
# block composed inside envelope, size mismatch labeled, address match.
b = B("91000763", wall=(0.58,0.53,0.47), roof=(0.45,0.40,0.35),
      trim=(0.78,0.74,0.67), accent=(0.42,0.36,0.30))
f = F(b, -9)  # u east-ish along ridge; north = +v
f.walls(0, 0, 9.6, 6.6, 3.40)  # indep HELD: diminutive proportions per text/photo (was 13.6x9.6)
# random-course suggestion: deterministic stone blocks on N/W faces
import random
rng = random.Random(91000763)
for side in (1, -1):
    for row in range(7):
        du = -4.6
        while du < 4.4:
            wdt = rng.uniform(0.8, 1.7)
            tone = rng.choice(["stone", "accent", "trim"])
            f.box(tone, du + wdt/2, side*3.31, 0.22 + row*0.44, 0.56 + row*0.44, wdt-0.09, 0.05)
            du += wdt
for sgn in (-1,1):  # indep: rubble coursing on gable-end walls too (were plain tan)
    for row in range(7):
        dv=-3.0
        while dv < 2.6:
            wdt=min(rng.uniform(0.7,1.3),3.25-dv); tone=rng.choice(["stone","accent","trim"])
            f.box(tone, sgn*4.81, dv+wdt/2, 0.22+row*0.44, 0.56+row*0.44, 0.05, wdt-0.09); dv+=wdt
f.gable(0, 0, 9.6, 6.6, 3.40, 6.00, axis="u", over=0.45, gable_mat="accent")  # indep: steep gable, dark clapboard ends
# ONLY opening: diagonally slatted door, center north
f.panels(0, 0, 9.6, 6.6, "+v", 1, 0.05, 2.50, w=1.10, mat="accent", door_at=0)
for k in range(5):                                       # diagonal slats approx
    f.box("stone", -0.40 + k*0.20, 3.46, 0.32 + k*0.40, 0.58 + k*0.40, 0.32, 0.08)
finish(b, eave=3.40, total=6.00,
  height_source="1st stone gable from text/photo; Overture height 5.05m between eave and ridge, ridge estimated from photo pitch",
  quotes=["Text: 1st rectangular gabled random-course rubble stone thick walls, no openings except diagonally slatted door center north, wood-shingle roof, clapboard gable end",
          "Photo N/W viewed: stone walls, steep gable, clapboard gable, single north door, no windows"],
  gaps=["Individual rubble stones suggested by coursing blocks, not surveyed",
        "No windows modeled anywhere, per text"],
  mismatch="HELD independent review: footprint 160m2 ML polygon ~2.5x diminutive stone building in text/photo (modeled 9.6x6.6m=63m2); oversize/merged polygon cannot root size/siting - rematch required",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'held', 'footprintCheck': '160m2 polygon vs diminutive/small text + photo proportions (~63m2): clearly oversize/merged, HELD', 'changes': ['Shrunk to diminutive 9.6x6.6m, steepened gable, stone coursing all walls, dark clapboard gable ends', 'HELD: footprint oversize vs text/photo, held=true pending rematch'], 'gaps': ['HELD for rematch: 160m2 footprint vs ~63m2 modeled building; do not publish as sited']},
  held=True, held_reason='Independent review tranche 4: footprint 160m2 is ~2.5x the diminutive rubble-stone building documented/photographed (~9.6x6.6m); oversize/merged ML polygon cannot root size/siting. Held pending rematch.',
  photo_pages="Photos PDF p.1 north+west (p.2 caption)")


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
