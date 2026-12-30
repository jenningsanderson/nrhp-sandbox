"""Fulton House, Stevensville. Evidence (Text S7 + Photos pp1,3 viewed):
single-story cross-gabled, clapboard, concrete foundation, porches at NW corner
and wrapping NE corner w/ turned posts+spindle frieze+stick balustrade, each
porch two doors; boxed cornice return gables; interlocking asphalt shingles;
three chimneys near ridge; 1/1 double-hung, cottage windows w/ stained-glass
transoms in north+west gable ends; small SE additions; garage/root cellar are
separate contributing resources, excluded. Photo p1: long low north front,
cross-gable at west, paired windows; p3: west gable + shaded porch."""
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
 {'gersId':'9800cb9d-97d4-4519-b4b3-ef4616d9404a','version':2,
  'outline':[[-114.0906075,46.5059039],[-114.0906044,46.506033],[-114.0907987,46.5060353],[-114.0908004,46.5059659],[-114.0907531,46.5059654],[-114.0907535,46.5059484],[-114.0906896,46.5059476],[-114.0906906,46.5059035],[-114.0906759,46.5059034],[-114.0906765,46.5058772],[-114.0906234,46.5058766],[-114.0906227,46.5059041],[-114.0906075,46.5059039]]},
]
footprints.use(FOOTPRINTS, name='Fulton, Charles, House')
from _finish_st import *
b=B("91000742",wall=(0.88,0.85,0.78),roof=(0.42,0.40,0.38),trim=(0.95,0.93,0.88),accent=(0.35,0.30,0.25))
b.colors["brick"]=(0.62,0.48,0.40)  # indep: photo chimneys pale, not saturated red
EAVE,RIDGE=3.35,5.55
b.walls(EAVE)                                   # accepted footprint incl. SE additions
b.box("stone",b.cx,b.cy,0,0.35,0.1,0.1)         # foundation hint (footprint walls carry form)
gable_prism(b,-1.3,7.15,15.0,8.0,EAVE,RIDGE,axis="x")  # main E-W roof, north block only (iter2: whole-footprint gable twisted over SE additions)
gable_prism(b,1.6,-1.8,6.2,9.6,2.85,4.0,axis="y")  # indep: was overhanging SE walls by >1m     # low roof over SE additions
gable_prism(b,-6.2,7.1,5.2,7.8,EAVE+0.02,RIDGE+0.05,axis="y")  # west cross-gable (photo p1/p3)
gable_prism(b,4.9,7.1,3.4,7.6,EAVE,RIDGE-0.35,axis="y")        # NE cross-gable arm
# porches: NW corner (west end of north edge e1) + NE wrap (east end of e1 + north of e0)
porch_seg(b,1,0.02,0.30,h=2.75,depth=1.9)
porch_seg(b,1,0.72,0.99,h=2.75,depth=1.9)
porch_seg(b,0,0.78,0.99,h=2.75,depth=1.7)
porch_posts(b,1,0.04,0.28,1.85,2.45,n=3); porch_posts(b,1,0.74,0.97,1.85,2.45,n=3); porch_posts(b,0,0.80,0.97,1.65,2.45,n=3)
# fenestration: north front paired 1/1 + cottage window in north gable; west cottage window
b.face_openings(1,5,0.95,2.55,w=0.95)
for t in (0.10,0.24,0.80,0.93): edge_box(b,1,t,0.10,0.05,2.35,0.92,mat="door")  # two doors per porch (text)
b.face_openings(2,2,0.95,2.55,w=1.15,arch=True)   # west gable cottage windows
b.face_openings(0,4,0.95,2.55,w=0.9)              # east side
b.face_openings(9,2,0.95,2.4,w=0.85)              # SE additions south
b.face_openings(6,2,0.95,2.4,w=0.85)
for x in (-4.5,0.5,4.0): b.chimney(x-b.cx,7.0-b.cy,h=RIDGE+0.75)  # three chimneys near ridge
finish(b,["single-story, cross-gabled house","porches: one at the northwest corner and the other wrapping around the northeast corner",
 "porches have wooden decks and roofs supported by turned posts","three chimneys piercing the roof near the ridge line",
 "cottage windows with stained glass transoms set in the north and west gable ends","At the southeast corner, a number of small additions"],
 ["Garage + root cellar (contributing) excluded - house only","Spindle frieze/stick balustrade simplified to rails+posts; turned posts as square posts","South/rear fenestration inferred; additions' individual roofs merged into main roof mass"],
 "Footprint 15.0x17.5m/178m2 includes porches+SE additions and is larger than the historic cross-gable core; walls follow polygon exactly, roof massing concentrated on north block. Overture h5.10 vs ridge 5.55.",
 EAVE,RIDGE+0.75,[1,3],az=205)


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
