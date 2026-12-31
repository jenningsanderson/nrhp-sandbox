---
nrhp_ref: '94000379'
name: Benoit Apartment House--76 Pearl Street
state: vermont
county: Caledonia
city: St. Johnsbury
address: 76 Pearl St.
gers_id: decc155d-ffa9-4f0e-a54c-f2df581c79fd
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; True polygonal two-story
  bays with canted-face windows, faceted hips/bayed dormers and polygonal two-story centre porch fix the
  stage-3 absent-bays discrepancy; still held because bays/porch compress at the end of a long largely
  blank side elevation, dormers read as tiny turrets, and pair identity remains assumptive (named northern
  footprint assigned to 76 Pearl).
lon: -72.01676626666666
lat: 44.41990963333333
eave_height_m: 7.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000379
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; True polygonal
    two-story bays with canted-face windows, faceted hips/bayed dormers and polygonal two-story centre
    porch fix the stage-3 absent-bays discrepancy; still held because bays/porch compress at the end of
    a long largely blank side elevation, dormers read as tiny turrets, and pair identity remains assumptive
    (named northern footprint assigned to 76 Pearl).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: pair identity assumptive (see 74 Pearl); footprint L-notch is wing/porch zone, bays
  modelled as projections
sculpt: sculpt.py
anchor:
  lon: -72.01676626666666
  lat: 44.41990963333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a285bafe130152c069f6e571bd3546401a6030c9120152c0401b1428bd354640263cfc90120152c0b6e9190cbf3546405c0d3fee110152c0f87c83e5be3546400380be88110152c09dc9ed4dc235464055d40561130152c0851156bec2354640a285bafe130152c069f6e571bd354640
  bbox:
  - -72.0168454
  - 44.4198351
  - -72.0166952
  - 44.4200056
publishable: false
---

# 94000379 — Benoit Apartment House--76 Pearl Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Northern Benoit house c.1900, 2.5-story eaves-front clapboard Queen Anne with 2.5-story wing, three apartments, brick foundation, asphalt roof, interior chimney, shed dormer (Section 7).
- Twin polygonal 2-story bay windows with faceted hip roofs continued as bayed dormers flank centre entrance and 2-story polygonal Queen Anne porch (turned columns, spindle valence, panelled balustrade); wing with matching porch.
- Pair assignment: 76 is northern house; chosen named 'Benoit Apartments' decc155d is northern footprint. NRHP point for 76 falls 49.8m south near small eb034d23, rejected.

## Match decision

reassigned pair: chosen named decc155d (northern, name convergence); nearest eb034d23 (81m2, too small for 2.5-story winged house) rejected. Chosen decc155d-ffa9-4f0e-a54c-f2df581c79fd score 15.5, dist 49.8m,
area 145.3m2, Overture height 6.997636318206787, name 'Benoit Apartments',
evidence ["name-sim 0.62 'Benoit Apartments'"]. Anchor = footprint ring vertex-mean
(-72.01676626666666, 44.41990963333333), never the NRHP point [-72.01676265699996, 44.41938742000008].
Footprint problem: pair identity assumptive (see 74 Pearl); footprint L-notch is wing/porch zone, bays modelled as projections.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 10.4m; Overture height 7.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.7 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
Twin polygonal bay windows with faceted hips/bayed dormers and 2-story polygonal Queen Anne porch absent as readable features; plain gable box, pair identity assumptive. Identity: reassigned pair: chosen named decc155d (northern, name convergence); nearest eb034d23 (81m2, too small for 2.5-story winged house) rejected. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Twin bays rebuilt as true polygonal (chamfered) two-story bays with windows on front and canted faces, faceted hip tiers and bayed dormers with pyramidal caps; centre porch rebuilt polygonal at both levels (decks, entablatures, turned columns, balustrade, spindle valence, hip roof); wing porch, brick foundation band and cornerboards added. Pair identity remains assumptive as recorded.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
