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
 {'gersId':'02f16447-d75f-4f25-a134-27d538a4dadf','version':4,
  'outline':[[-124.2245999,43.4050377],[-124.2245668,43.4050377],[-124.2245672,43.4048876],[-124.2244635,43.4048875],[-124.2244634,43.4049362],[-124.2242059,43.4049358],[-124.2242052,43.4051833],[-124.2245995,43.4051839],[-124.2245999,43.4050377]]},
]
footprints.use(FOOTPRINTS, name='Liberty Theatre')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100009056"; AZ=35
# NOMINATION NOT DIGITIZED in cache (.bad). Substitute sources (labelled):
# Oregon SHPO/OPRD listing summary via OregonToday/BeachConnection + Oregon
# ArtsWatch 2025 restoration article with 1924 & 2025 exterior photos VIEWED.
# 1924 Moorish Revival, Tourtellotte & Hummel, concrete/stucco, incised-stucco
# corner towers, decorative copper domes (8.5ft dia, reinstalled 2022) on
# NE/SE pilasters w/ 20ft flagpoles, arched entries, LIBERTY panel, red trim.
b=B(REF, wall=(0.84,0.78,0.66), roof=(0.45,0.42,0.38), trim=(0.55,0.20,0.16), accent=(0.16,0.24,0.36))
b.colors["copper"]=(0.62,0.36,0.22)  # INDEP bright copper domes
b.colors["cream"]=(0.90,0.85,0.72)
b.walls(10.6)
for _x in range(-9,22,3):  # INDEP segmented solid roof over whole footprint
    for _y in range(-13,19,3):  # (NW quadrant was open tray; slabs painter-covered)
        if _x<1 and _y<3 and _x<-7: continue
        if _x>=1 and _y<-8: continue
        b.box("roof",_x+0.5,_y+0.5,10.6,10.9,3.05,3.05)
b.box("cream",21.9,5.0,10.6,11.05,0.3,24.0)
# east (Sherman) facade edge5: stepped corner towers, domes, flagpoles
for ty in (-6.9,16.9):
    b.box("cream",21.0,ty,0,12.3,3.4,3.6)
    b.box("cream",21.0,ty,12.3,12.75,2.6,2.8)          # stepped cap
    b.box("trim",22.78,ty-1.25,6.8,11.9,0.18,0.35)      # incised red verticals
    b.box("trim",22.78,ty+1.25,6.8,11.9,0.18,0.35)
    prism(b,21.0,ty,1.32,12.75,13.05,mat="copper",n=16) # 8.5ft dome drum
    cone(b,21.0,ty,1.42,13.05,13.75,mat="copper",n=16)  # INDEP: shallow saucer/onion dome per photos (was tall cone)
    prism(b,21.0,ty,0.16,13.7,14.05,mat="copper",n=8)   # finial
    for _h in range(12,20): b.box("trim",18.6,ty,_h,_h+1.02,0.22,0.22)  # INDEP segmented flagpole west of tower
    panels(b,5,1,4.7,6.5,w=1.0) if False else None
# tower windows (east face, manual placement)
for ty in (-6.9,16.9):
    b.box("trim",22.72,ty,4.6,6.6,0.16,1.2); b.box("glass",22.82,ty,4.75,6.45,0.16,0.95)
    b.box("glass",22.82,ty,10.9,11.9,0.16,0.6)
# central facade: red frieze band, LIBERTY panel, small center window above
b.box("trim",21.95,5.0,9.55,10.55,0.22,15.5)
b.box("accent",21.98,5.0,7.35,9.15,0.24,11.5)
b.box("cream",22.02,5.0,7.55,8.95,0.10,10.9)
b.box("accent",22.08,5.0,7.70,8.80,0.10,10.3)
b.box("trim",22.0,5.0,9.7,10.9,0.2,1.0); b.box("glass",22.12,5.0,9.85,10.75,0.14,0.7)
# four center windows, arched entries, marquee slab (1924/1947 photos)
for wy in (0.2,3.4,5.6,8.8):
    b.box("trim",21.92,wy,4.6,6.6,0.18,1.25); b.box("glass",22.02,wy,4.75,6.45,0.16,1.0)
# INDEP entries per 2025/1924 photos: central double door + arched passage
# toward north tower, not three equal doors
for wy,wd in [(5.0,3.4),(12.3,2.6)]:
    b.box("trim",21.92,wy,0.05,3.3,0.2,wd); b.box("door",22.02,wy,0.05,3.05,0.18,wd-0.4)
    b.box("trim",21.95,wy,3.3,3.75,0.2,wd-0.8)
b.box("accent",23.1,7.6,3.55,3.95,2.6,11.0)            # marquee over entries
b.box("cream",23.1,7.6,3.95,4.25,2.4,10.6)
# north (Washington) long side edge6: pilaster strips, sparse small windows
for k in range(6):
    x=-6+k*5.2; b.box("cream",x,18.85,0,10.6,0.7,0.25)
for x in (-3,7,16):
    b.box("trim",x,18.9,5.2,6.7,1.1,0.18); b.box("glass",x,19.0,5.35,6.55,0.9,0.16)
panels(b,4,4,5.0,6.5,w=1.0)   # south side windows
panels(b,1,3,5.0,6.5,w=1.0)   # west annex
MATS=[{"kind":"substituteSummary","note":"Nomination Text/Photos PDFs not digitized in cache (.bad); OPRD listing summary via OregonToday","url":"https://oregontoday.net/liberty-theatre-gets-its-historic-nomination-july-14-2023/"},
 {"kind":"substitutePhotosViewed","note":"1924 + 2025 exterior photos viewed (Little Theatre on the Bay courtesy)","url":"https://www.orartswatch.org/best-christmas-ever-north-bends-liberty-theatre-completes-10-year-restoration-just-in-time-for-holiday-shows/"},
 {"kind":"substituteDomeDetail","note":"copper domes 8.5ft dia on NE/SE pilasters, 20ft flagpoles","url":"https://oregontoday.net/moorish-domes-liberty-theatre-july-25-2022/"},
 {"kind":"nrhpAsset","url":record(REF)["nrhpUrl"]}]
finish(b,11.05,14.55,
 ["SUBSTITUTE (nomination not digitized, .bad in cache): OPRD summary - 1924 Moorish-inspired, Tourtellotte & Hummel, towers by incised stucco, decorative copper domes, arched entry openings, stucco, historically-based repaint, domes reinstalled",
  "Substitute photos VIEWED (1924 + 2025): cream stucco east facade, stepped corner towers with red incised trim, central LIBERTY panel under red frieze, 4 center + tower windows, arched entries, marquee, long near-blank north side with pilasters, small domes/flagpoles on corner towers"],
 ["Nomination text/photos NOT read/viewed (not digitized) - bay counts from substitute photos only; west annex massing/height inferred from footprint; marquee is historic (1924/47) form, current reader-board/signage not modelled; lettering not modelled",
  "Render1: north side dominated, east Moorish facade compressed; render2 NE azimuth, domes enlarged, fan roof replaced with block slabs"],
 materials=MATS, az=AZ,
 height_note="Overture heightM 4.49 (Microsoft ML) rejected as contradicted by photos; facade ~11m, dome top 14.55m estimated from photo proportions + 8.5ft dome dia; flagpoles extend above total")
