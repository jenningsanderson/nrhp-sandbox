---
nrhp_ref: 1573018
name: First National Bank of Layton
state: utah
county: davis
city: Layton
address: 50 W. Gentile St.
gers_id: 37486a35-0d33-4b0e-ab89-788dd3d48f1d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.96679802000001
lat: 41.06036788
eave_height_m: 5.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000232.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000232.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000232
anchor:
  lon: -111.96679802000001
  lat: 41.06036788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ed48f59ddffd5bc0b1602c1dbd8744405d3d8276e2fd5bc0b1602c1dbd8744405d3d8276e2fd5bc00186e5cfb78744402fb484c6ddfd5bc055562eafb78744402fb484c6ddfd5bc0bf34fbf2b8874440ed48f59ddffd5bc0b1602c1dbd874440
  bbox:
  - -111.9669472
  - 41.0602931
  - -111.9666611
  - 41.0604588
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

# 06000232 — First National Bank of Layton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1905/1906-07/1915/1945 1-part commercial block, brick masonry, flat built-up roof, high brick parapet with dogtooth course, long south elevation on Gentile, angled east elevation following Main St with corbelled geometric brick, flush south entrance with classical cast-concrete surround/'First National Bank' panel/date block, south bays divided by brick pilasters with large plate-glass segmental-arch windows, tan paint, west/north mostly blank with glass-block NW. Photos p.1 viewed (south/east). Flat roof modelled flat with parapet.

## Match decision

Nearest candidate score 24.8, 15.2 m, 368 m2 wedge trace at Gentile/Main corner converging with angled east wall; named 'First Community Bank' candidate rejected as modern name-similarity trap. Below 34, identity_held. Chosen GERS 37486a35-0d33-4b0e-ab89-788dd3d48f1d, score 24.8, dist 15.2 m,
area 368.4 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.96679802000001, 41.06036788), never the NRHP
point [-111.96665163999995, 41.060529032000034]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 5.4 m, total 5.9 m. Parapet 5.4 m from photo vs 24 m south elevation; flat roof.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000232.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000232.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000232


- Overture 2026-12-16.0 footprint 37486a35-0d33-4b0e-ab89-788dd3d48f1d (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

flat roof now thin slab inset behind raised parapet with trim cap (no overhanging lid); added dogtooth bracket course, cornice band, classical entrance surround pilasters + name/date panel; angled east wing light flat cap. Wedge-trace identity remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 06000232 First National Bank of Layton

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Flat roof modelled as overhanging dark lid; documented high brick parapet, dogtooth course, cornice and classical entrance surround/panel are missing.
footprintProblem: unsure-match
Fix instructions: Verify wedge-trace identity; inset flat roof behind raised parapet, add dogtooth/cornice band, pilasters and entrance surround with panel.
Regression check: Arched windows regular; flat roof present but parapet missing (regression); no floating features; silhouette lid-like; no solid porch.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: wedge-trace identity unproven (24.8); classical entrance surround/name panel and dogtooth course remain weak at render scale.
footprintProblem: unsure-match
Regression check: flat roof now inset behind parapet (not an overhanging lid), arched bays regular, no floating features.
Justification: Parapet/cornice fix addresses the prior lid defect, but tan flat walls and unproven identity keep it below bar.
