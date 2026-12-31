---
nrhp_ref: '86003470'
name: East Central State Normal School
state: oklahoma
county: pontotoc
city: Ada
address: East Central University campus
gers_id: 0fa06ec2-d744-48d3-92d8-78d92d1964b5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.66421772
lat: 34.77453958
eave_height_m: 12.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003470
sculpt: sculpt.py
anchor:
  lon: -96.66421772
  lat: 34.77453958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000da006c40842a58c05aab2cc02d63414033d06ba2852a58c0892fc9b72d6341405c381092852a58c0a5750aa8266341401b01cb00862a58c0e63686a5266341409262dbfd852a58c0ff08c380256341407a1d71c8862a58c0828bba7b25634140d320bbc1862a58c07dee5fb4226341409e83c2fb852a58c065ac91b82263414015e5d2f8852a58c0660eee73216341403fda498e852a58c0244d72762163414033a2597e852a58c05e08837c1a63414081cf0f23842a58c02e84e6841a63414051ef4ee3832a58c052d0926c1a6341400ba249bd822a58c052d0926c1a6341409f1c0588822a58c081b053ac1a63414047a9296e812a58c046f4c6a41a634140dc51f75c812a58c019b95d1e21634140733a7fc97c2a58c06c89a6fd2063414008fa55ca7c2a58c0a2b60da320634140bb0386f67b2a58c090792e9d20634140bbec7ce47b2a58c039494e8127634140f6bc76c47c2a58c04b862d87276341401f3c24c67c2a58c0161747e526634140948b8c69812a58c0c246fe05276341405fd4ee57812a58c0892fc9b72d634140d5bc9987822a58c05aab2cc02d634140ff52509b822a58c0e8c138132e6341406fc04241842a58c0eec627092e634140da006c40842a58c05aab2cc02d634140
  bbox:
  - -96.6644765
  - 34.7742439
  - -96.6638118
  - 34.7748436
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003470 — East Central State Normal School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): lower portico tier/piers, enlarged Ionic columns/entablature/pediment, arched keystone windows, diamond brickwork, denser dark grouped wing windows, cornices/step cheeks; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

1910 East Central State Normal School, now Science Hall: three-story T-shaped yellow pressed-brick Greek Revival, Carthage stone trim, 108x236ft, white stone pediment + two-tier portico with 6 unfluted Ionic columns, balcony/balustrade, 16 entry steps, arched keystone windows flanking balcony, diamond brickwork under third-story sills, grouped classroom windows. Photos 1-2 viewed (west front).

## Match decision

Chosen 0fa06ec2 score38.9 dist1.1m area2225.9m2 named 'Science Hall' - nomination itself says Science Hall was originally East Central State Normal School; T footprint west bar + east stem modelled, extents 60.8x66.3m vs 108x236ft T-plan.
Chosen GERS `0fa06ec2-d744-48d3-92d8-78d92d1964b5` v2, score 38.9, dist 1.1 m,
area 2225.9 m², Overture height 12.284151077270508, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-96.66421772, 34.77453958), never the NRHP point
(-96.66442760699994, 34.774626657000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -23.7..-8.0 m at 0°, v -32.7..33.6 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): lower portico tier/piers, enlarged Ionic columns/entablature/pediment, arched keystone windows, diamond brickwork, denser dark grouped wing windows, cornices/step cheeks.

Heights eave 12.5 m / total 15.5 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 86003470 East Central State Normal School
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/2.5/3/3.5 = 3.00
Verdict: HELD
Largest discrepancy: two-tier portico with 6 Ionic columns, pediment, balcony and 16 steps—the identity feature—barely reads; T-plan wings are blank slabs with sparse windows.
footprintProblem: complex
Critique: T footprint/extents and named Science Hall match 108x236 ft plan; yellow brick/stone palette coded, arched keystone windows and diamond brickwork absent/thin in render.
Regression/detail check: Grouped windows regular where present; pediment/portico underscaled, no spurious spire.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: two-tier portico improved but still simplified vs identity feature; complex footprint.
footprintProblem: complex
