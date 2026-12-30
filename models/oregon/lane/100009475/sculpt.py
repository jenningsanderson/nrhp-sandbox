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
 {'gersId':'4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438','version':3,
  'outline':[[-123.0250552,44.0503493],[-123.0254494,44.0503466],[-123.0254452,44.0500285],[-123.025059,44.0500312],[-123.0250592,44.0500524],[-123.025114,44.050052],[-123.0251144,44.0500809],[-123.0250366,44.0500814],[-123.0250393,44.0502819],[-123.0249926,44.0502822],[-123.0249951,44.050475],[-123.0250568,44.0504746],[-123.0250552,44.0503493]]},
]
footprints.use(FOOTPRINTS, name='Springfield High School')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF="100009475"; AZ=-60
# Evidence: nomination Text+Photos PDFs both .bad/not digitized in cache --
# SUBSTITUTE sources viewed, labelled, NOT nomination-reviewed: Lookout
# Eugene-Springfield 2025 article+photos (incl. 1950 photo) and Campfire
# Collaborative summary quoting nomination. 1921 Classical Revival, concrete
# painted stucco (pale blue-grey in modern photo), 2 stories over raised
# basement (3-story masonry), large central bay, 4 pilasters/columns flanking
# entry, arch over entrance, five-sided window above front door, pedimented
# central pavilion, original double-hung wood windows w/ decorative lintels,
# flat roof behind wide eaves/cornice, 1930s addition, detached 1938 shop
# (2nd contributing building, not in this footprint).
b=B(REF, wall=(0.78,0.82,0.85), roof=(0.42,0.42,0.42), trim=(0.90,0.91,0.90), accent=(0.55,0.58,0.60))
b.colors["glass"]=(0.30,0.36,0.40); b.colors["stone"]=(0.62,0.65,0.67); b.colors["door"]=(0.45,0.32,0.22)
b.walls(8.9)                                    # footprint-rooted main+addition mass
band(b,0.0,1.55,"stone",0.07)                   # raised basement
band(b,8.25,8.9,"trim",0.30)                    # wide cornice/eaves
b.flat_roof(8.9,overhang=0.15)
# West front (Mill St): paired windows 3 bays each side of central pavilion
panels(b,1,7,2.3,4.35,w=1.7); panels(b,1,7,5.35,7.45,w=1.7)
panels(b,1,7,0.35,1.35,w=1.3)
for idx,cnt in [(0,6),(2,6),(7,4),(9,4),(11,2)]:
    panels(b,idx,cnt,2.3,4.35,w=1.55); panels(b,idx,cnt,5.35,7.45,w=1.55)
    panels(b,idx,cnt,0.35,1.35,w=1.15)
# Central pavilion projecting west, pediment, columns, arched entry
a,c=b.edges()[1]; cy=(a[1]+c[1])/2; fx=a[0]
b.box("wall",fx-0.55,cy,0,9.6,1.5,10.6)  # indep: wider large central bay (substitute)
b.box("trim",fx-0.55,cy,8.25,8.85,1.8,11.0)
b.tri("trim",[fx-1.35,9.6,-(cy-5.3)],[fx-1.35,9.6,-(cy+5.3)],[fx-1.35,11.5,-cy])  # indep: pediment readable vs substitute photos
b.box("trim",fx-1.32,cy,9.55,10.1,0.18,5.5)     # name/date panel under pediment
for dy in (-4.1,-1.4,1.4,4.1):                # indep: four flat pilasters (substitute wording), not thin columns
    b.box("trim",fx-1.42,cy+dy,1.55,8.25,0.28,0.85)
b.box("door",fx-1.38,cy,0.05,2.95,0.2,1.8)      # front door
b.box("trim",fx-1.36,cy,3.25,4.55,0.18,2.3)     # five-sided window above door
b.box("glass",fx-1.44,cy,3.4,4.4,0.18,1.9)
b.box("glass",fx-1.36,cy,5.35,7.45,0.18,1.9)    # central paired window, 2nd floor
b.box("stone",fx-1.9,cy,0.0,0.35,2.2,4.2)       # entry steps/plinth
finish(b,8.9,11.5,
 ["SUBSTITUTE sources (nomination Text+Photos .bad/not digitized; NOT nomination-reviewed): Lookout Eugene-Springfield 2025 + 1950 photo viewed -- pale stucco Classical Revival, raised basement + 2 floors, central pedimented pavilion, columns flanking arched entry, five-sided window over door, paired double-hung windows, flat roof/wide cornice; Campfire summary quoting nomination: 1921, Charles H. Burggraf, concrete stucco, decorative lintels, 1930s addition",
  "Footprint: main block + east/north addition mass rooted as one Overture polygon; height 8.87m Overture adopted"],
 ["Detached 1938 shop (2nd contributing building) not in this GERS footprint -- not modelled",
  "Addition (1930s) height/fenestration not documented in substitutes; modelled at main height with same rhythm, labelled uncertain",
  "Front assumed west to Mill St (east side of Mill between D/E per substitute); verify in independent review"],
 az=AZ,height_note="Overture heightM 8.87 adopted as eave; pediment total 11.25 from substitute photos",
 materials=[{"kind":"substituteArticle","url":"https://lookouteugene-springfield.com/story/springfield/2025/06/24/historic-springfield-schoolhouse-will-turn-into-40-rental-apartments/","note":"nomination Text+Photos .bad/not digitized; substitute article + 1950/modern photos viewed, labelled"},
  {"kind":"substituteSummary","url":"http://campfirelab.com/press/2020/10/16/aia-northwest-and-pacific-region-announces-2020-awards-cnc7s-gr5cy-6gsbf-j8ssg-k2xgh-3wyx5-b2z4f-nwfn7","note":"architect summary quoting nomination details"}])
