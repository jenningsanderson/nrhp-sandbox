---
nrhp_ref: '07001332'
name: Our Lady of the Blessed Sacrament Church
state: arizona
county: gila
city: Miami
address: 914 Sullivan St.
gers_id: 033c73cd-8c83-4ee5-98df-46a60b7ca872
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned exact-name 81.5m; photos not digitized
lon: -110.87481298
lat: 33.39725345
eave_height_m: 7.8
total_height_m: 12.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001332
sculpt: sculpt.py
anchor:
  lon: -110.87481298
  lat: 33.39725345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000049145ad6fdb75bc0b233e087deb2404089b5f81400b85bc048895ddbdbb24040d875b9d2fcb75bc0cf577f3ad4b2404044183f8dfbb75bc0c21957b7d5b2404098d41a94fab75bc0390202e7d6b2404019202cbefcb75bc0a1bab9f8dbb2404049145ad6fdb75bc0b233e087deb24040
  bbox:
  - -110.875005
  - 33.3971017
  - -110.8746691
  - 33.3974161
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity reassigned exact-name 81.5m; photos not digitized
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001332 — Our Lady of the Blessed Sacrament Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1917 Mission Revival church 43x96 ft cast-in-place concrete rough stucco, symmetrical facade, two domed bell towers, espadana gable parapets with coping, red clay tile secondary roof, Corinthian pilasters/pediment around double entry, arched stained-glass transom and row of small arched windows, Roman-arched side windows. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `033c73cd-8c83-4ee5-98df-46a60b7ca872` v2, score 22.6, dist 81.5 m,
area 495.1 m², name Our Lady of the Blessed Sacrament, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Exact-name candidate 81.5m from offset point, area 495.1m2 vs documented 384m2; rejected nearer 89.7m2 ancillary building.
Anchor = footprint ring vertex-mean (-110.87481298, 33.39725345), never the NRHP point [-110.874533612, 33.39809733300007].
Identity flag: identity_held: name match, point offset; photos not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.6×31.8 m block on footprint axes (u at 35.7°, front at +v), gable_v roof.
2. Openings/features: 1 floor(s), 3 front bays, 6 side bays, arch openings per Section 7/photos.
3. Refinement: towers2, stepped_parapet, cross, band, steps as documented; lettering not modelled.

Heights eave 7.8 m / total 11.5 m from nomination form and photo proportion.
Palette wall [0.88, 0.82, 0.72, 1], roof [0.62, 0.35, 0.25, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Espadana facade (stepped parapet tiers, cross) and two domed bell towers replace pyramid caps/dominant roof read: towers with drum+conical dome, Corinthian pilasters and pediment at double entry, arched transom and row of five small arched windows; roof ridge lowered. Text-only evidence noted. Regression: side arches regular, no chimney/dormer.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 07001332 Our Lady of the Blessed Sacrament Church

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Dominant red gabled roof and small pyramid caps replace espadana facade and two domed bell towers; Corinthian pilasters/pediment, arched transom and row of small arched windows are missing (text-only evidence, photos not digitized).
footprintProblem: too-big

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 3/5, footprint fit 3/5.
- Dominant red gabled roof and small pyramid caps replace espadana facade and two domed bell towers; Corinthian pilasters/pediment, arched transom and row of small arched windows are missing (text-only evidence, photos not digitized).

## Regression / detail check
Tall arched side windows regular and cross present; towers read as roof pyramids, not domes. No chimney/dormer invented. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Espadana and two domed bell towers now read, but the red roof still dominates the stucco church and Corinthian pilasters/pediment, arched transom and small arched windows are illegible (text-only evidence).
footprintProblem: too-big
Regression: pyramid caps removed and ridge lowered; side arches regular, no chimney/dormer invented.
