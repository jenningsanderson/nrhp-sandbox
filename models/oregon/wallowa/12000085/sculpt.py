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
 {'gersId':'6e831b01-8a09-4478-b572-f4ab0f738e59','version':2,
  'outline':[[-117.2790316,45.4250949],[-117.279032,45.4254102],[-117.2800008,45.4254096],[-117.2800004,45.4250943],[-117.2790316,45.4250949]]},
]
footprints.use(FOOTPRINTS, name='O.K. Theatre')
from _oregon_tranche1_helpers import *
from _oregon_finish import finish
REF = "12000085"; AZ = 180
# Evidence: O.K. Theatre 1918, board-form reinforced concrete w/ stucco skim
# front, 60x110ft, 4 bays (3 storefronts+theatre), westernmost bay 1-story
# stand-alone w/ simple parapet, main 2-story volume stepped parapet w/
# O.K. THEATRE name plate centre, squat pilasters, dentil bands, slender
# pilasters, tripartite projection windows (enclosed) below parapet, wide
# lintel; rear S 3-story fly-tower wall blank + 1-story west bay; gable roof
# w/ large wood louvered cupola (gable cap) centred on ridge, W slope extends
# over west bay, S 20ft+fly flat roofs, tall brick chimney W edge.
# Photos: nomination Photos PDF is .bad/not digitized; photos+figures are
# embedded in Text PDF pp.36-45 and were viewed there (front stepped
# parapet/marquee, rear blank fly wall) + Wikipedia/Oregon site record as
# substitute corroboration. NOT claimed as nomination-photo-PDF review.
# FOOTPRINT MERGED: 75.7x34.9m block row vs building 18.3x33.5m. Theatre
# sub-volume placed x -16.7..1.6 centred on NRHP point (-7.6,+3.5), full
# depth; HELD until footprint split.
b = B(REF, wall=(0.80,0.77,0.70), roof=(0.42,0.40,0.38), trim=(0.66,0.62,0.55), accent=(0.30,0.28,0.26))
# main volume x -12.2..1.6, west 1-story bay x -16.7..-12.2; y -14..20.9
setpts(b, rect(-5.3, 3.45, 13.8, 34.9)); b.walls(7.4, mat="wall")
setpts(b, rect(-14.45, 3.45, 4.5, 34.9)); b.walls(4.6, mat="wall")
# gable roof ridge N-S over main, W slope over west bay; fly flat S end
gable_prism(b, -6.6, 7.6, 15.2, 25.0, 7.4, 9.2, axis="y", over=0.25)  # ridge lowered behind parapet (indep review)
setpts(b, rect(-5.3, -10.9, 13.8, 6.2)); b.walls(12.2, mat="wall")   # fly tower S, 3-story (indep review: was 10.4)
b.flat_roof(12.2, mat="roof", overhang=0.15)
setpts(b, rect(-14.45, -10.9, 4.5, 6.2)); b.flat_roof(4.6, mat="roof", overhang=0.15)
# front (north, y=20.9) stepped parapet: steps + raised centre name plate
for (x0,x1,h) in [(-12.2,-8.6,9.0),(-8.6,-1.9,10.6),(-1.9,1.6,9.0)]:  # taller stepped parapet (indep review)
    b.box("wall", (x0+x1)/2, 20.75, 7.4, h, x1-x0, 0.45)
b.box("trim", -5.25, 21.02, 9.2, 10.35, 5.2, 0.14)      # O.K. THEATRE plate (enlarged)
for x in (-12.0,-8.6,-1.9,1.4):
    b.box("trim", x, 20.95, 6.2, 9.3, 0.55, 0.35)       # squat pilasters
    b.box("trim", x, 20.95, 9.3, 9.75, 0.4, 0.3)       # pilaster finial caps (text)
b.box("trim", -5.3, 20.98, 6.55, 6.95, 13.9, 0.22)      # dentil band
b.box("trim", -5.3, 20.98, 4.35, 4.75, 13.9, 0.22)      # wide lintel band
b.box("wall", -14.45, 20.75, 4.6, 5.9, 4.5, 0.45)       # west bay parapet
b.box("trim", -14.45, 21.0, 4.9, 5.6, 3.4, 0.14)        # recessed panel frame
# tripartite projection windows (enclosed/boarded) x3 groups
for gx in (-10.2,-5.3,-0.4):
    b.box("accent", gx, 20.97, 5.0, 6.4, 1.15, 0.16)
    b.box("accent", gx-1.25, 20.97, 5.0, 6.05, 0.8, 0.16)
    b.box("accent", gx+1.25, 20.97, 5.0, 6.05, 0.8, 0.16)
for x in (-12.1,-7.6,-3.0,1.5):
    b.box("trim", x, 20.96, 0.0, 4.4, 0.5, 0.3)         # bay pilasters
# storefronts: theatre entrance centre + marquee, flanking shops, west shop
b.box("glass", -5.3, 20.97, 0.1, 3.6, 3.4, 0.18)
b.box("door", -5.3, 21.02, 0.05, 3.1, 1.7, 0.18)
b.box("accent", -5.3, 21.85, 3.75, 4.35, 5.2, 1.9)      # marquee (photo)
for gx in (-10.2,-0.4,-14.45):
    b.box("glass", gx, 20.97, 0.35, 3.5, 3.1, 0.18)
    b.box("door", gx, 21.02, 0.05, 3.0, 1.0, 0.18)
# rear (south) fly wall: blank, basement windows + doors low (photo)
for gx in (-10.5,-6.5,-2.5):
    b.box("glass", gx, -14.05, 0.5, 1.4, 1.9, 0.16)
b.box("door", 0.6, -14.05, 0.05, 2.4, 1.0, 0.16)
b.box("door", -11.6, -14.05, 0.05, 2.4, 1.0, 0.16)
b.box("glass", -14.45, -14.05, 1.3, 2.6, 1.8, 0.16)     # west bay rear window
# wood louvered cupola centred on ridge + brick chimney W edge S
b.box("accent", -6.6, 7.6, 9.2, 10.9, 2.0, 2.0)
for k in range(3):
    b.box("trim", -6.6, 8.68, 9.55+k*0.42, 9.8+k*0.42, 1.5, 0.14)
gable_prism(b, -6.6, 7.6, 2.6, 2.6, 10.9, 11.65, axis="y", over=0.2, gable_mat="accent")
b.box("brick", -15.9, -8.0, 4.6, 9.6, 0.85, 0.85)
MATS = [{"kind":"nominationText","url":record(REF)["nominationTextUrl"],"cache":f"conflation/oregon/cache/{REF}-Text.pdf",
         "note":"photos/figures embedded pp.36-45 viewed (front/rear); Photos PDF .bad/not digitized"},
        {"kind":"substituteWeb","url":"https://en.wikipedia.org/wiki/OK_Theatre","note":"corroboration only"},
        {"kind":"nrhpAsset","url":record(REF)["nrhpUrl"]}]
finish(b, 7.4, 12.2,
 ["Text: 1918 board-form concrete, 60x110ft, 4 bays, 1-story west bay, stepped parapet+name plate, dentils/pilasters, tripartite projection windows, gable roof+wood louvered cupola, 3-story blank fly wall S, brick chimney",
  "Photos embedded in Text PDF pp.36-45 viewed (Photos PDF .bad): white stepped-parapet front, marquee, blank rear fly wall; Wikipedia substitute corroboration"],
 ["HELD: Overture footprint 75.7x34.9m is merged block row (2668m2) vs building 18.3x33.5m; theatre sub-volume centred on NRHP point, neighbours not modelled",
  "Nomination Photos PDF not digitized (.bad); photo evidence from Text-PDF embedded photos, labelled substitute"],
 materials=MATS, held=True,
 held_reason="Merged/oversize footprint: 75.7m-wide block row vs 60ft (18.3m) theatre; needs footprint split before publishing",
 mismatch="footprint 75.7x34.9m vs text 60x110ft (18.3x33.5m)",
 az=AZ, height_note="Overture 4.9m is merged-block average, rejected; parapet/cupola heights from text stories+photo proportions")
