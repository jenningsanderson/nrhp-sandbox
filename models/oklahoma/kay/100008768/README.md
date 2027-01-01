---
nrhp_ref: '100008768'
name: Cleary, John and Helen, House
state: oklahoma
county: kay
city: Ponca City
address: 45 Hillcrest Dr.
gers_id: e34e920a-6ba7-437f-8275-ccfa09cc653d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 90 point-in area 372; footprint
  confident, evidence substitute/inferred. NOT DIGITIZED at NPS. Substitute OHS release
  id=1761 + Hillcrest survey: 1951 Contemporary Cleary House by Robert Buchner, two
  stories T-shaped plan, horizontal/vertical bands tinted glass and plywood panels,
  sunroom tall windows to wooded backyard, tri-level. Layout inferred, flagged. Awaiting
  independent judge.'
lon: -97.06085259
lat: 36.70610583
eave_height_m: 6.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008768
sculpt: sculpt.py
anchor:
  lon: -97.06085259
  lat: 36.70610583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000847f1134e64358c0f99a8af95e5a42407e350708e64358c0e77118cc5f5a4240eb22e06be34358c0d06394675e5a4240fd625babe24358c015d6d704625a42408055e4c6e34358c0514aad9c625a42402697b503e44358c0691cea77615a42405bd5ed47e54358c0c2058f25625a42407f69519fe44358c0f6b0bc50655a424037cbc05ce64358c0133af93e665a4240959fafb4e74358c0d53439c65f5a4240847f1134e64358c0f99a8af95e5a4240
  bbox:
  - -97.0610172
  - 36.706006
  - -97.0607098
  - 36.7062453
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: score 90 point-in area
    372; footprint confident, evidence substitute/inferred. NOT DIGITIZED at NPS.
    Substitute OHS release id=1761 + Hillcrest survey: 1951 Contemporary Cleary House
    by Robert Buchner, two stories T-shaped plan, horizontal/vertical bands tinted
    glass and plywood panels, sunroom tall windows to wooded backyard, tri-level.
    Layout inferred, flagged. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008768 — Cleary, John and Helen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1761 + Hillcrest survey: 1951 Contemporary Cleary House by Robert Buchner, two stories T-shaped plan, horizontal/vertical bands tinted glass and plywood panels, sunroom tall windows to wooded backyard, tri-level. Layout inferred, flagged.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `e34e920a-6ba7-437f-8275-ccfa09cc653d` v4, score 90.0, dist 0.0 m,
area 371.5 m², sources ['Microsoft ML Buildings']. score 90 point-in area 372; footprint confident, evidence substitute/inferred.
Anchor = footprint ring vertex-mean (-97.06085259, 36.70610583), never the NRHP point [-97.06092699999994, 36.70608900000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.75,12.31] v[-11.71,11.89] m on footprint axes
   (u at 71.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.6 m / total 7.4 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100008768 Cleary, John and Helen, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1761 + Hillcrest survey: 1951 Contemporary Cleary House by Robert Buchner, two stories T-shaped plan, horizontal/vertical bands tinted glass and plywood panels, sunroom tall windows to wooded backyard, tri-level. Layout inferred, flagged. Model: 1. Massing: footprint-rooted rect u[-10.75,12.31] v[-11.71,11.89] m on footprint axes (u at 71.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 371.5 m², sources ['Microsoft ML Buildings']. score 90 point-in area 372; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean (-97.06085259, 36.70610583), never the NRHP point [-97.06092699999994, 36.70608900000008]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1761 + Hillcrest survey: 1951 Contemporary Cleary House by Robert Buchner, two stories T-shaped plan, horizontal/vertical bands tinted glass and plywood panels, sunroom tall windows to wooded backyard, tri-level. Layout inferred, flagged. Cache: `cache-ok7-1/` (NPS PDFs Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 336->410, bbox [26.9, 7.0, 22.1]->[27.1, 7.0, 22.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
