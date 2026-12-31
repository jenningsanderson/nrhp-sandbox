---
nrhp_ref: 85001318
name: Pike House
state: new-hampshire
county: sullivan
city: Goshen
address: NH 10
gers_id: e4170f4a-8ded-4583-9e8b-3093b67e304a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-3): 28m assumptive match unconfirmed;
  ell/garage inline orientation unconfirmed vs nomination ell from north elevation,
  identity/orientation unresolved (JUDGE)'
lon: -72.1477515625
lat: 43.3006399125
eave_height_m: 3.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001318
sculpt: sculpt.py
anchor:
  lon: -72.1477515625
  lat: 43.3006399125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002fa93528750952c0add62e127fa6454064a25236760952c0a861aefb7da645403b8501f0740952c044183f8d7ba64540b26dac1f760952c0ebd275977aa64540533d997f740952c0c303143477a64540d105f52d730952c0ce07baac78a64540a108f368740952c0ebb8d04b7ba6454060330a93730952c03d55cf937ca645402fa93528750952c0add62e127fa64540
  bbox:
  - -72.1478401
  - 43.3005128
  - -72.147655
  - 43.3007529
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (sullivan-3): 28m assumptive match unconfirmed;
    ell/garage inline orientation unconfirmed vs nomination ell from north elevation,
    identity/orientation unresolved (JUDGE)'
  sculptor_agent: 9b3750e9-3eaf-4aa3-ab87-44aadf73783f
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001318 — Pike House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held: assumptive match (identity_held), awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1812 1.5-story plank cape, aluminum siding (white in photo), granite foundation, gable; main 45x26ft 5x2 bays, central door rectangular sidelights, picture windows replacing paired sash each side, brick chimney off-centre rear slope + modern exposed rear chimney, small porch cement floor/steps; ell+connected garage 39x22ft from north elevation; cottage/playhouse separate. Photo: white main right, garage/ell left, light roof, porch at door.

## Match decision

Chosen e4170f4a 189.7m2 dist28.4 score11.6, 25-50m with convergence assumptive identity_held: area almost exactly nomination main+ell/garage (45x26+39x22ft=189m2), complex length ~23.6m vs combined 25.6m, east-side Route 10 second house S of Brook Rd; rejected fa0d8e7e 192.9m2 40.6m (Burford main+ell cluster, west side). Chosen GERS `e4170f4a-8ded-4583-9e8b-3093b67e304a` v2, score 11.6, dist 28.4 m, area 189.7 m², sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-72.1477515625, 43.3006399125), never the NRHP point (-72.14739330299994, 43.30038519500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks (u at 125.1°) with gable roofs per nomination/photo.
2. Openings/features: bay rhythm, doors/windows per Section 7/photo; unseen elevations follow documented rhythm.
3. Refinement: chimneys, foundation/eave bands, porch/steps/entry surround as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): entry porch formed (cement floor, gabled roof, brackets, rectangular sidelights; was slab on columns); modern exposed rear chimney shrunk from tower-like 0.9 m × 5.2 m box to 0.6 m wide, 4.6 m + cap; ell/garage orientation checked and kept inline along footprint long axis (area convergence exact), north-ell reading remains the identity caveat.

Heights eave 3.3 m / total 6.7 m from storey form, nomination dimensions and photo pitch. Mapillary not used — NPS text/photos sufficient. Gaps/inference flagged in match decision.
6. Fix (stage-6, re-judge HELD 3.40): de-invented entry porch — removed stage-5 gabled roof, brackets and columns (not in evidence) leaving documented small cement floor/steps with low cheek walls; sidelights and shrunk rear chimney kept. Ell/garage north orientation remains unconfirmed (inline along footprint long axis, area convergence exact) — identity-held aspect noted, not resolved by geometry.

## Judge reviews

# Judge review — 85001318 Pike House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Form the small entry porch properly and check ell/garage orientation; rear chimney box reads as a tower in render.
footprintProblem: unsure-match

Long main cape with picture windows flanking central door, ell+garage extension and white siding/light roof match photo.
Garage doors and sidelight entry present; porch is only a slab on two columns.
Modern exposed rear chimney modelled as a tall accent box, oversize in silhouette.
Area convergence with nomination main+ell/garage is exact; 28 m assumptive match still unconfirmed.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify ell/garage north orientation and porch-roof evidence; inline ell and invented-looking gabled/bracketed porch remain unconfirmed.
footprintProblem: unsure-match
Independent re-judge: sidelights and the shrunk exposed rear chimney remove the stage-3 tower-like silhouette, and picture-window/garage rhythm is regular.
The formed porch is better than a slab, but its gabled roof/brackets go beyond the documented small cement porch, so added complexity is not fully evidence-backed.
Mean improves 3.20 -> 3.40, still below pass bar with identity/orientation unresolved.

## Re-judge after stage 6
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Ell/garage inline orientation still unconfirmed vs nomination ell from north elevation; identity/orientation unresolved.
footprintProblem: unsure-match
Independent re-judge: candidate==stage-6 verified; invented stage-5 gabled/bracketed porch correctly removed, leaving documented cement floor/steps with low cheek walls, sidelights and shrunk rear chimney kept.
Picture-window/garage rhythm regular and silhouette simpler than stage 5, no regression vs stage 3 (complexity now evidence-backed). Mean unchanged 3.40->3.40, below pass bar.
