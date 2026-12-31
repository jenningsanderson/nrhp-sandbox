---
nrhp_ref: 00001591
name: Bullion Plaza School
state: arizona
county: gila
city: Miami
address: 1000 Plaza Ave.
gers_id: 9e1adce4-2d6e-4cb8-99a8-b2b4f2bd575a
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: exact-name 145.8m from offset point'
lon: -110.87952654
lat: 33.3940029
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001591
sculpt: sculpt.py
anchor:
  lon: -110.87952654
  lat: 33.3940029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000f11879b44cb85bc076f63a4e76b240408398953751b85bc0524e6a1e76b24040dc6dcd0c51b85bc09add49fa6ab24040808e45894cb85bc05245f12a6bb24040f1ea66904cb85bc07b1a8b016db24040d333187e4bb85bc00ad5720c6db24040cd1720764bb85bc034d021156bb2404046b3b27d48b85bc06992b30b61b240405325259845b85bc080e2b66c63b24040bdb89e3248b85bc040ee6cd96bb24040520548d947b85bc0fe2cf1db6bb240401144ccdb47b85bc09fdc007d6cb240407c9bfeec47b85bc00a1d2a7c6cb2404094f4d5fa47b85bc0c1d4850e70b24040a0feb3e647b85bc056945c0f70b2404094ddcce847b85bc07fcb52a170b24040a05ad82e48b85bc0c08cce9e70b24040adc9ae0f46b85bc08c2c996379b24040049376fe48b85bc0f61ed37f7bb240407a30ce844bb85bc0613cde3f71b2404009d4ac7d4bb85bc07a28c0666fb240405626a1994cb85bc0c1ee2a5a6fb24040f11879b44cb85bc076f63a4e76b24040
  bbox:
  - -110.8799571
  - 33.3935866
  - -110.8792477
  - 33.3943939
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: exact-name 145.8m from offset
    point'
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001591 — Bullion Plaza School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1923 Neo-Classical Revival reinforced-concrete school, central block higher parapet projecting with monumental Ionic portico/pediment and broad steps, lower wings, cornices, raised panels and circular emblems between bays, divided-light windows five per bay, flat/asphalt roof behind parapet. Photos viewed.

## Match decision

Chosen GERS `9e1adce4-2d6e-4cb8-99a8-b2b4f2bd575a` v2, score 25.0, dist 145.8 m,
area 2639.7 m², name Bullion Plaza School, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Exact-name candidate 145.8m from offset NRHP point, area 2639.7m2; name convergence decisive, point evidently misplaced.
Anchor = footprint ring vertex-mean (-110.87952654, 33.3940029), never the NRHP point [-110.87996747899996, 33.39564028600006].
Identity flag: identity_held: name match, point offset.

## Model / stages / palette / heights

1. Massing: footprint-rooted 70×45 m block on footprint axes (u at 116.5°, front at +v), flat roof.
2. Openings/features: 2 floor(s), 13 front bays, 5 side bays, rect openings per Section 7/photos.
3. Refinement: portico, band, steps as documented; lettering not modelled.

Heights eave 8.0 m / total 9.2 m from nomination form and photo proportion.
Palette wall [0.85, 0.8, 0.7, 1], roof [0.5, 0.48, 0.45, 1], texture concrete. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Higher projecting central block with lower wings replaces uniform slab; monumental Ionic portico scaled up (6 columns, entablature, pediment gable, broad 14 m steps); raised panels and circular emblems between front bays; front windows grouped five-per-bay divided lights. Regression: no dormers/chimneys/signage added; side bays simplified.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 00001591 Bullion Plaza School

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: Uniform 70x45 m flat slab erases higher projecting central block and lower wings; Ionic portico/pediment is token-sized against the facade and broad steps/circular emblems/raised panels are missing.
footprintProblem: complex

## Critique
- Massing/roof 2/5, openings/bays 3/5, features 2/5, materials/color 4/5, footprint fit 3/5.
- Uniform 70x45 m flat slab erases higher projecting central block and lower wings; Ionic portico/pediment is token-sized against the facade and broad steps/circular emblems/raised panels are missing.

## Regression / detail check
13-bay rhythm is regular but windows are generic single lights, not five-per-bay divided lights; no invented dormers/chimneys/signage. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Central block, lower wings and scaled Ionic portico now exist, but the flat roofs behind parapets read as stacked sloped slabs and the portico/panels/emblems remain weak against the very large complex footprint.
footprintProblem: complex
Regression: uniform slab removed and five-per-bay grouping added; no dormers/chimneys/signage invented.
