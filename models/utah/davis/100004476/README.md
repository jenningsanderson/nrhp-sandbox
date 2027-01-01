---
nrhp_ref: 100004476
name: Kaysville City Hall
state: utah
county: davis
city: Kaysville
address: 44 N. Main St.
gers_id: 84702f89-0185-48d0-ab18-07145f9c2a3b
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.93815495000001
lat: 41.035658225
eave_height_m: 4.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004476
anchor:
  lon: -111.93815495000001
  lat: 41.035658225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043e7357609fc5bc02abc15d396844440a114addc0bfc5bc0bf7becd3968444400cb1fa230cfc5bc0071104238a844440ae275f7509fc5bc0c52176018a84444043e7357609fc5bc02abc15d396844440
  bbox:
  - -111.938241
  - 41.0354616
  - -111.9380773
  - 41.0358529
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004476 — Kaysville City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1941-43 1-story PWA Moderne/Stripped Classical city hall, central block with lower wings, polychrome fieldstone random-rubble veneer, raised concrete foundation, low-pitched truncated hipped roofs, symmetrical west facade: projecting center with 5 tall narrow windows, 2 flanking entrances with terra-cotta surrounds/glazed doors, concrete stairs with stone parapets, wings with 3 windows each; north 2, south 4, east rear 11 windows + 3 doors. Model/rendering/construction photos in Text PDF viewed.

## Match decision

Top candidate score 103.6, 0.0 m, 560 m2, 13.7x43.3 m N-S trace; accepted. Chosen GERS 84702f89-0185-48d0-ab18-07145f9c2a3b, score 103.6, dist 0.0 m,
area 560.5 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Kaysville LeConte Stewart Gallery Of Art.
Anchor = footprint ring vertex-mean (-111.93815495000001, 41.035658225), never the NRHP
point [-111.93816199999998, 41.03566100000006]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 4.3 m, total 6.4 m. Center eave 4.3/ridge 6.3 m, wings lower, from photos/model.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004476.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004476.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004476


- Overture 2026-12-16.0 footprint 84702f89-0185-48d0-ab18-07145f9c2a3b (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

five tall narrow center windows full scale, terra-cotta entrance surrounds at both doors, stone coursing bands for polychrome variation, lower roof pitch/contrast and warmer stone palette.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100004476 Kaysville City Hall

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: West facade center five tall narrow windows read as three, and polychrome fieldstone is flat taupe under over-prominent brown hip roofs.
footprintProblem: none
Fix instructions: Restore five-window center group and two terra-cotta entrance surrounds/stairs; add stone color variation, lower roof contrast/pitch.
Regression check: Windows regular; no floating features; roofs low hip not flat; silhouette long/low correct; entrances not solid porches.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: polychrome fieldstone still reads flat taupe-brown and hip roofs remain prominent over the 1-story wings.
footprintProblem: none
Regression check: five tall narrow center windows now full scale, both entrances present, wing windows regular, no floating features.
Justification: Symmetrical west facade, central block/lower wings and five-window group now match evidence; materials/features are adequate, not strong.
