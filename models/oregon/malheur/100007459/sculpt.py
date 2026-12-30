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
 {'gersId':'932fe942-731c-406b-a6e1-fc12fc16c4d9','version':2,
  'outline':[[-117.2416911,43.9820088],[-117.2413099,43.9820088],[-117.2413099,43.9821371],[-117.2415204,43.9821371],[-117.2415204,43.9822709],[-117.2416911,43.9822709],[-117.2416911,43.9820088]]},
]
footprints.use(FOOTPRINTS, name='Rex Theater')
from _oregon_tranche1_helpers import band, prism, cone, gable_prism
from _oregon_helpers import panels
from _oregon_finish import finish
REF="100007459"; AZ=-35
# SUBSTITUTE SOURCES (nomination Text/Photos cache are .bad/not digitized;
# NPS not fetched per instructions; nomination photos NOT viewed):
# Wikipedia (citing nomination): 1928, two-story rectangular storefront,
# Art Deco, projecting metal marquee c.1931 w/ REX in red metal lettering,
# auditorium/stage/balcony/projection. Restore Oregon: two-story Art Deco,
# lighted marquee 1931, exterior masonry/brick repainting, marquee/box
# office. Rex Theater site: rebuilt 1928, art deco, balcony/proscenium.
# Footprint is L-shaped 30.5m wide x 29m, area 642m2: west block
# 13.7x29m fits a rectangular theatre; east southern wing 16.9x14.2m is
# undocumented in substitutes -> merged/oversize footprint, HELD.
b=B(REF, wall=(0.72,0.60,0.46), roof=(0.34,0.31,0.28), trim=(0.90,0.85,0.74), accent=(0.62,0.16,0.12))
b.colors["annex"]=(0.62,0.55,0.47); b.colors["door"]=(0.28,0.20,0.14)
# west theatre block x -12.6..1.0, y -12.3..16.6 (within footprint)
b.box("wall",-5.8,2.15,0,8.6,13.6,28.9)
from _oregon_tranche1_helpers import rect as _rect
b.walls(8.85,8.25,"trim",_rect(-5.8,2.15,13.95,29.25))  # parapet cap (walls only)
b.box("roof",-5.8,2.15,8.6,8.82,12.9,28.2)
b.box("accent",-5.8,-12.42,7.55,8.25,13.7,0.24)      # deco sign band, south front
# east southern wing (undocumented, lower/plain, labelled merged)
b.box("annex",9.45,-5.2,0,5.2,16.9,14.2)
b.box("roof",9.45,-5.2,5.2,5.45,17.2,14.5)
# south front (edge0 west->east; theatre centre t~0.22)
panels(b,0,2,0.05,3.3,w=1.6,mat="door",ts=[0.155,0.29])
panels(b,0,4,5.7,7.35,w=0.85,ts=[0.075,0.155,0.29,0.365])   # upper windows (inferred, substitute only)
panels(b,0,3,1.0,2.8,w=1.4,ts=[0.56,0.74,0.92])             # annex openings (undocumented wing, kept plain/small)
# projecting marquee over theatre entry, red/cream
b.box("accent",-5.8,-13.75,3.45,5.45,8.6,2.7)               # projecting metal marquee (substitute)
b.box("trim",-5.8,-13.75,3.30,3.48,8.8,2.9)                 # marquee soffit
b.box("trim",-5.8,-15.12,3.65,5.30,7.9,0.16)
b.box("accent",-5.8,-15.22,4.00,4.95,4.2,0.10)              # REX red letter band (no text geom)
b.box("trim",-5.8,-12.95,0,2.55,1.6,1.0)                    # box office (Restore Oregon)
b.box("glass",-5.8,-13.50,1.05,2.30,1.3,0.12)
# west side + north rear sparse windows
panels(b,5,5,5.7,7.35,w=0.9,ts=[0.16,0.34,0.52,0.70,0.88])
panels(b,5,3,1.1,2.9,w=0.9,ts=[0.28,0.52,0.76])
panels(b,4,3,5.7,7.35,w=0.9,ts=[0.25,0.5,0.75])
panels(b,1,3,1.1,3.1,w=1.1,ts=[0.25,0.5,0.75])              # annex east
mats=[{"kind":"substituteWeb","label":"Wikipedia Rex Theater (Vale, Oregon), citing NRHP nomination - nomination cache .bad/not digitized, NPS not fetched, nomination photos NOT viewed",
       "url":"https://en.wikipedia.org/wiki/Rex_Theater_(Vale,_Oregon)"},
      {"kind":"substituteWeb","label":"Restore Oregon rural historic theaters - Rex Theater Vale",
       "url":"https://restoreoregon.org/projects/most-endangered-places-oregons-rural-historic-theaters/"},
      {"kind":"substituteWeb","label":"Rex Theater Vale about page","url":"https://rextheatervale.com/about/"},
      {"kind":"nominationCacheBad","cache":"conflation/oregon/cache/100007459-Text.pdf.bad + 100007459-Photos.pdf.bad (not digitized; do not claim photo-reviewed)"}]
finish(b,8.6,8.85,
 ["SUBSTITUTE (labelled, nomination not digitized in cache, photos NOT viewed): Wikipedia citing nomination - 1928 two-story rectangular storefront Art Deco theatre, projecting metal marquee c.1931 with REX in red metal lettering, auditorium/balcony/stage/projection; Restore Oregon - two-story Art Deco, lighted marquee 1931, masonry/brick exterior repainted, box office; theatre site - rebuilt 1928, art deco, proscenium/balcony",
  "Footprint L-shaped 30.5x29.0m/642m2: west 13.7x29m block modelled as theatre, east southern 16.9x14.2m wing modelled lower/plain as undocumented merged volume"],
 ["HELD: footprint merged/oversize vs rectangular two-story description - east southern wing undocumented in substitute sources, may be neighbouring building merged by OSM/ML footprint; nomination text/photos unavailable (.bad), facade window rhythm/colour inferred from substitute descriptions only, NOT photo-reviewed; Overture height 4.27m contradicted by two-story description, eave 8.6m estimated"],
 materials=mats, held=True,
 held_reason="Footprint L-shaped/merged-oversize (30.5m wide, east southern wing undocumented) vs rectangular two-story theatre in substitute sources; nomination PDFs .bad/not digitized, not photo-reviewed - needs footprint split/rematch and nomination access before publish",
 mismatch="L-shaped footprint 30.5x29.0m/642m2 vs rectangular two-story storefront description; west 13.7m block fits theatre, east wing undocumented",
 az=AZ, height_note="Overture 4.27m rejected (two-story in substitutes); eave 8.6m estimated, parapet 8.85m")
