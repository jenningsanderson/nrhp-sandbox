---
nrhp_ref: 93000689
name: Chollar Mansion
state: nevada
county: storey
city: Virginia City
address: 565 S. D St.
gers_id: 5720dbe2-d1d1-4866-833f-c77ec1fc466d
overture_version: 3
status: finished
held_reason: null
lon: -119.65214040000001
lat: 39.3026744
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000689
sculpt: sculpt.py
anchor:
  lon: -119.65214040000001
  lat: 39.3026744
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008fef41bebae95dc05138166fbfa64340d54d1883bde95dc01aa9520ec1a64340b043eb97bee95dc0cf1db3a2bca643406ae514d3bbe95dc006ad7603bba643408fef41bebae95dc05138166fbfa64340
  bbox:
  - -119.6522579
  - 39.3025822
  - -119.6520229
  - 39.3027666
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000689 — Chollar Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; porch is later addition per nomination, modelled as extant. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

early-1860s square 2.5-story brick Italianate mine-office/residence, stone foundation, dentiled cornice low hip standing-seam roof chimneys each corner balustrade apex, north+south roof dormers, two-story balustraded porch N/E/S (not original), symmetrical openings, west D St elevation three bays central entrance side/transom lights portico, east entrance, narrow double-hung multi-lite windows stone sills/lintels. Small south residence NOT modelled. Photos 1,3 viewed.

## Match decision

Chosen GERS `5720dbe2-d1d1-4866-833f-c77ec1fc466d` v3, score 48.6, dist 16.4 m,
area 249.7 m², sources OpenStreetMap, Microsoft ML Buildings. score48.6 name-sim1.00 dist16.4m margin30.1; 16.0x15.6m square fits text.
Anchor = footprint ring vertex-mean (-119.65214040000001, 39.3026744), never the NRHP point
(-119.65183435699998, 39.30269846300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×15.6 m block on footprint axes
   (u at 69.4°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.8 m / total 10.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 93000689 Chollar Mansion

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Two-story balustraded porch is modeled on one elevation only (nomination: N/E/S) as floating decks without porch roof, and the apex balustrade is missing; corner chimneys lack their capped profile.
footprintProblem: none

## Assessment
Square brick 2.5-story massing on a footprint-sized 16x15.6 m plan, low hip with flat apex, four corner chimneys, two dormers, three-bay west front with central portico and regular stone-trimmed sash match Photo 1 and Section 7.

## Regression / detail checks
Window regularity: strict symmetrical bays on all elevations. Silhouette: chimneys/dormers present and correctly placed; porch decks are the main silhouette weakness.

## Fix instructions
Optional: wrap porch to N/E/S with roof, add apex balustrade and chimney caps.
