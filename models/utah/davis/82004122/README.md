---
nrhp_ref: 82004122
name: Layton, George W., House
state: utah
county: davis
city: Layton
address: W. Gentile St.
gers_id: 12fc7e90-a020-48b7-b73c-65762d67d44d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -112.01461984999999
lat: 41.05990163333333
eave_height_m: 6.5
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004122
anchor:
  lon: -112.01461984999999
  lat: 41.05990163333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000a6245b2ec005cc01fc429ceac874440071feffaf1005cc025c918c4ac87444049e06af8f1005cc0f750ecb2a98744404a4563edef005cc04a4f47b6a987444014a5ceedef005cc01422e010aa8744404b23c1afec005cc0bb1e9617aa8744400a6245b2ec005cc01fc429ceac874440
  bbox:
  - -112.0147693
  - 41.0598663
  - -112.0144462
  - 41.0599611
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004122 — Layton, George W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

2-story red brick stone foundation, 2 gable sections intersect at right angles capped by pyramid roof at intersection, large chimney from pyramid + smaller corbelled chimney east gable end; elaborate porch facade: 2-story over entrance small gable projecting from pyramid, beveled gable-end half, porch spans other half, single gable dormer above porch; 1-story shed-roof brick rear extension with small porches, rear gable dormer; balanced windows, keyhole 2nd-floor + large 1st beveled-gable window jig-sawn/circular relieving arch yellow brick, red/yellow bands, stickwork gables, sunburst pediment, lathe-turned posts/brackets/spindle balustrades intact. Photos p.1 viewed (porch facade + intersecting gables). Long trace: house west/center + rear shed extension east lower.

## Match decision

Top candidate score 37.7, 2.3 m, 260 m2 long E-W trace; accepted, documented house modelled in western portion with rear extension east. Chosen GERS 12fc7e90-a020-48b7-b73c-65762d67d44d, score 37.7, dist 2.3 m,
area 260.4 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-112.01461984999999, 41.05990163333333), never the NRHP
point [-112.01472126199997, 41.05984564600004]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: brick wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 6.5 m, total 10.4 m. Eave 6.5/gable 9.5 m, intersection pyramid 10.4 m, chimney 11.3 m, photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004122.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004122.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004122


- Overture 2026-12-16.0 footprint 12fc7e90-a020-48b7-b73c-65762d67d44d (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

enlarged two-story porch/balcony with spindle rails both levels and balcony turned posts; stickwork gable panel, sunburst disc, keyhole window; rear shed extension shrunk and pitched; chimney slimmer.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 82004122 Layton, George W., House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Two-story porch/balcony, stickwork gables, sunburst pediment and keyhole window are missing/weak; rear shed extension is a huge flat-roof block.
footprintProblem: none
Fix instructions: Restore intersecting gables with pyramid cap, elaborate porch with balcony/turned posts/spindles, stickwork and keyhole window; pitch/shrink rear shed extension.
Regression check: Windows regular; chimneys grounded; porch too small, rear flat roof regression; silhouette gables weak; extension overlaps house.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: intersecting-gable/pyramid-cap form, stickwork, sunburst and keyhole window remain weak; rear shed extension is still a large block.
footprintProblem: none
Regression check: two-story porch/balcony with spindle rails now present, rear extension pitched/shrunk, windows regular, no floating features.
Justification: Porch/balcony restoration is real, but signature gable ornament and rear mass still below pass quality.
