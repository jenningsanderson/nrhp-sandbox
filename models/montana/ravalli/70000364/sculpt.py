"""St. Mary's Church and Pharmacy, Stevensville. Evidence (Text + Photos
pp1,3 viewed; p1 view towards southwest, p3 tower front + dark pharmacy
behind): logs from first mission in present church; center section first,
extension behind altar = Ravalli living quarters, front portion + steeple
added later; pharmacy (1866) adjacent north, low two-story
pharmacy-office-hospital, hand-carved trim. Photos: white clapboard church,
tall square bell tower w/ arched open entry, paired narrow tower windows,
open belfry w/ X-railing, domed cupola + cross; steep side-gable shingle
roof, tall narrow nave windows, lower rear extension; pharmacy dark log
2-story block. 1954 new church adjacent (east block of merged footprint)
excluded - contributing pair only, modeled in west strip of polygon."""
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
 {'gersId':'f740a75c-83a6-4fdc-b4cf-71c63d32c80f','version':2,
  'outline':[[-114.0961191,46.5078932],[-114.0962379,46.5078947],[-114.0962393,46.5078413],[-114.0962463,46.5078414],[-114.0962476,46.5077967],[-114.0962642,46.5077969],[-114.0962652,46.5077605],[-114.0962479,46.5077603],[-114.0962486,46.5077346],[-114.0962424,46.5077345],[-114.0962442,46.5076697],[-114.0961308,46.5076683],[-114.0961291,46.5077328],[-114.0961182,46.5077326],[-114.0961162,46.5078075],[-114.0960672,46.5078069],[-114.096068,46.5077789],[-114.0959239,46.507777],[-114.0959209,46.5078851],[-114.0961193,46.5078876],[-114.0961191,46.5078932]]},
]
footprints.use(FOOTPRINTS, name="St. Mary's Church and Pharmacy")
from _finish_st import *
b=B("70000364",wall=(0.90,0.88,0.83),roof=(0.38,0.35,0.32),trim=(0.95,0.94,0.90),accent=(0.30,0.24,0.18))
b.colors["log"]=(0.36,0.28,0.20)
# nave (south part of west strip), long axis N-S, front/tower at north end
sub_walls(b,-6.6,-13.8,2.1,0.6,4.3,0,"log")  # indep: photo p1 nave is dark log; only front/tower white clapboard
gable_prism(b,-2.25,-6.6,9.3,15.0,4.3,7.1,axis="y",wall_mat="log")
gable_prism(b,-2.25,-12.4,8.6,3.4,3.2,4.6,axis="y",wall_mat="log")  # lower rear extension; indep: narrower, less awning-like
# tall narrow nave windows east + west
for yy in (-10.5,-7.5,-4.5,-1.8):
 b.box("glass",2.16,yy,1.15,3.55,0.08,0.72); b.box("trim",2.13,yy,3.55,3.72,0.07,0.9)
 b.box("glass",-6.66,yy,1.15,3.55,0.08,0.72)
# bell tower at north front
sub_walls(b,-3.7,0.2,-0.3,3.6,8.6,0,"wall")  # indep: narrower tower per photo
b.box("accent",-2.0,3.62,0,2.9,1.5,0.16); b.box("glass",-2.0,3.66,2.9,3.7,1.1,0.12)  # arched entry recess + arch light (north)
b.box("glass",-2.45,3.44,5.2,7.3,0.42,0.08); b.box("glass",-1.55,3.44,5.2,7.3,0.42,0.08)  # paired tower windows
b.box("glass",-0.34,1.9,5.2,7.3,0.08,0.5)
b.box("trim",-2.0,1.9,8.6,8.85,3.6,3.6)              # belfry sill/cornice
for sx in (-1,1):
 for sy in (-1,1): b.box("trim",-2.0+sx*1.35,1.9+sy*1.25,8.85,10.35,0.26,0.26)  # open belfry posts (indep: thicker)
rail_along(b,[-3.35,3.15],[-0.65,3.15],0,9.7); rail_along(b,[-0.65,3.15],[-0.65,0.65],0,9.7); rail_along(b,[-3.35,0.65],[-3.35,3.15],0,9.7); rail_along(b,[-0.65,0.65],[-3.35,0.65],0,9.7)
pyramid(b,-2.0,1.9,3.1,3.1,10.35,11.55,mat="roof"); pyramid(b,-2.0,1.9,1.7,1.7,11.35,12.15,mat="trim")  # indep: smaller domed cupola, two-stage (was wide flat pyramid)
b.box("trim",-2.0,1.9,11.9,13.0,0.11,0.11); b.box("trim",-2.0,1.9,12.45,12.58,0.75,0.11)  # cross
# indep: unsourced nave chimney removed (none in photos)
# pharmacy: low two-story dark log block north of church (north end of west strip)
sub_walls(b,-6.2,5.1,2.9,10.95,5.4,0,"log")
gable_prism(b,-1.65,8.0,9.7,6.4,5.4,7.3,axis="x",wall_mat="log")
for xx in (-4.6,-1.7,1.2):
 b.box("glass",xx,11.0,0.95,2.35,0.85,0.08); b.box("glass",xx,11.0,3.35,4.65,0.85,0.08)
 b.box("glass",xx,5.04,0.95,2.35,0.85,0.08)
b.box("door",-0.2,11.0,0,2.2,0.95,0.1)
# indep: invented white connector removed; church and pharmacy are separate buildings (gap in footprint strip)
finish(b,["Logs from the first mission were utilized to build the present church",
 "front portion of the church and the steeple were added at a later date",
 "Adjacent to and north of the church, Father Ravalli erected the first pharmacy built in Montana",
 "low two-story pharmacy-office-hospital building just to the north of the church",
 "In 1954, a new church was built adjacent to old St. Mary's"],
 ["East block of merged footprint (1954 new church, non-contributing) NOT modeled - contributing church+pharmacy only, in west strip; orientation of nave/tower within strip inferred from photo view towards southwest + pharmacy-north text","Cupola dome approximated as pyramid; belfry X-railing simplified to rails","Hand-carved altar/trim interior not modeled"],
 "MAJOR merged footprint 26.4x25.0m/407m2 contains old church+pharmacy+1954 church; model occupies west strip only. Overture h3.68 rejected (tower ~12.5m w/ cross per photo proportions).",
 4.3,13.0,[1,3],az=35)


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
