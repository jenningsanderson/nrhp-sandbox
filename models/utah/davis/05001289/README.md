---
nrhp_ref: 05001289
name: Ford, Joseph N. and Algie, House
state: utah
county: davis
city: Centerville
address: 1394 N. Main St.
gers_id: 8cefdd12-91a0-44e8-8323-6077a27ab5be
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.878389375
lat: 40.9364828
eave_height_m: 3.3
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001289.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001289.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001289
anchor:
  lon: -111.878389375
  lat: 40.9364828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef5c73a238f85bc03b79477cdd7744409d95fe6f36f85bc0293c6876dd774440a9b6e56d36f85bc0ffcaefd9df774440301eef9f38f85bc01008cfdfdf774440ef5c73a238f85bc03b79477cdd774440
  bbox:
  - -111.8784567
  - 40.936446
  - -111.8783221
  - 40.9365196
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001289 — Ford, Joseph N. and Algie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1909 1.5-story Arts & Crafts/Craftsman bungalow facing west, modified rectangular plan, stone foundation, brick 1st floor, half-timber+roughcast stucco gable/dormers, combination hip/gable roof with gable end spanning front width above full-width front porch, dormers N/S, exposed notched rafters, square Craftsman porch columns on stone foundation paired at corners/entry, half-timbered front gable with 3 windows, door with sidelights shifted south, projecting + central chimneys north. Photos p.1 viewed (west front).

## Match decision

Top candidate (47 m2 fragment north) rejected as too small/fragment; 2nd candidate 91 m2, score 35.2, 4.8 m, 11.3x8.1 m depth>width converges with west-facing bungalow set back from Main. Trace appears split, so identity_held; modelled within chosen trace. Chosen GERS 8cefdd12-91a0-44e8-8323-6077a27ab5be, score 35.2, dist 4.8 m,
area 90.8 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.878389375, 40.9364828), never the NRHP
point [-111.87836495399995, 40.93656226200005]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.3 m, total 6.0 m. Eave 3.3/ridge 5.9 m from 1.5-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001289.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001289.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001289


- Overture 2026-12-16.0 footprint 8cefdd12-91a0-44e8-8323-6077a27ab5be (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

added half-timber/roughcast front gable (cream panel, dark timber strips) with full-scale 3-window group, dormer roughcast trim, paired porch corner columns; chimneys scaled down. Split-trace identity remains held — could not fix in sculpt.py.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 05001289 Ford, Joseph N. and Algie, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held on split trace; half-timbered front gable reads as solid red brick with weak 3-window group, and chimneys are oversized.
footprintProblem: unsure-match
Fix instructions: Confirm split-trace identity; add half-timber/roughcast contrast to front gable and dormers, scale chimneys down, keep paired square porch columns.
Regression check: Window rhythm broadly regular; no floating features; porch open; silhouette chimney-heavy; no overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: split-trace identity unproven; half-timbered front gable is present but the 3-window group reads as one dark block and chimneys remain oversized.
footprintProblem: unsure-match
Regression check: paired porch columns present, windows regular, no floating features; gable panel contrast improved.
Justification: Cream roughcast/timber gable is a real improvement over solid brick, but cache does not prove the split trace, so identity-held remains.
