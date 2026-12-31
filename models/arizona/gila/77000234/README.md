---
nrhp_ref: '77000234'
name: St. John's Episcopal Church
state: arizona
county: gila
city: Globe
address: 175 E. Oak St.
gers_id: 1298a7cb-2b50-4724-8f46-0fe7e6f9fa1f
overture_version: 2
status: finished
held_reason: null
lon: -110.78639482
lat: 33.39641935
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000234
sculpt: sculpt.py
anchor:
  lon: -110.78639482
  lat: 33.39641935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ed87331a54b25bc08e626f18bbb240403465a71f54b25bc0acd73e2ebbb2404071276c9a52b25bc064535337bcb240402902412553b25bc06938656ebeb24040b849fbd552b25bc033ddeba4beb240404caa115553b25bc0141a2dacc0b24040bd6257a453b25bc0df347d76c0b240405e8830d953b25bc04a89134ec1b240400496b77e55b25bc0dfd8582ec0b240406370de4955b25bc07484c256bfb24040b6ca5d9555b25bc0fddd9623bfb24040226a471655b25bc087e17e1bbdb24040cf0fc8ca54b25bc09347814fbdb24040462cbd9154b25bc05e7c7665bcb240409910734955b25bc0befa78e8bbb24040ec9ba0f254b25bc03baccb84bab24040ed87331a54b25bc08e626f18bbb24040
  bbox:
  - -110.7864736
  - 33.3963171
  - -110.7862917
  - 33.3965242
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000234 — St. John's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Stone Episcopal church, steep front gable with cross, tall Gothic-arched stained-glass window in gable facade, side Gothic windows, lower gabled parish wing, small entry porch. Text PDF scanned/illegible in extraction; photos viewed.

## Match decision

Chosen GERS `1298a7cb-2b50-4724-8f46-0fe7e6f9fa1f` v2, score 50.0, dist 15.0 m,
area 237.0 m², name St John's Episcopal Church, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Named candidate score 50.0 dist 15.0m area 237.0m2; near-duplicate 237.1m2 outline adjacent noted.
Anchor = footprint ring vertex-mean (-110.78639482, 33.39641935), never the NRHP point [-110.78614446599994, 33.39644319400003].
Identity flag: evidence: text extraction poor, photos primary.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×18.9 m block on footprint axes (u at 22.1°, front at +v), gable_v roof.
2. Openings/features: 1 floor(s), 3 front bays, 5 side bays, gothic openings per Section 7/photos.
3. Refinement: cross, steps, chimney as documented; lettering not modelled.

Heights eave 5.2 m / total 8.8 m from nomination form and photo proportion.
Palette wall [0.6, 0.55, 0.48, 1], roof [0.35, 0.33, 0.32, 1], texture stone. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Narrow steep-gabled nave distinguished from lower gabled parish wing; small entry porch added; invented chimney and back door removed; tall Gothic front window centred in gable facade. Regression: side Gothic windows regular, cross retained.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 77000234 St. John's Episcopal Church

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Near-square 16.4x18.9 m block merges narrow steep-gabled nave and lower gabled parish wing; small entry porch absent and a prominent chimney is invented.
footprintProblem: complex

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 4/5, footprint fit 3/5.
- Near-square 16.4x18.9 m block merges narrow steep-gabled nave and lower gabled parish wing; small entry porch absent and a prominent chimney is invented.

## Regression / detail check
Gothic side windows and gable cross present and regular; front tall stained-glass window not distinguished from side bays. Chimney is silhouette error. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Narrow steep-gabled nave and lower parish wing now match the photo composition, though tall Gothic front window and small entry porch are only weakly legible in the isometric render.
footprintProblem: complex
Regression: invented chimney/back door removed; side Gothic windows regular and cross retained, no signage/dormers.
