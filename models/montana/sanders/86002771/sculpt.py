"""Ainsworth House, Thompson Falls. Evidence (Text + Photo p1 looking NW):
1-1/2 story rectangular Bungalow, intersecting gable roof, projecting
gable-fronted bracketed porch spanning entire width, open except stuccoed
side walls, two square paired wooden columns; main facade oak door w/
4-light beveled glass flanked by two double-hung; south 1st floor casement
pair + bay w/ quadrupled double-hung + one double-hung, upper one; west rear
basement entry + full-width screened porch; north four 12/12 + 3-light
casement 1st, two paired double-hung 2nd; large over-scaled brackets, wide
overhanging eaves, slight flair at base over stone/mortar foundation; two
brick chimneys (south facade + center), 1970s brick/rubble chimney north
wall; wood shingle roof. Photo: steep dark gables, light stucco, upper
paired gable windows, stone chimney right. Front taken as east edge e3
(south=e2, north=e0, west rear=e1 per text compass)."""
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
 {'gersId':'d0e921a2-1940-4140-9597-2d0c09ab400c','version':4,
  'outline':[[-115.3562393,47.5953112],[-115.3564247,47.5953506],[-115.3564693,47.5952551],[-115.3562839,47.5952157],[-115.3562393,47.5953112]]},
]
footprints.use(FOOTPRINTS, name='Ainsworth House')
from _finish_st import *
b=B("86002771",wall=(0.84,0.80,0.72),roof=(0.36,0.32,0.28),trim=(0.92,0.89,0.82),accent=(0.40,0.33,0.26))
b.colors["brick"]=(0.52,0.33,0.27)
EAVE,RIDGE=3.7,7.3
b.walls(EAVE)
b.box("stone",b.cx,b.cy,0,0.45,0.1,0.1)
gable_prism_rot(b,-1.7,-0.6,15.0,11.4,EAVE,RIDGE,-0.30,axis="x")  # indep: rotated -17deg to footprint (was axis-aligned, roof crossed walls)
gable_prism_rot(b,-3.2,-0.7,7.5,12.2,EAVE+0.03,RIDGE-0.6,-0.30,axis="y")  # intersecting cross-gable, footprint-rotated
porch_seg(b,3,0.04,0.96,h=3.05,depth=1.5)        # full-width front porch (east); indep: shallower, footprint already porch-inclusive
porch_posts(b,3,0.06,0.94,1.45,2.75,n=4,size=0.22)  # paired-column rhythm (was end posts only)
porch_seg(b,1,0.08,0.92,h=2.8,depth=1.2)         # west rear screened porch
porch_posts(b,1,0.10,0.90,1.15,2.5,n=4,size=0.18)
b.face_openings(3,3,0.95,2.6,w=1.0,door_at=1)    # door flanked by double-hung
dormer(b,3,0.5,EAVE+0.7,ridge_h=1.5,w=2.2)       # upper paired gable windows as dormer (iter2)
b.face_openings(0,4,0.95,2.6,w=0.95); edge_box(b,0,0.93,0.16,1.3,2.5,0.6)  # north four 12/12 + 3-light casement
dormer(b,0,0.5,EAVE+0.6,ridge_h=1.3,w=2.0)       # north upper paired dormer
b.face_openings(2,3,0.95,2.6,w=1.05)              # south incl. bay position
b.box("wall",-3.35,-6.45,0,2.9,3.4,1.15,yaw=-0.30); b.box("glass",-3.5,-6.95,0.95,2.6,2.6,0.14,yaw=-0.30)  # south bay, pulled onto wall + quadrupled glass
b.face_openings(1,2,0.95,2.55,w=0.9,door_at=0)    # west rear door+window
for x,y in ((-1.0,-5.2),(-2.2,0.5)): b.chimney(x-b.cx,y-b.cy,h=RIDGE+0.55)
b.box("brick",-0.2,5.35,0,6.4,1.0,0.75,yaw=-0.30)  # 1970s north-wall chimney; indep: yaw sign to match north edge
finish(b,["1 1/2 story rectangular-shaped, Bungalow-inspired house has an intersecting gable roof with a projecting gable-fronted bracketed porch",
 "porch spans the entire width of the house","south elevation ... bay window with quadrupled double hung windows",
 "north elevation features four 12/12 double hung windows","Large, over-scaled wooden brackets support the wide, overhanging eaves",
 "Two brick chimneys pierce the wood shingled roof"],
 ["Carriage house + ca.1949 garage excluded","Brackets/flaired base simplified; screened porch shown open","Upper windows placed on wall plane below gable (roof geometry intersects)"],
 "Footprint 17.3x14.9m/162m2 rectangle likely includes porches; walls follow polygon, porches project beyond it. Overture h5.61 vs ridge 7.3 (1.5-story steep gable per photo).",
 EAVE,RIDGE+0.55,[1],az=35)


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
