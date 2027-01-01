---
nrhp_ref: 1835071
name: Mills--Hancock House
state: utah
county: davis
city: Centerville
address: 571 S. 400 West
gers_id: d5943b8c-0392-4c3e-a9a9-8d3526bddb44
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.881796775
lat: 40.9184219
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000077
anchor:
  lon: -111.881796775
  lat: 40.9184219
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3fd367a6bf85bc02773e26190754440a79d503e73f85bc081762c5b9075444012de793d73f85bc0f9fab5508d75444064def4786bf85bc0a0f76b578d754440c3fd367a6bf85bc02773e26190754440
  bbox:
  - -111.8820339
  - 40.9183751
  - -111.8815596
  - 40.9184687
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000077 — Mills--Hancock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1897 1.5-story Victorian Eclectic/Eastlake cross-wing red brick facing west, stone foundation, projecting gable NW + hipped center, west angled projecting wing with fish-scale shingle gable, Victorian porch (hipped roof + small entrance gable, lathe-turned posts, brackets/spindles), two west doors with transoms, south projecting box bay with triple windows, 1992 rear 1-story addition with 4 dormers, newer north chimney. Photos p.1 viewed (west front). Long merged trace: documented house modelled at west end + lower rear addition east; eastern tail not filled.

## Match decision

Top candidate score 35.9, 4.1 m but 409 m2 / 39.9x10.3 m merged trace far longer than house; house+rear addition modelled in western portion, identity_held for merged-trace ambiguity. Chosen GERS d5943b8c-0392-4c3e-a9a9-8d3526bddb44, score 35.9, dist 4.1 m,
area 409.1 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.881796775, 40.9184219), never the NRHP
point [-111.88192380199996, 40.91833838500003]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6/ridge 7.4 m, 1.5-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000077.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000077.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000077


- Overture 2026-12-16.0 footprint d5943b8c-0392-4c3e-a9a9-8d3526bddb44 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

rebalanced merged trace: historic west cross-wing house enlarged (taller eave/ridge, projecting cross gable, fish-scale gable panel + disc opening, upper windows), Victorian porch enlarged with spindle rail; rear dormer addition shrunk/lowered and eastern tail left empty.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 07000077 Mills--Hancock House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Historic west cross-wing house, fish-scale gable and Victorian porch are illegible; long rear dormer addition dominates the merged trace as a bar.
footprintProblem: merged
Fix instructions: Rebalance masses: enlarge/clarify west historic house and porch, shrink rear addition, do not fill eastern tail; resolve merged-trace identity.
Regression check: Windows regular on addition, sparse on house; no floating features; porch too small to read (not solid); silhouette addition-dominated; overlaps at junction.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: merged 39.9 m trace: rear dormer addition still reads as a long bar competing with the historic west cross-wing house.
footprintProblem: merged
Regression check: west porch/fish-scale gable disc now legible, windows regular, eastern tail left empty, no floating features.
Justification: Rebalancing improved the west house, but merged-trace identity ambiguity and addition dominance remain; identity-held stays.
