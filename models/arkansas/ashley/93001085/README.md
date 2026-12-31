---
nrhp_ref: '93001085'
name: Crossett Experimental Forest Building No. 6
state: arkansas
county: ashley
city: Crossett
address: AR 133 S of Crossett
gers_id: a9bd0c7c-09f1-4692-b49d-5f29b799c03d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: assumptive/merged match, see README match decision'
lon: -91.93889156
lat: 33.03282234
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001085
sculpt: sculpt.py
anchor:
  lon: -91.93889156
  lat: 33.03282234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000053aef02e17fc56c027f50ab034844040dc7af25517fc56c01c53c1f231844040fb68273916fc56c04ca94bc631844040729c251216fc56c0564b95833484404053aef02e17fc56c027f50ab034844040
  bbox:
  - -91.9389243
  - 33.032769
  - -91.9388471
  - 33.0328579
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: assumptive/merged match, see README
    match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001085 — Crossett Experimental Forest Building No. 6

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo plates in Text PDF viewed; separate Photos PDF is a not-digitized placeholder)

c.1940 CCC Plain Traditional/Craftsman, 1.5-story rectangular, gable composition roof, novelty siding, continuous cast concrete foundation, no chimney. North pair six-pane casements + small porch two columns gabled roof single door, central fan-shaped louvered vent half-story. West pair casements, garage door, casement, door, stationary + casement. South glass enclosed greenhouse. East pair casements front/rear, double door to modern building via covered walkway + casement. Photo viewed north: dark novelty siding, huge louver vent, paired casements, porch right. Photos PDF placeholder; plate in Text viewed.

## Match decision

Chosen GERS `a9bd0c7c-09f1-4692-b49d-5f29b799c03d` v4, score 34.1, dist 5.9 m,
area 59.1 m², sources Microsoft ML Buildings. score 34.1, dist 5.9m, area 59.1m2, margin only 4.0 over 208m2 east building; that larger east footprint is rejected as the documented more-modern building reached by covered walkway, small 7.2x9.8m fits storage/office + greenhouse; identity_held=true (low margin).
Anchor = footprint ring vertex-mean (-91.93889156, 33.03282234), never the NRHP point [-91.93883037999996, 33.03290429400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination (see sculpt.py `massing`).
2. Openings/features: bay rhythm, doors/windows, porch/tower/chimneys per Section 7/photos (`openings`).
3. Refinement: rails, dormers, bands, steps, documented silhouette details (`refine`).

Heights eave 3.2 m / total 5.8 m from story count and photo proportion.
Palette WALL [0.42, 0.36, 0.28, 1] ROOF [0.3, 0.29, 0.27, 1] ACCENT [0.55, 0.65, 0.62, 1] texture wood, from documented materials (B/W photos; colour inferred where nomination silent, flagged).
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photo plates were sufficient for form; no signage lettering modelled.

## Judge reviews

# Judge — 93001085 (Ashley County, Arkansas)

Independent judge (ar-ashley-judge), separate from sculptor. Compared candidate.gltf render and sculpt.py/README against nomination Section 7 and photo plates in cache-ashley-a/cache-ashley-b (not-digitized cases noted). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Wall texture is not shown by the flat render script, so materials judged from palette/texture in sculpt.py.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: central fan-shaped louvered vent is a large rectangular panel and south glass greenhouse dominates as a solid teal block
footprintProblem: none

Small 1.5-storey gabled CCC building, north porch with two columns, paired casements, greenhouse, covered-walkway stub and no chimney match Section 7/photo; small footprint correctly chosen over larger modern east building, though margin is low/identity held. Novelty siding colour inferred from B&W. Regression/detail: regular casement rhythm, vent shape is detail error, no dormer/signage; greenhouse glazing should be panelled, not solid.
