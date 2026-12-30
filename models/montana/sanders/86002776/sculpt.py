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
 {'gersId':'421d183d-343d-497d-8cbe-1f19540e9af2','version':4,
  'outline':[[-115.3538935,47.5978155],[-115.3539502,47.5978268],[-115.35394,47.5978501],[-115.354019,47.5978658],[-115.3540404,47.5978169],[-115.3540232,47.5978134],[-115.3540661,47.5977153],[-115.3539477,47.5976917],[-115.3538935,47.5978155]]},
]
footprints.use(FOOTPRINTS, name='Grandchamp House')
from _t4_helpers import F, finish
# Grandchamp House, Thompson Falls. Inventory text (OCR-garbled, read):
# wood frame clapboard siding, concrete foundation, hipped roof asbestos
# shingles flared eaves, interior brick stack north side, front (S) pier
# foundation lattice open porch covered by roof, 2 large double-hung lead-
# pane windows split by entrance off porch, west fixed + bay side-by-side
# double-hung + double-hung + addition fixed + basement window, north
# slant-roof back porch screen windows + side-by-side double-hung, east
# door/screen off porch + 3 casements; significance: Bungalow, exposed
# rafter ends, battered columns full-width front porch under hip roof.
# Photo looking NE: white 1st bungalow, hip roof, front porch columns.
# Footprint 13x19.2/153m2; front=-u (south end in EN), west=+v side.
b = B("86002776", wall=(0.92,0.90,0.85), roof=(0.46,0.44,0.42),
      trim=(0.95,0.94,0.90), accent=(0.55,0.50,0.44))
b.colors["brick"] = (0.55,0.34,0.28)
f = F(b, 73)  # u north-ish (rear); front -u, west +v, east -v
f.walls(1.6, 0, 12.6, 9.3, 0.55, mat="stone")            # concrete foundation
f.walls(1.6, 0, 12.6, 9.3, 3.45, 0.5)
f.walls(1.6, 0, 12.85, 9.55, 3.50, 3.28, mat="roof")  # indep: flared eave, roof-toned not white slab
f.hip(1.6, 0, 12.6, 9.3, 3.45, 5.90, over=0.85, ridge_frac=0.42)
# full-width front porch under hip extension: battered columns, lattice
f.porch(1.6, 0, 12.6, 9.3, "-u", h=3.05, depth=2.3, posts=4, frac=0.96, rail=False)
f.hip(-5.85, 0, 2.6, 9.5, 3.25, 4.35, over=0.35, ridge_frac=0.22)
for dv in (-4.05, -1.35, 1.35, 4.05):                    # battered columns (tapered stack)
    f.box("trim", -6.95, dv, 0.55, 1.55, 0.62, 0.62)
    f.box("trim", -6.95, dv, 1.55, 3.05, 0.42, 0.42)
    f.box("stone", -6.95, dv, 0.05, 0.6, 0.85, 0.85)     # pier foundation
f.box("accent", -6.95, 0, 0.12, 0.52, 0.09, 8.6)  # lattice skirt
for dv in [x*0.55 for x in range(-7,8)]: f.box("trim", -6.98, dv, 0.12, 0.55, 0.07, 0.07)  # indep: lattice uprights
f.box("stone", -6.95, 0, 0.0, 0.16, 2.5, 9.3)  # porch deck
f.box("stone", -8.45, 0, 0.0, 0.28, 0.9, 1.8)  # entry steps
# front: entrance split by 2 large lead-pane windows
f.panels(1.6, 0, 12.6, 9.3, "-u", 3, 1.0, 2.85, w=1.10, door_at=1)
# west (+v) bay triple double-hung + fixed/double-hung; basement window
f.walls(0.4, 5.05, 4.2, 0.95, 3.0)
f.hip(0.4, 5.05, 4.2, 0.95, 3.0, 3.7, over=0.3, ridge_frac=0.4)
f.panels(0.4, 5.05, 4.2, 0.95, "+v", 3, 1.0, 2.7, w=0.80)
f.panels(1.6, 0, 12.6, 9.3, "+v", 3, 1.05, 2.75, w=0.95, ts=[0.14, 0.78, 0.93])
f.panels(1.6, 0, 12.6, 9.3, "+v", 1, 0.12, 0.48, w=0.85, ts=[0.6])
# east (-v): door off porch + 3 casements
f.panels(1.6, 0, 12.6, 9.3, "-v", 4, 1.05, 2.7, w=0.9, ts=[0.1, 0.42, 0.64, 0.86], door_at=0)
# north slant-roof back porch + side-by-side double-hung
f.walls(8.65, -0.8, 1.7, 5.6, 2.8)
f.box("roof", 8.75, -0.8, 2.8, 3.25, 2.15, 6.1)
f.panels(8.65, -0.8, 1.7, 5.6, "+u", 3, 1.2, 2.55, w=0.85)
f.panels(1.6, 0, 12.6, 9.3, "+u", 2, 1.05, 2.75, w=0.95, ts=[0.78, 0.92])
f.chimney(6.4, 1.8, 6.30, s=0.48)                                # interior brick stack, north side
finish(b, eave=3.45, total=6.30,
  height_source="1st bungalow hip + porch from text/photo; Overture height 3.54m approx eave",
  quotes=["Text: wood frame clapboard, concrete foundation, hip asbestos shingles flared eaves, brick stack north, front pier/lattice open porch under roof entrance between 2 large lead-pane double-hung, west bay triple, north slant back porch, east door+3 casements, battered columns full-width porch",
          "Photo NE viewed: white bungalow, hip roof, front porch columns, side bay"],
  gaps=["Inventory OCR garbled in places; description read with uncertainty labeled",
        "Lead panes/lattice/exposed rafters simplified; NE garage/shed outside footprint omitted"],
  mismatch="Footprint 153m2 incl porches/addition; composed inside envelope",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '153m2 incl porches/addition fits composed house; publishable', 'changes': ['Render3 azimuth flipped to front+west photo view (render2 hid front porch)', 'Lattice uprights, porch deck/steps, flared eave roof-toned, chimneys slimmed'], 'gaps': ['Inventory OCR garbled; fenestration read with uncertainty']},
  held=False,
  photo_pages="Photos PDF p.1 looking northeast (p.2 caption)")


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
