"""Hoyt House, Thompson Falls. Evidence (Text + Photo p1 looking NE):
1-1/2 story wood frame Bungalow, narrow lap siding; front (west) central
entrance flanked by fixed sidelights, large picture window w/ leaded transom
+sidelights south of door; full-width porch under hip roof, four square
wooden columns, solid clapboard railing, lattice to ground over concrete
foundation; south leaded fixed + bay w/ three 1/1; east rear door/basement +
large fixed; north six double-hung, two paired; cedar shingle hip roof,
exposed rafter ends, south- and west-facing hip dormers w/ paired 1/1 +
diamond leaded upper sashes. Photo: big west dormer, shingle hip, lattice.
Front west = edge e0 (long west edge), south e1, north e3."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
from _batch2_builder import B
import footprints
FOOTPRINTS=[
 {'gersId':'39ef2e39-f054-4810-ab1a-738b1e4e2c84','version':4,
  'outline':[[-115.3507048,47.5978302],[-115.3507414,47.5976917],[-115.3505985,47.5976745],[-115.3505618,47.597813],[-115.3507048,47.5978302]]},
]
footprints.use(FOOTPRINTS, name='Hoyt House')
from _finish_st import *
b=B("86002780",wall=(0.80,0.76,0.68),roof=(0.45,0.39,0.32),trim=(0.92,0.90,0.84),accent=(0.38,0.32,0.26))
EAVE,RIDGE=3.85,6.9
b.walls(EAVE)
b.gable_roof(EAVE,RIDGE,hip=True)                # cedar-shingle hip roof
# indep: porch is UNDER the hip and footprint is porch-inclusive - no projecting slab;
# four square columns + solid clapboard rail at the west polygon edge instead
porch_posts(b,0,0.05,0.95,0.18,3.35,n=4,size=0.24)
rail_along(b,b.edges()[0][0],b.edges()[0][1],0.18,0.95)
# indep: front wall inset behind porch columns (porch-inclusive footprint)
edge_box(b,0,0.30,-1.9,0.05,2.65,1.05,mat="door"); edge_box(b,0,0.52,-1.9,0.9,2.65,1.7); edge_box(b,0,0.78,-1.9,0.9,2.65,1.0)
b.face_openings(3,6,0.95,2.6,w=0.85)             # north six double-hung
b.face_openings(1,3,0.95,2.6,w=0.95)             # south incl bay
b.box("wall",-0.6,-9.85,0,3.0,3.2,1.0,yaw=-0.175); b.box("glass",-0.75,-10.35,0.95,2.6,2.4,0.14,yaw=-0.175)  # south bay; indep: yaw sign + glass
b.face_openings(2,2,0.95,2.6,w=1.0,door_at=0)    # east rear door + fixed window
dormer(b,0,0.5,EAVE+0.75,ridge_h=1.9,w=3.1)     # west hip dormer, paired windows
dormer(b,1,0.5,EAVE+0.7,ridge_h=1.65,w=2.6)     # south hip dormer
finish(b,["1 1/2 story wood frame Bungalow style building sheathed with narrow lap siding",
 "front (west) of the building has a central entrance flanked on each side by fixed sidelights",
 "full width porch spanning the front of the house under the hip roof is supported by four square wooden columns",
 "north facade features six double hung windows, two of which are paired",
 "cedar shingled hip roof has exposed rafter ends and a south- and west-facing hip roofed dormer"],
 ["Garage NW excluded","Leaded/diamond glass + lattice simplified (solid porch rail + posts)","Dormer caps are slabs, not true hip dormer roofs"],
 "Footprint 13.5x17.2m/170m2 likely includes porch; indep review: porch columns/rail at polygon west edge under hip, front openings inset 1.9m behind them, no projection beyond polygon. Overture h5.74 vs hip ridge 6.9.",
 EAVE,RIDGE,[1],az=35)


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
