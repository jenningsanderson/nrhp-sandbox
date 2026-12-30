"""St. Mary Peak Lookout. Photos PDF NOT digitized (placeholder PNG returned);
substitute: color photos embedded in nomination Text PDF pp25-26 (0001 looking
SW to east+north walls, 0002 looking NE to west+south) viewed. Evidence S7:
1936-pattern L-4, 14x14ft wood cab, pyramidal roof, atop 8ft mortared stone
tower/base, opening in north wall, guy wires 4 corners, catwalk accessed by
single-flight stair at north end of west side, two-rail safety railing w/
diagonal corner bracing, lumber brackets vs stone base, drop siding lower cab,
cedar shingle roof metal ridge, stovepipe above west slope south end, entry
north end of east wall (6-light door), 4 three-light windows south of entry,
other walls 5 three-light each. Photos: white cab/catwalk, glass upper walls,
wide eaves, brown shingle pyramid, rubble stone base."""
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
 {'gersId':'2575627f-97ee-4334-a8af-ddfecfcaf1d9','version':4,
  'outline':[[-114.243819,46.511745],[-114.243731,46.511745],[-114.243731,46.511795],[-114.243819,46.511795],[-114.243819,46.511745]]},
]
footprints.use(FOOTPRINTS, name='St. Mary Peak Lookout')
from _finish_st import *
b=B("100002299",wall=(0.92,0.92,0.90),roof=(0.55,0.44,0.32),trim=(0.95,0.95,0.94),accent=(0.25,0.25,0.25))
b.colors["stone"]=(0.48,0.44,0.40); b.colors["glass"]=(0.35,0.48,0.55)
cx,cy=b.cx,b.cy; BASE=2.44; CAB=4.27; EAVE=BASE+2.55; RIDGE=EAVE+1.35
# mortared stone tower/base, slightly tapered (two stacked inset wall rings)
sub_walls(b,cx-2.05,cy-2.05,cx+2.05,cy+2.05,BASE*0.55,0,"stone")
sub_walls(b,cx-1.88,cy-1.88,cx+1.88,cy+1.88,BASE,BASE*0.5,"stone")
b.box("stone",cx,cy,BASE-0.12,BASE,4.5,4.5)
# catwalk deck at footprint extent + brackets
b.box("trim",cx,cy,BASE,BASE+0.14,6.55,5.45)
for sx in (-1,1):
 for sy in (-1,1): b.box("trim",cx+sx*2.45,cy+sy*1.95,BASE-0.75,BASE,0.16,0.16)
# cab: low drop-siding band + glass band above (openings on cab sub-rect edges)
cab=rect_pts(cx-CAB/2,cy-CAB/2,cx+CAB/2,cy+CAB/2)
b.walls(BASE+1.02,BASE,"wall",cab)
b.walls(EAVE,BASE+1.0,"glass",cab)
b.walls(EAVE+0.12,EAVE,"trim",rect_pts(cx-CAB/2-0.28,cy-CAB/2-0.28,cx+CAB/2+0.28,cy+CAB/2+0.28))
# mullions: vertical trim strips dividing glass into 5 lights/wall (4+door east)
for i in range(4):
 a,c=cab[i],cab[(i+1)%4]
 for k in range(1,5):
  t=k/5; n,L=b.outward(a,c); b.box("trim",a[0]+(c[0]-a[0])*t+n[0]*0.10,a[1]+(c[1]-a[1])*t+n[1]*0.10,BASE+1.0,EAVE,0.24,0.24)  # indep: proud mullions (were buried in glass band)
b.box("door",cx+CAB/2+0.03,cy+1.55,BASE,BASE+2.05,0.08,0.85)  # east entry, north end
for i in range(4):
 a,c=cab[i],cab[(i+1)%4]; n,L=b.outward(a,c); mx,my=(a[0]+c[0])/2+n[0]*0.09,(a[1]+c[1])/2+n[1]*0.09
 b.box("trim",mx,my,BASE+1.72,BASE+1.86,abs(c[0]-a[0]) or 0.18,abs(c[1]-a[1]) or 0.18)  # three-light horizontal division
pyramid(b,cx,cy,CAB+1.15,CAB+1.15,EAVE+0.1,RIDGE)             # pyramidal cedar roof, wide eaves
b.box("accent",cx-1.15,cy-1.15,RIDGE-0.55,RIDGE+0.55,0.22,0.22) # stovepipe west slope south end
b.box("accent",cx,cy,RIDGE,RIDGE+0.8,0.05,0.05)               # lightning rod
# catwalk railing: posts + two rails around deck edge
deck=rect_pts(cx-3.22,cy-2.67,cx+3.22,cy+2.67)
for i in range(4):
 a,c=deck[i],deck[(i+1)%4]
 posts_along(b,a,c,0,BASE+1.05,step=1.3,h0=BASE+0.14,size=0.17)
 mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
 b.box("trim",mx,my,BASE+0.95,BASE+1.10,abs(c[0]-a[0]) or 0.16,abs(c[1]-a[1]) or 0.16)
 b.box("trim",mx,my,BASE+0.52,BASE+0.65,abs(c[0]-a[0]) or 0.14,abs(c[1]-a[1]) or 0.14)
# single-flight stair, north end of west side, descending west
for k in range(8):
 b.box("trim",cx-3.45-k*0.28,cy+2.05,BASE-0.25-k*0.29,BASE-0.10-k*0.29,0.36,1.05)
 b.box("trim",cx-3.45-k*0.28,cy+2.58,BASE+0.55-k*0.29,BASE+0.68-k*0.29,0.30,0.10)  # stair handrail
finish(b,["14 ft. by 14 ft. wood frame house or cab has a pyramidal roof and sits atop an 8-foot-high mortared stone tower",
 "catwalk is accessed by a single-flight stairway located at the north end of the west side",
 "entry into the lookout cab is located at the north end of the east-facing wall",
 "remaining three walls each contain five, three-light, wood windows","roof is covered with sawn cedar shingles"],
 ["Photos PDF not digitized - substitute embedded nomination photos Text pp25-26 viewed, cited","Guy wires + radio antenna omitted (thin lines)","Stone base is flat color, no rubble texture; stair stringers simplified to treads"],
 "Footprint 6.7x5.5m/37m2 = cab+catwalk extent (cab itself 4.27m sq per text); Overture h13.0 rejected - total modeled ~6.5m (8ft base+cab+roof).",
 EAVE,RIDGE+0.8,["Text PDF pp25-26 (Photos PDF not digitized)"],az=35)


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
