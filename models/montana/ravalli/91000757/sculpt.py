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
 {'gersId':'1c8dde06-b9c7-402f-820c-758a634b50cd','version':2,
  'outline':[[-114.0937544,46.5124251],[-114.0938433,46.5124348],[-114.0938776,46.5122846],[-114.0937887,46.512275],[-114.0937544,46.5124251]]},
]
footprints.use(FOOTPRINTS, name='McLaughlin, John, House')
from _t4_helpers import F, finish
# John McLaughlin House, Stevensville. Text: 1st wood frame pyramidal
# cottage variant T-plan, pyramidal hip main + intersecting hip rear wing,
# masonite siding (orig clapboard), composition shingles, rubble foundation,
# central chimney main + 2nd west end, east front central entry flanked 1/1,
# 1912 full-width porch hip roof 4 square posts solid balustrade, south bay
# paired 1/1 + single ends, SW engaged shed enclosed porch, west plain,
# NW bath/bedroom addition flat hip concrete foundation, north 1/1.
# Photos S/E + E: light walls, pyramidal main, front porch, south bay.
# Footprint rect 16.8x6.9/116m2 rotated; front=+u (NE end in EN coords).
b = B("91000757", wall=(0.88,0.85,0.79), roof=(0.40,0.37,0.34),
      trim=(0.93,0.91,0.86), accent=(0.55,0.50,0.44))
b.colors["brick"] = (0.55,0.34,0.28)
f = F(b, 80.7)  # u toward front (east in text); -v = south elevation side
# main block (front) pyramidal + rear wing intersecting hip
f.walls(4.35, 0, 7.9, 6.85, 0.5, mat="stone")
f.walls(4.35, 0, 7.9, 6.85, 3.45, 0.45)
f.hip(4.35, 0, 7.9, 6.85, 3.45, 6.15, over=0.55, ridge_frac=0.18)
f.walls(-3.95, 0.25, 8.9, 6.1, 3.3, 0.0)
f.hip(-3.95, 0.25, 8.9, 6.1, 3.3, 5.35, over=0.5, ridge_frac=0.45)
# NW addition very flat hip (rear, +v side)
f.walls(-6.9, 1.65, 3.6, 3.4, 3.05)
f.hip(-6.9, 1.65, 3.6, 3.4, 3.05, 3.85, over=0.35, ridge_frac=0.4)
# full-width front porch: hip slab, 4 square posts, solid balustrade
f.porch(4.35, 0, 7.9, 6.85, "+u", h=2.95, depth=1.95, posts=4, frac=0.96, rail=False)
f.hip(9.15, 0, 2.1, 6.9, 3.15, 4.05, over=0.3, ridge_frac=0.25)  # indep: porch hip lower
f.box("wall", 10.12, 0, 0.14, 1.05, 0.16, 6.55)  # indep: solid balustrade raised/visible
f.box("wall", 9.20, -3.28, 0.14, 1.05, 1.95, 0.16); f.box("wall", 9.20, 3.28, 0.14, 1.05, 1.95, 0.16)  # side balustrades
for dv in (-3.2,-1.07,1.07,3.2): f.box("trim", 10.18, dv, 0.14, 3.15, 0.30, 0.30)  # 4 square porch posts
f.box("trim", 10.12, 0, 1.05, 1.18, 0.20, 6.6)  # balustrade cap rail
f.panels(4.35, 0, 7.9, 6.85, "+u", 3, 1.1, 2.75, w=1.0, door_at=1)
# south (-v) bay paired + ends, window toward SE corner
f.walls(3.4, -3.85, 3.5, 0.95, 3.05)
f.hip(3.4, -3.85, 3.5, 0.95, 3.05, 3.75, over=0.28, ridge_frac=0.4)
f.panels(3.4, -3.85, 3.5, 0.95, "-v", 2, 1.05, 2.7, w=0.80)
f.panels(3.4, -3.85, 3.5, 0.95, "+u", 1, 1.05, 2.7, w=0.7)
f.panels(3.4, -3.85, 3.5, 0.95, "-u", 1, 1.05, 2.7, w=0.7)
f.panels(4.35, 0, 7.9, 6.85, "-v", 1, 1.1, 2.75, w=0.95, ts=[0.88])
# SW enclosed shed porch (rear -v corner): screens + door
f.walls(-6.7, -3.15, 3.4, 1.25, 2.75)
f.box("roof", -6.7, -3.2, 2.75, 2.98, 3.75, 1.6)
f.panels(-6.7, -3.15, 3.4, 1.25, "-v", 3, 1.25, 2.5, w=0.72, door_at=0)
# north (+v) windows, west plain small high double window
f.panels(4.35, 0, 7.9, 6.85, "+v", 1, 1.1, 2.75, w=0.95, ts=[0.38])
f.panels(-3.95, 0.25, 8.9, 6.1, "+v", 2, 1.15, 2.7, w=0.9, ts=[0.3, 0.72])
f.panels(-3.95, 0.25, 8.9, 6.1, "-u", 1, 1.95, 2.7, w=1.25, ts=[0.68])
f.panels(-3.95, 0.25, 8.9, 6.1, "-v", 2, 1.15, 2.7, w=0.9, ts=[0.35, 0.68])
f.chimney(4.35, 0, 6.60, s=0.48)                                 # central main chimney
f.chimney(-7.3, 0.25, 5.70, s=0.48)                              # west-end chimney
finish(b, eave=3.45, total=6.60,
  height_source="1st pyramidal main + rear hip from text/photos; Overture height 3.26m approx eave",
  quotes=["Text: 1st pyramidal cottage T-plan, pyramidal hip main + intersecting hip rear wing, masonite, rubble foundation, 2 chimneys, east central entry flanked 1/1, 1912 full-width hip porch 4 posts solid balustrade, south bay paired, SW enclosed shed porch, NW flat-hip addition",
          "Photos S/E+E viewed: light walls, pyramidal main, front porch posts/balustrade, south bay"],
  gaps=["Detached 1973 garage/shed outside footprint omitted",
        "Porch post molding/door carving simplified"],
  mismatch="Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch composed inside, porch at front end",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '116m2 rect fits main+rear wing+porch in rotated grid; publishable', 'changes': ['Solid porch balustrade raised + side balustrades + 4 square posts (was open porch)', 'Porch hip lowered, bay sash narrowed, chimneys slimmed'], 'gaps': ['T-plan rear wing/addition extents inferred inside rect footprint']},
  held=False,
  photo_pages="Photos PDF pp.1,3 (S/E, E)")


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
