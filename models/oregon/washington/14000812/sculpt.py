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
 {'gersId':'885f0ded-0802-4386-8da3-cf6608158421','version':1,
  'outline':[[-122.8790459,45.5120279],[-122.8790455,45.5120566],[-122.8791322,45.5120572],[-122.8791324,45.5120405],[-122.8792515,45.5120413],[-122.8792526,45.5119562],[-122.8791967,45.5119558],[-122.879197,45.511929],[-122.8791181,45.5119285],[-122.8791178,45.511953],[-122.8790477,45.5119525],[-122.8790476,45.5119622],[-122.8788932,45.5119613],[-122.8788923,45.512027],[-122.8790459,45.5120279]]},
]
footprints.use(FOOTPRINTS, name='Aloha Farmhouse')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish

REF="14000812"; AZ=135
# Text read; Photos PDF = "not yet digitized" placeholder page viewed, so
# substitute web (Wikipedia/Aloha Farmhouse summary) labelled in metadata.
# 1-story ca1915 Craftsman, Belluschi 1944/46: narrow beveled siding, wood
# shake moderately-pitched side-gable E-W ridge, broken gables N/S, knee
# brackets, banks of tall narrow fixed windows N/S, loggia (open gabled
# covered patio, exposed framing, posts) joining house to E outbuilding
# (wide shiplap fruit cellar/wood shed, lower ridge, deep N overhang),
# large concrete chimney S of ridge, raised concrete foundation.
b=B(REF, wall=(0.84,0.79,0.68), roof=(0.42,0.36,0.29), trim=(0.92,0.88,0.78), accent=(0.55,0.46,0.34))
b.colors["stone"]=(0.62,0.58,0.50); b.colors["door"]=(0.36,0.25,0.16)
main=[list(p) for p in b.pts[:12]]+[[3.7,4.0]]
b.walls(0.55,mat="stone",pts=main)          # raised concrete foundation
b.walls(3.05,0.5,mat="wall",pts=main)
outb=[[9.5,-3.35],[15.75,-3.4],[15.8,3.95],[9.5,3.95]]
b.walls(2.65,mat="accent",pts=outb)         # shiplap outbuilding, SE corner
# loggia: open, posts + lower gable roof between house and outbuilding
for x in (4.3,6.8,9.3):
    for y in (3.65,-3.05): b.box("trim",x,y,0,2.45,0.18,0.18)
gable_prism(b,9.6,0.3,12.6,8.1,2.65,4.25,axis="x",over=0.45)  # loggia+outbuilding roof, lower ridge
# main side-gable, ridge E-W; Overture heightM 5.4 = ridge
gable_prism(b,-4.3,0.1,16.6,13.6,3.05,5.4,axis="x",over=0.55)
# broken gables over N study / S kitchen bays
gable_prism(b,-5.5,5.4,4.6,3.0,3.0,4.15,axis="y",over=0.35)  # render1: broken gables oversized
gable_prism(b,-5.0,-5.4,4.6,3.0,3.0,4.15,axis="y",over=0.35)
# knee brackets under eaves (small trim blocks along N/S eaves)
for x in range(-11,4,3):  # render1: brackets read as floating dots, tuck under eave
    b.box("trim",x,6.55,2.7,3.02,0.14,0.55); b.box("trim",x,-6.4,2.7,3.02,0.14,0.55)
# openings per text: N entry+banks, S porch+bank+1/1s, W paired 1/1s
panels(b,1,3,1.0,2.75,w=0.75,doors=(1,))     # north: tall narrow bank + flush door
panels(b,3,4,1.1,2.6,w=0.7)
panels(b,7,3,0.9,2.7,w=0.8,doors=(0,))       # south entry bay + bank
panels(b,9,2,1.1,2.5,w=0.85)
panels(b,4,3,1.1,2.55,w=0.9,doors=(1,))      # west
# independent review: panels(13) put a door floating over the open loggia (e13 spans
# loggia+outbuilding); place woodshed opening + 5-panel door on outbuilding N wall only,
# and cap the outbuilding so it does not read hollow under the loggia roof.
b.box("accent",12.65,0.3,2.55,2.68,6.3,7.3)
b.box("trim",11.2,3.98,0.05,2.3,1.7,0.14); b.box("accent",11.2,4.02,0.1,2.2,1.45,0.14)
b.box("trim",14.3,3.98,0.05,2.3,1.05,0.14); b.box("door",14.3,4.02,0.05,2.2,0.85,0.14)
b.porch(7,width_frac=0.45,h=2.75,depth=1.5)  # south entry porch, simple posts
b.box("stone",-1.5,-0.8,4.2,6.0,0.95,0.95)   # large concrete chimney S of ridge
finish(b,3.05,6.0,
 ["Text: 1-story, narrow beveled siding, wood-shake side-gable E-W, broken gables N/S, knee brackets, tall narrow fixed window banks, open loggia joining house to shiplap outbuilding (lower ridge), concrete chimney/foundation",
  "SUBSTITUTE (Photos PDF not digitized, placeholder page viewed): web summary confirms eastern storage section joined by roof 1944; palette inferred, labelled"],
 ["Photo palette/openings unverified (not digitized); loggia/outbuilding split within footprint inferred from text SE-corner description; chimney above Overture 5.4 ridge",
  "Render1->2 + independent-review render3 recorded in README.md"],
 materials=[{"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf"},
  {"kind":"nominationPhotos","url":record(REF)["nominationPhotosUrl"],"cache":f"conflation/oregon/cache/{REF}-Photos.pdf","note":"not digitized placeholder"},
  {"kind":"substituteWeb","url":"https://en.wikipedia.org/wiki/Aloha_Farmhouse","note":"SUBSTITUTE for non-digitized photos"}],
 az=AZ,height_note="Overture heightM 5.4 adopted as main ridge; eave 3.05 one story on raised foundation; chimney 6.0 estimated")
