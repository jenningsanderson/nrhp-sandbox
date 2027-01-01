---
nrhp_ref: 78002655
name: Adams, Joseph, House
state: utah
county: davis
city: Layton
address: 300 N. Adamswood Rd.
gers_id: f679bbbd-2887-4992-8b8e-6cc9a507b10c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.94608905
lat: 41.065173325
eave_height_m: 6.5
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002655
anchor:
  lon: -111.94608905
  lat: 41.065173325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000065f95f538cfc5bc0074147ab5a8844405ed4939e8efc5bc0a9e221e758884440ed94b31c8dfc5bc099130f8354884440dd77b1d58afc5bc05dad6e505688444065f95f538cfc5bc0074147ab5a884440
  bbox:
  - -111.9462048
  - 41.0650791
  - -111.9459738
  - 41.065267
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002655 — Adams, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1889-90 2-story brick T-form Queen Anne + 1-story shed addition; front facade 1st-floor double 2/2 windows in gable-end brick arch with tracery infill, 2nd-floor/dormer windows with raised brick corbelling; porch projects past front on 6 turned posts with bell/spindle fretwork, porch roof broken by projecting gable over steps with turned finial. Outbuildings not modelled. Photos viewed (front west-to-east; p.1 is wash house). Frame rotated -30 deg to diagonal trace, facade local west.

## Match decision

Top candidate (66 m2 NE) rejected as outbuilding-scale; 2nd candidate 219 m2, score 17.5, 22.5 m diagonal trace west converging with 2-story T house size/orientation. Identity_held. Chosen GERS f679bbbd-2887-4992-8b8e-6cc9a507b10c, score 17.5, dist 22.5 m,
area 218.9 m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.94608905, 41.065173325), never the NRHP
point [-111.94577143699996, 41.06511618600007]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.5 m, total 9.4 m. Eave 6.5/ridge 9.4 m, 2-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002655.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002655.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002655


- Overture 2026-12-16.0 footprint f679bbbd-2887-4992-8b8e-6cc9a507b10c (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

broke roof into lower T-gables, enlarged dormer, added projecting porch gable over steps with grounded turned finial, fretwork rails and turned posts. Diagonal-trace identity remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 78002655 Adams, Joseph, House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held (17.5, 22.5 m diagonal trace) and hip roof slab flattens Queen Anne T-form; porch fretwork/finial weak.
footprintProblem: unsure-match
Fix instructions: Verify diagonal trace identity; break roof into T gables, restore projecting porch gable, turned posts/fretwork and finial.
Regression check: Windows dense regular; no floating features; porch open; silhouette roof-heavy; no overlaps.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: diagonal-trace identity held (17.5, 22.5 m) and hip roof slab still flattens the Queen Anne T-form.
footprintProblem: unsure-match
Regression check: projecting porch gable/finial and fretwork rails present, windows regular, no floating features.
Justification: Porch detail improved; roof form and identity remain the blockers.
