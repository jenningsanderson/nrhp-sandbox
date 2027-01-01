---
nrhp_ref: 100002273
name: Ron's Phillips 66 Service Station
state: utah
county: davis
city: Centerville
address: 278 N Main St.
gers_id: 53666102-678d-4ebc-8c2f-f5e3efa6d407
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.87867505000001
lat: 40.92014268333333
eave_height_m: 4.6
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002273
anchor:
  lon: -111.87867505000001
  lat: 40.92014268333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000002fd0ffbc3af85bc0e8548db9c6754440c48fd6bd3af85bc03f4c67ccc9754440119a136a3cf85bc0ab8c90cbc9754440b17ad1683cf85bc04deceb0ac7754440042b3d893ef85bc0d0d03fc1c5754440c3b7b06e3cf85bc019cbf44bc47544402fd0ffbc3af85bc0e8548db9c6754440
  bbox:
  - -111.8788169
  - 40.920053
  - -111.8785851
  - 40.9202209
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 100002273 — Ron's Phillips 66 Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1960 1-story concrete-block Phillips 66, white painted, flat membrane roofs: oblong service-bay box 32x28 ft with 2 original 10-panel garage doors, smaller hexagonal-storefront office with plate glass on wood bulkhead/3-4-glass door/transom, signature triangular upward-tilted 'batwing' canopy 45 ft each side canted to pump island on 3 splayed pipe posts, blank north elevation, rear clerestory. Photos in Text PDF viewed (west elevation, canopy). Trace includes canopy triangle west; modelled as such. Flat roofs flat.

## Match decision

Top candidate score 39.3, 0.7 m, 174 m2; trace shape (box + west canopy triangle) converges with documented plan; accepted. Chosen GERS 53666102-678d-4ebc-8c2f-f5e3efa6d407, score 39.3, dist 0.7 m,
area 174.5 m2, sources ['OpenStreetMap'], name None.
Anchor = footprint ring vertex-mean (-111.87867505000001, 40.92014268333333), never the NRHP
point [-111.87869330699999, 40.92015028800006]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: clapboard wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 4.6 m, total 4.9 m. Service box 4.6 m, office 3.9 m, canopy 3.85 m from photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002273.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002273.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002273


- Overture 2026-12-16.0 footprint 53666102-678d-4ebc-8c2f-f5e3efa6d407 (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

recolored canopy/flat roofs light/white (ROOF baseColorFactor) with dark center stripe (red not in palette), explicit 10-panel garage-door grids, larger office plate glass; flat roofs thin slab + parapet via reworked flat().
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100002273 Ron's Phillips 66 Service Station

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 4/3/4/2/4 = 3.40
Verdict: HELD
Largest discrepancy: Signature batwing canopy and flat roofs are dark charcoal against documented white-painted station with light canopy; garage doors read weakly.
footprintProblem: none
Fix instructions: Recolor canopy/roofs light/white with red stripe accent, make two 10-panel garage doors explicit, keep splayed posts and pumps.
Regression check: Openings sparse but regular; canopy posts grounded; flat roofs correct; silhouette batwing correct; office glazing weak, no solid porch.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: 10-panel garage doors remain weakly legible and canopy posts/pumps read boxy/detached at some azimuths.
footprintProblem: none
Regression check: white/light canopy and flat roofs corrected, office plate glass enlarged, flat roofs flat behind parapet; canopy stripe reads as dark bar.
Justification: Signature batwing canopy, hexagonal office, service box and white palette are now correct in massing/materials; door legibility is the remaining weakness but no category is below 3.
