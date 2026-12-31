---
nrhp_ref: '84003027'
name: Grant County Courthouse
state: oklahoma
county: grant
city: Medford
address: W. Guthrie St.
gers_id: 07db608a-3c7b-4782-b106-e1821413bb42
overture_version: 4
status: finished
held_reason: null
lon: -97.73429229999999
lat: 36.80856655
eave_height_m: 11.4
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003027
sculpt: sculpt.py
anchor:
  lon: -97.73429229999999
  lat: 36.80856655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f0d12c1afc6e58c011aad4ec8167424011ad7026016f58c02f1fa4028267424041481630016f58c0a939d44a7c674240206dd223fc6e58c08bc404357c674240f0d12c1afc6e58c011aad4ec81674240
  bbox:
  - -97.7344475
  - 36.808478
  - -97.7341371
  - 36.8086551
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003027 — Grant County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

1909 three-story rectangular red-brick + faced-limestone courthouse, limestone foundation, pitched red-tile roof, slightly projecting centre, monumental pedimented portico paired Corinthian columns + balustraded 2nd-floor balcony, wide limestone arch ground entry with buff-stone infill, modillion limestone cornice, patterned first-floor brick, pilasters above first floor, stone sills/lintel bands, smaller rear limestone pediment. Photo viewed: 7-bay front, triple centre windows upper floors.

## Match decision

Chosen GERS `07db608a-3c7b-4782-b106-e1821413bb42` v4, score 37.8, dist 2.2 m,
area 529.7 m², sources OpenStreetMap, Microsoft ML Buildings. score37.8 dist2.2 area529.7 27.5x19.3m, margin 28.6; Overture height 8.2m below 3-story eave so heights from photo proportion. Front taken as +v (north); orientation inference flagged.
Anchor = footprint ring vertex-mean (-97.73429229999999, 36.80856655), never the NRHP point (-97.73445027299994, 36.80867479900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.5×19.3 m block on footprint axes (u at 0°), roof/portico/wing massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, awnings/signage forms as documented; lettering/emblems not modelled.

Heights eave 11.4 m / total 14.2 m from nomination form and photo proportion.
Palette WALL [0.48, 0.24, 0.18, 1], ROOF [0.55, 0.22, 0.16, 1], ACCENT [0.2, 0.22, 0.25, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient for form; identity caveats above remain.

## Judge reviews

# Judge — 84003027 Grant County Courthouse (independent, separate from sculptor)
Evidence: nomination Section 7 + photo in cache-ok1-3; candidate render viewed.
Scores: 4/3.5/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: pilasters above first floor, modillion limestone cornice and buff-stone arch infill are simplified to plain bands/arch; front orientation (+v/north) is an inference to verify.
footprintProblem: none
Critique: Three-story rectangular red-brick/limestone massing, pitched red-tile hip roof, slightly projecting centre, monumental pedimented portico with paired columns, balustraded 2nd-floor balcony, wide arched ground entry, triple centre upper windows within 7-bay front, stone bands/foundation and smaller rear pediment all match nomination/photo. Side/rear fenestration is regular and plausible; patterned first-floor brick and stone sills/lintels are not legible. Footprint 27.5x19.3m/529.7m2, score 37.8, margin 28.6 is defensible. Regression/detail: windows regular with no overlap, silhouette details (pediment, balcony rail, rear pediment) present, no spurious spire/statue/chimneys/dormers.
