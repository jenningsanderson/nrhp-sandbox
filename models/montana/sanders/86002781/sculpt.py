"""Thayer House, Thompson Falls. Evidence (Text + Photo p1 looking north):
French southern colonial vernacular, rough-hammered stone blocks, square
plan completely encircled by porch serving as extension of hip roof, simple
round wooden columns, wooden balustrade one side over slope; primary facade
slightly off-center door flanked by 1/1 + fixed two-light w/ leaded transom,
stone sills/wood lintels; hip dormer w/ two fixed lights above entrance;
south small central fixed + two 1/1, lattice below porch over stone
foundation; rear (west) entrance + two 1/1 + small post-1927 wooden pantry
addition; north four 1/1, two paired center; corbeled brick chimney NE
corner; cornerstone SE 'A.W. Thayer AD 1907'. Photo: stone walls in porch
shadow, column rhythm, shingle hip, dormer, tall brick chimney."""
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
 {'gersId':'ffde5631-d9a1-44e3-bec4-2bd594e85836','version':4,
  'outline':[[-115.3491968,47.596761],[-115.3494226,47.5967934],[-115.3494581,47.5966809],[-115.3493195,47.596661],[-115.3493009,47.5967199],[-115.3492137,47.5967074],[-115.3491968,47.596761]]},
]
footprints.use(FOOTPRINTS, name='Thayer House')
from _finish_st import *
b=B("86002781",wall=(0.58,0.54,0.48),roof=(0.42,0.38,0.33),trim=(0.90,0.87,0.80),accent=(0.35,0.30,0.25))
b.colors["brick"]=(0.50,0.32,0.26)
EAVE,RIDGE=3.55,6.35
# indep: footprint is porch-inclusive, so stone core is INSET ~1.6m from polygon,
# columns sit AT the polygon edge, hip roof extends over the encircling porch
core=[[b.cx+(x-b.cx)*0.80,b.cy+(y-b.cy)*0.80] for x,y in b.pts]
b.walls(EAVE,0,"wall",core)
b.gable_roof(EAVE,RIDGE,hip=True)                # hip roof extending over encircling porch
for i,(a,c) in enumerate(b.edges()):
    if i in (3,4): continue                      # SE notch edges: no porch posts in the notch (held, see REVIEW)
    posts_along(b,a,c,0.05,EAVE-0.12,step=1.7,size=0.24)
    if i in (2,5): rail_along(b,a,c,0.05,0.95)   # balustrade on slope sides only (text: one side)
for t,m in ((0.25,"glass"),(0.5,"door"),(0.75,"glass")): edge_box(b,5,t,-1.55,0.05 if m=="door" else 0.9,2.6,1.0,mat=m)  # primary door flanked, on core wall
for t in (0.25,0.5,0.75): edge_box(b,2,t,-1.55,0.95,2.55,0.9)   # south fixed + two 1/1
for t in (0.2,0.42,0.58,0.8): edge_box(b,0,t,-1.55,0.95,2.55,0.9)  # north four, two paired center
for t,m in ((0.25,"glass"),(0.5,"door"),(0.75,"glass")): edge_box(b,1,t,-1.55,0.05 if m=="door" else 0.9,2.55,0.9,mat=m)  # west rear
dormer(b,5,0.5,EAVE+0.5,ridge_h=1.25,w=1.7)      # hip dormer above entrance
b.box("brick",6.35,3.15,0,RIDGE+1.15,0.85,0.85)  # corbeled brick chimney NE corner
b.box("accent",-10.4,0.5,0,2.6,1.6,2.6,yaw=0.21) # post-1927 wooden pantry, west (indep: pulled onto footprint)
finish(b,["Built of rough-hammered stone blocks, the square-shaped structure is completely encircled by a porch which serves as an extension of the hip roof",
 "porch is supported by simple, round wooden columns","hip roofed dormer with two single pane fixed lights pierces the roof above the entrance",
 "north elevation is pierced by four 1/1 double hung windows","corbeled brick chimney is located in the northeast corner"],
 ["Round columns as square posts; stone texture flat color","Primary facade taken as east edge e5 (dormer above entrance); south photo view shows dormer obliquely - orientation labeled inferred","Indep review: stone core inset from porch-inclusive polygon, columns at polygon edge; SE footprint notch held - no posts/rails on notch edges, hip roof still spans it as porch roof"],
 "Footprint 19.6x14.6m/176m2 L-shape includes encircling porch + pantry; indep review insets stone core ~1.6m inside polygon. SE notch vs square-plan text unresolved (held). Overture h4.43 vs ridge 6.35/chimney 7.5.",
 EAVE,RIDGE+1.15,[1],az=35)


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
