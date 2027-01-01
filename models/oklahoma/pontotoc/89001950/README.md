---
nrhp_ref: '89001950'
name: Ada Public Library
state: oklahoma
county: pontotoc
city: Ada
address: 400 S. Rennie
gers_id: 12b8f739-b5d5-4499-acdb-04a406400ab1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.67673603
lat: 34.77109032
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001950
sculpt: sculpt.py
anchor:
  lon: -96.67673603
  lat: 34.77109032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000eed522fd512b58c0d4f94be6b3624140eed522fd512b58c0ff42ead1af6241409593f540502b58c0ff42ead1af624140bab42b3e4f2b58c0d79b621fae6241405c9ebde94c2b58c0108efe3cb26241409d73a6bf4d2b58c00983d7d3b3624140e4501ac54d2b58c0d896a6adb6624140f52801d64f2b58c0735b6ca4b662414025ad9dcd4f2b58c086144db1b4624140cb05781c502b58c0ebc5504eb4624140a7fee66a502b58c0bcb77deab3624140eed522fd512b58c0d4f94be6b3624140
  bbox:
  - -96.6768792
  - 34.7709388
  - -96.6765694
  - 34.7711999
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001950 — Ada Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): rounded portico deck/roof/arc columns/balustrade, Palladian flanks, fanlight disc, taller tower/mansard/cupola, enlarged paired chimneys, quoins, stem windows, dark glass; addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

Ada Public Library, now Ada Arts & Heritage Center: two-story red-brick Colonial Revival Y-plan, 74x108ft, side-gabled ceramic flat-tile roofs, paired exterior gable-wall chimneys, rounded entrance portico with Corinthian columns/balustrade, imposing tower with mansard copper roof + octagonal louvred cupola/domical roof, elliptical fanlight, Palladian windows, stone quoins/trim. Photos 1-2 viewed (front/tower).

## Match decision

Chosen 12b8f739 score38.7 dist1.3m area488.4m2 named 'Ada Arts & Heritage Center' - nomination summary says library now known by that name; rejected named 'Ada Public Library' 266.8m away (current library). Y-plan approximated as wing bar + rear stem + tower in 47deg frame.
Chosen GERS `12b8f739-b5d5-4499-acdb-04a406400ab1` v2, score 38.7, dist 1.3 m,
area 488.4 m², Overture height 6.216808795928955, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-96.67673603, 34.77109032), never the NRHP point
(-96.67676134699997, 34.77116641500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -16.0..16.0 m at 47°, v -4.0..6.0 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): rounded portico deck/roof/arc columns/balustrade, Palladian flanks, fanlight disc, taller tower/mansard/cupola, enlarged paired chimneys, quoins, stem windows, dark glass.

Heights eave 7.6 m / total 10.8 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 89001950 Ada Public Library
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Y-plan approximated as bar+stem: rounded Corinthian portico, Palladian windows and paired gable chimneys do not read, tower/cupola proportions are squat vs photo.
footprintProblem: complex
Critique: Tower with mansard/cupola, side-gabled tile roofs and named footprint (38.7, 1.3 m) present; red brick/stone quoins coded but render walls blank, elliptical fanlight absent.
Regression/detail check: Roof/chimney silhouette broadly correct; openings too sparse, no spurious dormers.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: rounded portico/Palladian/tower improved; Y-plan still approximated, complex footprint.
footprintProblem: complex
