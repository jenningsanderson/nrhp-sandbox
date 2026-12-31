---
nrhp_ref: 76001836
name: Redmond Town Hall
state: utah
county: sevier
city: Redmond
address: 18 W. Main St.
gers_id: 3db5cfdd-1110-40de-b861-9fb4cca65d2d
overture_version: 2
status: held
lon: -111.864824575
lat: 39.00620275
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001836.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001836.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001836
anchor:
  lon: -111.864824575
  lat: 39.00620275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007e5d3c725af75bc0e7204322c88043403872930758f75bc02e15c039c8804340df85522058f75bc049449d5ece8043405b11908a5af75bc002502047ce8043407e5d3c725af75bc0e7204322c8804340
  bbox:
  - -111.8649012
  - 39.0061076
  - -111.8647479
  - 39.0062979
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 76001836 — Redmond Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Adobe 1881 one-room 24x36ft one-story gabled block adjoining south two-story 1890s light limestone ashlar town hall; regular segmental-arch 2/2 windows both floors, hipped roof, lowered belfry on E-W ridge, corbeled brick chimneys, boxed cornice; adobe stucco scored as stone, east doors flanking window, north chimney. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 14.5m (score 25.5), 264.5m2 13.3x21.0m N-S rectangle north-west of NRHP point on Main St; combined adobe+rock length and Main St address converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.864824575, 39.00620275), never the NRHP point [-111.86462827199995, 39.00605740900005].
Footprint 264.5 m2, dist 14.5 m, score 25.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.4 m, total 10.2 m. Eave 6.4m two-story rock block, hip ridge 8.2, belfry to 10.2 from photo proportion; Overture ML height 5.0 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): square belfry tower rebuilt on the ridge (seated base, arched open stage, pyramidal cap to 10.6 m); segmental-arch windows regularized/widened; adobe block in cream stucco vs ashlar hall; chimneys seated through roof slopes. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/3/2/3/3 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 76001836 Redmond Town Hall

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
Largest discrepancy: The lowered belfry is reduced to a flat stump/cap on the hip roof; photo 3 shows a distinct square belfry tower with pyramidal cap rising well above the ridge at the front of the two-story limestone block.
footprintProblem: unsure-match

## Fix instructions
1. Rebuild the belfry as a square tower (louvered/open upper stage) with a steep pyramidal cap, seated on the E-W ridge toward the front gable end, total height ~10.2 m.
2. Regularize the segmental-arch 2/2 windows: equal size, aligned heads/sills, three bays per floor on the long elevations; current openings read as tall triangular slits.
3. Differentiate the 1881 one-story adobe block (scored stucco, east doors flanking a window, north chimney) from the ashlar town-hall block in color/texture; both currently read as one tan mass.
4. Verify the assumptive 14.5 m match against the 24x36 ft adobe + town-hall combined length before raising footprint fit.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Windows merge into oversized double-height black slits and the belfry cap is squat/wide with a bulky base, versus the photo's discrete segmental-arch sash per floor and tall square belfry; adobe block roof reads hipped rather than gabled.
footprintProblem: unsure-match
Regression check: Belfry and chimneys improved over stage 3 and seated; regression: panelized openings became larger/merged and less regular than stage 3, though bay rhythm is retained. Detail: belfry is a tower (not spire/statue), chimneys present.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
