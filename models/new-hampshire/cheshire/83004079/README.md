---
nrhp_ref: 83004079
name: Stonehenge
state: new-hampshire
county: cheshire
city: Dublin
address: Windmill Hill Rd.
gers_id: 2540a50c-a68b-464c-9548-3f33cca99cdc
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held: nearest
  2540a50c 189.9m2 dist44.4m score0, next 103m irregular 240.6m2 rejected by distance/form;
  near-square rectangle converges with main+full front porch. 25-50m band justified
  by isolation + size/form, no name in footprint.... footprint fit 3 (JUDGE, mean
  3.2 HELD)'
lon: -72.0504618
lat: 42.8951049
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004079
sculpt: sculpt.py
anchor:
  lon: -72.0504618
  lat: 42.8951049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000005aadac93b0352c0877b1b5190724540c567fc0c390352c0d3b6065b917245403caf67be390352c0c0812447957245407cf1457b3c0352c07346393d9472454005aadac93b0352c0877b1b5190724540
  bbox:
  - -72.0505665
  - 42.8950292
  - -72.0503571
  - 42.8951806
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held:
    nearest 2540a50c 189.9m2 dist44.4m score0, next 103m irregular 240.6m2 rejected
    by distance/form; near-square rectangle converges with main+full front porch.
    25-50m band justified by isolation + size/form, no name in footprint.... footprint
    fit 3 (JUDGE, mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004079 — Stonehenge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

Stonehenge c.1889: 2-1/2-story gambrel-roofed house, first story and end chimneys of massive random boulder construction, shingle-covered upper stories, full porch across front, 8/8 windows ground floor, 6/6 above, three Richardsonian eyebrow dormers rear; above front porch two shingled shed dormers flanking centre dormer with door to railed balcony, low triple shed dormer above. Rear gambrel wing removed 1953, barn taken down c.1970. Photos: front with porch/balcony/dormers, stone end chimney elevation.

## Match decision

ASSUMPTIVE identity_held: nearest 2540a50c 189.9m2 dist44.4m score0, next 103m irregular 240.6m2 rejected by distance/form; near-square rectangle converges with main+full front porch. 25-50m band justified by isolation + size/form, no name in footprint.
Chosen GERS `2540a50c-a68b-464c-9548-3f33cca99cdc` v4, score 0.0, dist 44.4 m,
area 189.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0504618, 42.8951049), never the NRHP point
(-72.04981775999994, 42.89497609000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 11.2°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 6.4 m / total 9.2 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Gable-plus-shed approximation replaced with true gambrel (steep lower + shallow upper slopes both sides, filled gambrel end profiles, attic windows); boulder first story darkened with protruding coursed boulders vs browner shingle upper walls; flanking/centre/triple/rear dormers glazed with shed caps. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004079 Stonehenge
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/3/3/2/3 = 2.8
Verdict: HELD
Largest discrepancy: Restore true gambrel profile and boulder-first-story/shingle-upper contrast, with glazed shed dormers instead of blank boxes.
footprintProblem: unsure-match
Full front porch, balcony rail, massive end chimneys and flanking/centre dormer arrangement are present in outline.
Roof is a gable-plus-shed approximation with visible gaps/boxy dormers, not the smooth gambrel and eyebrow/shed dormer system in text/photos.
Boulder story is a pale band and walls are uniform taupe, so the defining random-boulder versus shingle material split is lost.
Identity weakest in group: 44.4 m, score 0, near-square outline only; isolation/form keep it plausible but unverified.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Dormers are protruding glazed boxes cutting the gambrel slope and the triple dormer sits on the upper slope; integrate flanking/centre dormers flush into the gambrel face with balcony legible, and carry boulder texture beyond a dark band.
footprintProblem: unsure-match
True gambrel profile (steep lower/shallow upper slopes, filled ends) and dark boulder first story vs shingle upper walls are a real improvement over the gable-plus-shed stage 3. Dormer complexity is evidence-based but boxy; window rhythm regular, no invented silhouette details. Improvement vs prior mean 2.8, still below bar; identity weakest (44.4 m, score 0).
