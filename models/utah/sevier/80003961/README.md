---
nrhp_ref: 80003961
name: Wall, Joseph, Gristmill
state: utah
county: sevier
city: Glenwood
address: 355 S. 250 East
gers_id: 3718e0b7-ddb9-4bdf-b30f-04d46cb62484
overture_version: 5
status: held
lon: -111.98556099999999
lat: 38.758302549999996
eave_height_m: 6.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003961
anchor:
  lon: -111.98556099999999
  lat: 38.758302549999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c2d3f7015ff5bc0c9a18f430e61434050340f6011ff5bc00a911d650e614340096ea46c11ff5bc050d54ede11614340f566d47c15ff5bc03e6a5db4116143403c2d3f7015ff5bc0c9a18f430e614340
  bbox:
  - -111.9856865
  - 38.7582478
  - -111.9854355
  - 38.7583578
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

# 80003961 — Wall, Joseph, Gristmill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Fieldstone gristmill in two stages: west older 1.5-story gable-roofed mill (adobe west gable, rough ashlar quoins, massive wood lintels), east c.1900 2.5-story addition perpendicular in plan with Mansard roof, regular coursed fieldstone. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint, score 90, 251.2m2 21.8x12.2m; two-stage E-W massing fits trace. Strong match.
Anchor = footprint ring vertex-mean (-111.98556099999999, 38.758302549999996), never the NRHP point [-111.98546568599994, 38.758282948000044].
Footprint 251.2 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stone palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.0 m. Eave 6.8m east addition, Mansard top 9.0; west ridge 6.6 from photos; Overture ML 4.7 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): Mansard rebuilt with steep lower slope and clear break to shallow upper slope; small square windows with massive wood lintels, large south mill openings, adobe west gable, west ridge lowered; floating upper west windows removed. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 3/2/2/3/4 = 2.80 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003961 Wall, Joseph, Gristmill

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: The east c.1900 addition's Mansard roof is flattened into a shallow hip with a flat cap, losing the steep Mansard break that distinguishes it from the older west gabled mill; openings are sparse triangular slits with none of the massive wood lintels or large mill doorways.
footprintProblem: none

## Fix instructions
1. Steepen the Mansard lower slope with a clear break to the shallow upper slope, perpendicular in plan to the west block.
2. Add documented openings at correct scale: small square windows with massive wood lintels, large ground-floor mill openings on the south elevation.
3. Differentiate fieldstone stages: rough irregular stone + adobe west gable + ashlar quoins (west) vs regular coursed fieldstone (east); flat tan walls erase this.
4. Lower the west 1.5-story ridge relative to the east 2.5-story block per photos.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: East addition's Mansard break still does not read—both blocks present as dark gabled/hipped roofs—and openings remain sparse small slits without massive wood lintels or large mill doorways at photo scale.
footprintProblem: none
Regression check: Floating west windows removed and volumes cleaner than stage 3; regression: none material, but added panelization does not restore lintel/door detail. Detail: adobe west gable not clearly differentiated.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
