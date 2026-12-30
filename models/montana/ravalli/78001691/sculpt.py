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
 {'gersId':'3170c2e2-7b01-4687-bfe8-399b27f889bf','version':2,
  'outline':[[-114.0896103,46.5121497],[-114.0897619,46.5121698],[-114.0897712,46.5121367],[-114.0898287,46.5121443],[-114.0898522,46.5120603],[-114.0897909,46.5120521],[-114.0897992,46.5120222],[-114.0897172,46.5120113],[-114.0897184,46.512007],[-114.0896501,46.511998],[-114.0896469,46.5120092],[-114.0895655,46.5119984],[-114.0895304,46.5121235],[-114.0896145,46.5121347],[-114.0896103,46.5121497]]},
]
footprints.use(FOOTPRINTS, name='Bass Mansion')
from _t4_helpers import F, finish
# Bass Mansion, Stevensville. Text: 2st frame, giant order 6 quasi-Ionic
# columns (2 engaged) supporting triangular pediment w/ semicircular
# fanlight, projecting vestibule + semicircular 2nd balcony balustraded,
# balanced west facade 2 large windows each side entry + above, outer
# beveled-glass transoms, south dining bay, lap siding/columns white, hip
# cedar-shingle roof, dormers N+S semicircular head keystone fan upper
# light, 3 chimney stacks (2 decorative wide brick front, 1 rear), wide
# cornice dentil brackets, sandstone foundation projecting several ft w/
# basement windows, 5 risers to 1st floor. Photo west only: white mansion,
# 4 free columns, pediment fanlight, balcony, hip roof.
# Footprint 24.7x19/332m2 complex ML polygon, no dims in text; main block
# + portico composed inside envelope, mismatch labeled.
b = B("78001691", wall=(0.93,0.92,0.88), roof=(0.42,0.38,0.34),
      trim=(0.96,0.95,0.92), accent=(0.55,0.48,0.40))
b.colors["brick"] = (0.55,0.34,0.28); b.colors["stone"] = (0.72,0.64,0.54); b.colors["column"]=(0.80,0.78,0.72)  # indep z-render: columns read vs white wall
f = F(b, -6)  # u east; front = -u (west, College St)
f.walls(1.2, 0, 16.5, 13.0, 1.35, mat="stone")           # projecting sandstone foundation
f.walls(1.2, 0, 16.5, 13.0, 7.55, 1.3)                   # 2st white lap siding
f.walls(1.2, 0, 16.9, 13.4, 7.58, 7.15, mat="trim")  # indep: cornice walls-only, no slab top
f.hip(1.2, 0, 16.5, 13.0, 7.55, 10.15, over=0.6, ridge_frac=0.42)
# basement windows in foundation, N/S/W
for side in ("+v", "-v"):
    f.panels(1.2, 0, 16.5, 13.0, side, 4, 0.35, 1.05, w=0.85)
# west facade: 2 large windows each side of entry, both floors
for h0, h1 in [(1.95, 4.05), (4.95, 6.95)]:
    f.panels(1.2, 0, 16.5, 13.0, "-u", 4, h0, h1, w=1.25, ts=[0.14, 0.32, 0.68, 0.86])
# projecting vestibule + entry door/sidelights + semicircular balcony approx
f.walls(-7.55, 0, 1.7, 4.6, 4.35)
f.panels(-7.55, 0, 1.7, 4.6, "-u", 3, 1.45, 3.85, w=0.95, ts=[0.22, 0.5, 0.78], door_at=1)
f.prism("trim", -8.35, 0, 2.05, 4.35, 4.62, n=14)        # balcony floor (semicircle approx)
for k in range(9):                                       # balustrade posts
    import math
    ang = math.pi * (0.5 + k / 8)  # west half
    f.box("trim", -8.35 + 1.95*math.cos(ang), 1.95*math.sin(ang), 4.62, 5.45, 0.11, 0.11)
f.panels(1.2, 0, 16.5, 13.0, "-u", 1, 4.7, 6.9, w=1.05)  # balcony door
# giant-order portico: 4 free columns + 2 engaged, pediment w/ fanlight
for dv in (-4.6, -1.55, 1.55, 4.6):
    f.prism("column", -9.55, dv, 0.40, 1.15, 7.75, n=14)  # indep: column proportions vs photo
    f.box("trim", -9.55, dv, 1.0, 1.3, 0.82, 0.82)
    f.box("trim", -9.55, dv, 7.45, 7.8, 0.82, 0.82)
for dv in (-4.6, 4.6):
    f.prism("column", -7.15, dv, 0.28, 1.15, 7.75, n=12)   # engaged half-columns
f.walls(-8.35, 0, 3.4, 11.6, 8.2, 7.75, mat="trim")  # indep: entablature walls-only
# pediment triangle (west face) + sloped top back to roof
def P(du, dv, h):
    p = f.pt(du, dv); return [p[0], h, -p[1]]
b.tri("wall", P(-10.0, -5.8, 8.2), P(-10.0, 5.8, 8.2), P(-10.0, 0, 10.50))
b.quad("roof", P(-10.0, -5.8, 8.2), P(-6.6, -5.8, 8.2), P(-6.6, 0, 10.35), P(-10.0, 0, 10.35))
b.quad("roof", P(-10.0, 5.8, 8.2), P(-10.0, -5.8, 8.2), P(-6.6, 0, 10.35), P(-6.6, 5.8, 8.2))
f.panels(-10.0, 0, 0.1, 3.0, "-u", 1, 8.50, 9.15, w=1.55, arch=True)  # indep: fanlight
f.box("stone", -9.2, 0, 0.05, 1.15, 2.6, 5.4)            # entry steps/platform (5 risers)
# south dining bay + side windows; north windows; rear door/porch approx
f.walls(2.8, -6.95, 4.4, 1.15, 4.5)
f.hip(2.8, -6.95, 4.4, 1.15, 4.5, 5.25, over=0.3, ridge_frac=0.45)
f.panels(2.8, -6.95, 4.4, 1.15, "-v", 1, 1.9, 4.0, w=1.9)
f.panels(1.2, 0, 16.5, 13.0, "-v", 3, 1.95, 4.05, w=1.0, ts=[0.18, 0.48, 0.82])  # indep: fewer invented side windows
f.panels(1.2, 0, 16.5, 13.0, "-v", 3, 4.95, 6.95, w=1.0, ts=[0.18, 0.48, 0.82])
f.panels(1.2, 0, 16.5, 13.0, "+v", 3, 1.95, 4.05, w=1.0, ts=[0.18, 0.48, 0.82])
f.panels(1.2, 0, 16.5, 13.0, "+v", 3, 4.95, 6.95, w=1.0, ts=[0.18, 0.48, 0.82])
f.panels(1.2, 0, 16.5, 13.0, "+u", 3, 1.95, 4.05, w=1.1, door_at=1)
f.panels(1.2, 0, 16.5, 13.0, "+u", 3, 4.95, 6.95, w=1.1)
# dormers N+S, semicircular head
f.dormer(1.2, 4.55, "+v", 7.70, w=1.7, hgt=1.60)  # indep: dormer scale
f.dormer(1.2, -4.55, "-v", 7.70, w=1.7, hgt=1.60)
f.box("trim", 1.2, 5.25, 9.05, 9.42, 0.85, 0.12)
f.box("trim", 1.2, -5.25, 9.05, 9.42, 0.85, 0.12)
# chimneys: 2 wide decorative front + 1 rear
f.box("brick", -3.4, 3.4, 8.2, 10.35, 0.75, 1.20)
f.box("brick", -3.4, -3.4, 8.2, 10.35, 0.75, 1.20)
f.chimney(7.6, 0, 10.60, s=0.70)
finish(b, eave=7.55, total=10.60,
  height_source="2st + raised foundation + hip/pediment from text/photo; Overture height 6.36m approx wall, ridge estimated",
  quotes=["Text: 2st frame white lap, giant-order 6 quasi-Ionic columns pediment fanlight, vestibule+semicircular balcony, balanced west facade 2 windows/side/floor, south bay, hip cedar roof dormers N+S semicircular head, 3 chimneys (2 wide front), dentil cornice, sandstone foundation projecting w/ basement windows",
          "Photo west viewed: 4 free columns, pediment fanlight, balcony, white walls, hip roof"],
  gaps=["Only west photo in nomination; side/rear fenestration from text plan narrative, labeled inference",
        "Dentil brackets/beveled transoms simplified; balcony semicircle approximated"],
  mismatch="Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address",
  iterations=3, independent_review={'date': '2026-12-27', 'reviewer': 'independent (did not sculpt)', 'verdict': 'fixed', 'footprintCheck': '332m2 complex polygon vs modeled ~244m2: inflated but not clearly wrong building', 'changes': ['Cornice/entablature slab tops removed; pediment+fanlight raised/clearer', 'Columns slimmed to photo proportions (were thickened white-on-white)', 'Invented side fenestration reduced 4->3 bays; dormers enlarged; chimneys slimmed'], 'gaps': ['Only west photo; side/rear fenestration remains inference', 'Footprint 332m2 vs modeled main+portico ~244m2; ML-inflated, mansion scale/address fit']},
  held=False,
  photo_pages="Photos PDF p.1 west facade (p.2 caption)")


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
