# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys, math
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from footprint_builder import B, record, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'4bd46967-fd6b-4779-8860-1dbba51cd3f3','version':2,
  'outline':[[-120.346414,42.1890678],[-120.3464954,42.1890661],[-120.3464938,42.1889621],[-120.3461277,42.1889651],[-120.3461292,42.1890696],[-120.346414,42.1890678]]},
]
footprints.use(FOOTPRINTS, name='Alger Theatre')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "100010118"; AZ = 262  # indep: facade-front oblique (was 212, facade compressed at edge)
# SUBSTITUTE SOURCE (labelled): NPS nomination Text/Photos PDFs not digitized
# (both URLs return placeholder PNG, checked 2026-12-27). Evidence from
# Restore Oregon (nomination author) + HABS OR-176-21 photo + DPLA photo
# viewed: Alger Theatre 1940, J.W. DeYoung, Art Deco/modernistic, blade sign,
# distinctive tile work, restored lighted marquee. Photos: cream stucco
# stepped pylon facade (west, short end), teal tile vertical bands, vertical
# ALGER blade sign, projecting marquee canopy, tile ground floor w/ poster
# cases + central ticket entry, plain auditorium box behind.
b = B(REF, wall=(0.88,0.82,0.70), roof=(0.45,0.42,0.38), trim=(0.16,0.52,0.48), accent=(0.55,0.38,0.26))
b.colors["tile"] = (0.20,0.55,0.50); b.colors["cream"] = (0.92,0.88,0.78)
fp = list(b.pts)
b.walls(7.6, mat="wall")                        # auditorium box, footprint-rooted
b.flat_roof(7.6, mat="roof", overhang=0.2)
# INDEP REVIEW: auditorium read as hollow/open in render2 (flat-roof fan
# lost to painter sort); explicit roof slab over the rectangular box
_xs=[p[0] for p in fp]; _ys=[p[1] for p in fp]
b.box("roof", (min(_xs)+max(_xs))/2, (min(_ys)+max(_ys))/2, 7.55, 7.9,
      max(_xs)-min(_xs)-0.3, max(_ys)-min(_ys)-0.3)
band(b, 7.15, 7.75, "tile", 0.12)  # parapet coping band
band(b, 0, 3.1, "accent", 0.07)                 # tile ground floor (photo)
# stepped Art Deco pylon facade on west short end (x~-12.3, centre y~-2.1)
for w,h in [(11.4,8.6),(7.6,10.0),(4.2,11.3),(1.9,12.2)]:
    b.box("cream", -12.45, -2.1, 0, h, 0.85, w)
for dy in (-3.4,-1.15,1.15,3.4):                # teal tile vertical bands
    b.box("tile", -12.95, -2.1+dy, 3.1, 9.6-abs(dy)*0.55, 0.22, 0.85)
for i in range(5):                              # fluted centre ribs
    b.box("cream", -13.0, -2.9+i*0.4, 3.1, 11.9, 0.18, 0.2)
# vertical blade sign perpendicular to facade (photo), letter blocks suggested
b.box("tile", -13.9, -2.1, 4.6, 11.6, 2.1, 0.34)
for i in range(5):
    b.box("accent", -13.9, -2.32, 10.15-i*1.18, 10.85-i*1.18, 1.15, 0.1)
    b.box("accent", -13.9, -1.88, 10.15-i*1.18, 10.85-i*1.18, 1.15, 0.1)
# marquee canopy + fascia, ticket booth, poster cases, entry doors
# indep: marquee enlarged/deepened so canopy reads vs photo
b.box("tile", -14.1, -2.1, 3.45, 3.8, 3.6, 10.2)
b.box("cream", -14.1, -2.1, 3.8, 4.85, 3.45, 9.9)
b.box("tile", -14.1, -2.1, 4.85, 5.1, 3.6, 10.2)
b.box("glass", -13.1, -2.1, 0.15, 2.5, 1.3, 1.9)          # ticket booth
for dy in (-3.6, 3.6):
    b.box("glass", -12.95, -2.1+dy, 0.7, 2.55, 0.16, 1.35)  # poster cases
    b.box("door", -12.95, -2.1+dy*0.45, 0.1, 2.7, 0.16, 1.25)
# side exit doors / sparse auditorium openings
setpts(b, fp); panels(b, 2, 3, 0.4, 2.6, w=1.0, doors={0,2}); panels(b, 4, 2, 4.6, 6.2, w=0.9)
finish(b, 7.6, 12.2,
 ["SUBSTITUTE (nomination not digitized at NPS, placeholder PNG both URLs): Restore Oregon - opened 1940, architect James W. DeYoung, Art Deco, blade sign + distinctive tile work, restored lighted marquee, only surviving Art Deco theatre type in Lake County",
  "HABS OR-176-21 + DPLA photos viewed: cream stepped pylon facade, teal tile bands, vertical ALGER blade sign, projecting marquee, tile ground floor, poster cases, auditorium box behind"],
 ["Nomination text/photos unavailable - substitute-source model, recheck when NPS posts file; sign lettering suggested as blocks, no text geometry",
  "Render1: blade sign edge-on/invisible, blank auditorium wall - azimuth changed to oblique facade view, parapet band added"], az=AZ,
 materials=[{"kind": "nominationText", "url": record(REF)["nominationTextUrl"],
             "note": "NOT DIGITIZED - placeholder PNG returned 2026-12-27"},
            {"kind": "nominationPhotos", "url": record(REF)["nominationPhotosUrl"],
             "note": "NOT DIGITIZED - placeholder PNG returned 2026-12-27"},
            {"kind": "substitute", "name": "Restore Oregon, Lakeview's Alger Theater Now Designated",
             "url": "https://restoreoregon.org/2024/05/07/lakeviews-alger-theater-now-designated-in-the-national-register-of-historic-places/"},
            {"kind": "substitutePhoto", "name": "HABS OR-176-21 perspective view looking northwest (Wikimedia Commons)"},
            {"kind": "substitutePhoto", "name": "Alger Theater Lakeview DPLA photo (Wikimedia Commons)"},
            {"kind": "nrhpAsset", "url": record(REF)["nrhpUrl"]}],
 height_note="No Overture height; pylon/marquee proportions from HABS/DPLA photos")
