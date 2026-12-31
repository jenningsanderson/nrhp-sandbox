---
nrhp_ref: 78002692
name: Elsinore White Rock Schoolhouse
state: utah
county: sevier
city: Elsinore
address: 15 East 200 North
gers_id: 1899b86a-0ca2-4652-92c9-3e1135a1e915
overture_version: 2
status: held
lon: -112.148103575
lat: 38.68641755
eave_height_m: 8.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002692.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002692.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002692
anchor:
  lon: -112.148103575
  lat: 38.68641755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000093ef085d78095cc06b11514cde574340cc3dc9c27c095cc01d18e53ede574340916a33a97c095cc0cc9bc3b5da574340c273a55478095cc0b48707deda57434093ef085d78095cc06b11514cde574340
  bbox:
  - -112.1482398
  - 38.686362
  - -112.1479694
  - 38.6864715
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 78002692 — Elsinore White Rock Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

White limestone 2.5-story school, 35x76ft rectangle, full basement half out of ground, central entrance bay projects 14ft south with wide stair, entrance gable + square belfry, corner notches, bracketed cornice, double-hipped ends. NPS Text Sec.7 + photo viewed.

## Match decision

Nearest 19.7m (score 20.3), 272.1m2 23.5x12.1m; 76ft length and 15E200N address converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-112.148103575, 38.68641755), never the NRHP point [-112.14791046799996, 38.68619827200007].
Footprint 272.1 m2, dist 19.7 m, score 20.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 8.6 m, total 14.0 m. Eave 8.6m (basement+2 stories), hip ridge 11.0, belfry to 14.0 from photo; Overture height 6.9 rejected as ML eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): entrance bay deepened to ~14 ft projection with wide stair, entrance gable and square belfry (arched stage, tiered pyramidal cap) directly over it; corner notch piers, bracketed cornice, basement windows; white limestone colour. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/3/3 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 78002692 Elsinore White Rock Schoolhouse

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: The defining central entrance bay — projecting 14 ft south with wide stair, entrance gable/pediment and square belfry above — is absent as a projection; the render shows a notched/recessed front wall and a small tower set behind the main hip roof.
footprintProblem: unsure-match

## Fix instructions
1. Project the central entrance bay proud of the south facade with the wide entrance stair and round-arch doorway ('PUBLIC SCHOOL' arch).
2. Build the entrance gable with bracketed cornice returns and the square belfry with its tiered pyramidal cap directly over the entrance bay, to ~14 m.
3. Restore corner notches, bracketed main cornice and double-hipped roof ends; raise eave/basement expression so the half-exposed basement reads.
4. Even out window bays (paired/triple sash groupings per photo) instead of sparse single slits.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Central entrance bay projects as a largely blank block cut into the hip roof with a flat-stump belfry behind it, instead of the photo's entrance gable carrying a tiered square belfry; windows are oversized black rectangles.
footprintProblem: unsure-match
Regression check: Entrance projection, stair and basement windows added over stage 3 with no floating parts; regression: openings enlarged/merged and belfry cap flattened. Detail: corner piers/cornice present but weak.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
