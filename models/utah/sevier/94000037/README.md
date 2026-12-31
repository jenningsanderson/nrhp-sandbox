---
nrhp_ref: 94000037
name: Peterson--Burr House
state: utah
county: sevier
city: Salina
address: 190 W. Main
gers_id: 866f0f87-e52a-45e2-8ff1-a50d4f8ee036
overture_version: 1
status: held
lon: -111.862743475
lat: 38.9578317
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000037
anchor:
  lon: -111.862743475
  lat: 38.9578317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e9fb5f6438f75bc0eecb3e34987a4340fc2a0a0536f75bc03592a927987a4340614f3bfc35f75bc086c613419c7a43401980fc5b38f75bc03f00a94d9c7a4340e9fb5f6438f75bc0eecb3e34987a4340
  bbox:
  - -111.8628169
  - 38.9577684
  - -111.86267
  - 38.957895
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 94000037 — Peterson--Burr House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Queen Anne-Eastlake central-block-with-projecting-bays house (c.1900): two-story frame on plastered stone foundation, double-tiered veranda wrapping northwest corner with lathe-turned columns/bargeboards, smaller west side porch, central pyramidal roof, gable over front (south) bay, segmental hip west bay, hip east bay, conical veranda tower roof, segmented conical cupola, 1/1 sash with leaded transoms. NPS Text Sec.7 + Photos viewed.

## Match decision

Score 38.2 with margin, 1.8m, 173.4m2 12.7x14.0m at 190W Main corner. Strong match.
Anchor = footprint ring vertex-mean (-111.862743475, 38.9578317), never the NRHP point [-111.86265559499998, 38.957772490000025].
Footprint 173.4 m2, dist 1.8 m, score 38.2, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.4 m, total 11.0 m. Eave 6.4m two-story, pyramidal ridge/cupola to 11.0 from photos; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): double-tiered veranda rebuilt wrapping northwest corner (L decks both tiers, columns, balcony rails front/west), conical tower roof enlarged, west segmental-hip bay added, cupola retained, floating chimney deleted, base slab shrunk to foundation, white clapboard. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 2/3/2/2/4 = 2.60 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 94000037 Peterson--Burr House

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 2/3/2/2/4 = 2.60
Verdict: HELD
Largest discrepancy: The double-tiered veranda wrapping the northwest corner with lathe-turned columns, conical veranda tower roof, gabled front bay and segmented conical cupola are largely missing: model is a tan block under a plain pyramidal roof with a small central cone, a floating chimney, and an oversized base slab.
footprintProblem: none

## Fix instructions
1. Build the two-tier wraparound veranda (columns, balcony railing, bargeboards) and conical tower roof at the corner; smaller west side porch.
2. Central pyramidal roof with segmented conical cupola at correct scale; gable over front (south) bay, segmental-hip west bay, hip east bay as projecting bays.
3. White frame/clapboard material, 1/1 sash with leaded transoms, plastered stone foundation; remove floating chimney and shrink base slab to foundation.
4. Regularize window rhythm on both floors per photos 1 and 3.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Double-tiered veranda wrapping the northwest corner and conical veranda tower are barely legible; model reads as a white block under a pyramidal roof with an oversized central cone/cupola and tall black windows.
footprintProblem: none
Regression check: Floating chimney deleted, base slab shrunk and white clapboard restored over stage 3; regression: cupola cone over-scaled and veranda columns/rails lost at render scale. Detail: bays present but weak.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
