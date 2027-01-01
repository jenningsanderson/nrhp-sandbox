---
nrhp_ref: 1311642
name: Smith, Thomas J. and Amanda N., House
state: utah
county: davis
city: Kaysville
address: 472 N. Main St.
gers_id: 5ad98bef-8c4a-41d9-87d8-cb7a840b02df
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.94723215
lat: 41.043180883333335
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001632
anchor:
  lon: -111.94723215
  lat: 41.043180883333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000678d8bb49efc5bc05b15979988854440f6baa0199ffc5bc0fc2603f6878544406d020ccb9ffc5bc0a86a27ef8885444084b1cfada1fc5bc0cdf055e185854440793afcda9ffc5bc0bd772f52838544409ebd8e939dfc5bc06220be0287854440678d8bb49efc5bc05b15979988854440
  bbox:
  - -111.9473681
  - 41.0430701
  - -111.9471177
  - 41.0432414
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

# 05001632 — Smith, Thomas J. and Amanda N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1901 2-story Victorian Eclectic brick, central-block-projecting-bays, multi-gabled hip+gable roof, red brick running bond, rubble foundation, facade faces SW: 2-story octagonal bay with pyramidal roof + porch with pediment/curved portion/Tuscan columns, hip dormer above; south 2-story bay with hipped roof + half-width hip porch; stringcourses, segmental rowlock hoods, 3 corbelled chimneys, colored leaded transoms. Photos p.1 viewed. Frame rotated -45 deg so local v0 side is the SW facade.

## Match decision

Nearest candidate score 30.2, 9.8 m, 203 m2 diagonal trace converging with SW-facing plan; below 34, identity_held. Chosen GERS 5ad98bef-8c4a-41d9-87d8-cb7a840b02df, score 30.2, dist 9.8 m,
area 203.0 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.94723215, 41.043180883333335), never the NRHP
point [-111.94735915299998, 41.04303321800006]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.6 m, total 9.6 m. Eave 6.6/ridge 9.3 m, chimneys 10.1 m, 2-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001632.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001632.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001632


- Overture 2026-12-16.0 footprint 5ad98bef-8c4a-41d9-87d8-cb7a840b02df (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

broke oversized hip slab into intersecting gable forms, enlarged hip dormer above SW porch with pyramid cap, added pedimented porch roof, slimmer chimneys; octagonal bay kept. Identity below threshold remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 05001632 Smith, Thomas J. and Amanda N., House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity below threshold (30.2) and oversized hip roof slab swallows documented multi-gabled roof and hip dormer above SW porch.
footprintProblem: unsure-match
Fix instructions: Verify SW-facing match; break roof into intersecting gable/hip forms, restore dormer, keep octagonal bay + pedimented porch.
Regression check: Windows dense and regular; no floating features; porch open; silhouette roof-heavy; bay/porch overlaps acceptable.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity below threshold (30.2) and oversized dark hip roof still swallows the multi-gabled form; octagonal bay is largely blank at az35.
footprintProblem: unsure-match
Regression check: porch pediment and dormer present, windows regular; black disc artifact at porch, no floating features.
Justification: Intersecting gables/dormer help, but roof bulk and unproven SW-facing match keep it held.
