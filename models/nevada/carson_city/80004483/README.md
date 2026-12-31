---
nrhp_ref: 80004483
name: Bank Saloon
state: nevada
county: carson_city
city: Carson City
address: 418 S. Carson St.
gers_id: 55711280-9b6e-401e-ae15-66f3a8a0ea33
overture_version: 1
status: finished
held_reason: null
lon: -119.76725406
lat: 39.161420559999996
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004483
anchor:
  lon: -119.76725406
  lat: 39.161420559999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000001143610619f15dc0688297cfa8944340e7c3b30419f15dc0d879c0e1aa9443403fe603021df15dc0eab69fe7aa9443406865b1031df15dc0ce058948a8944340cff4126319f15dc051888043a89443401143610619f15dc0688297cfa8944340
  bbox:
  - -119.7673959
  - 39.161385
  - -119.767152
  - 39.1614656
publishable: true
footprint_problem: assumptive-size-exact
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004483 — Bank Saloon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Bank Saloon, 418 S Carson (NW corner Fifth/S Carson). NPS Text Section 7 + Photos viewed. One-story rectangle 30x70 ft, sandstone block (coursed E/S, random W), flat composition roof, low parapet stepping up from rear, three non-functioning chimneys S wall, entrance truncated SE corner single door sidelights/transom, E facade two bays large windows (reduced) cast-iron pilasters with medallions, S facade six openings (two panel doors transoms, four 1/1 double-hung), W single door+window.

## Match decision

Top candidate by name-sim 1.00 'Bank Saloon', score 31.7, dist 33.3 m (NRHP point offset S); footprint 21.1x8.9 m = 70x30 ft nomination exactly, truncated corner in outline. Evidence/dimension convergence overrides dist; Ormsby House 4db8921e (4740 m2, 9.8 m) rejected as neighbouring casino block. Flagged.
Anchor = footprint ring vertex-mean (-119.76725406, 39.161420559999996),
never the NRHP point [-119.76708895899998, 39.16109285500005]. Footprint 185.2 m2,
dist 33.3 m, score 31.7, sources ['OpenStreetMap'],
name 'Bank Saloon'. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 5.4 m. Eave 4.6 m one tall story / parapet total 5.4 m photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 80004483 Bank Saloon

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: E two large windows/cast-iron pilasters and S six openings are sparser than photo; only one of three S chimneys reads.
footprintProblem: assumptive-size-exact

## Assessment
One-story 30x70 ft sandstone rectangle, flat roof/stepping parapet and truncated SE corner exact in 21.1x8.9 m named footprint.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add E/S/W opening counts, pilaster medallions, three chimneys and sign band; identity is size/name-exact despite 33 m point offset.
