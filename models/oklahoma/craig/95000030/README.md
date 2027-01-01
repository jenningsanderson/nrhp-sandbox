---
nrhp_ref: '95000030'
name: Spraker Service Station
state: oklahoma
county: craig
city: Vinita
address: 240 S. Wilson St.
gers_id: 0268f109-bf02-4793-9ccf-586f46b9dde2
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity_held: only candidate within 200m, 31.2m from point;
  awaiting independent judge'
lon: -95.1567035
lat: 36.63547422
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000030
sculpt: sculpt.py
anchor:
  lon: -95.1567035
  lat: 36.63547422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000af8c576a07ca57c099130f83545142409ec8dd3106ca57c014234be658514240af8c576a07ca57c0c66b5ed55951424037c9eab108ca57c06f04f3a155514240af8c576a07ca57c099130f8354514240
  bbox:
  - -95.1567807
  - 36.6353916
  - -95.1566281
  - 36.635554
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; identity_held: only candidate within 200m, 31.2m from
    point; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000030 — Spraker Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): dominant front Tudor gable widened/raised with trim strips, dark entry/display, framed vent, light brick over dark lower band, alternating dark side windows (identity held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

c.1927 one-story Tudor Revival brick service station, steeply pitched side-gable + dominant front-facing gable, dark brick three-foot lower band / light brick above, entry + fixed display window in front gable, alternating fixed/double-hung side windows, small vertical gable vents. Photo 1 viewed (looking NE).

## Match decision

Chosen 0268f109 score8.8 dist31.2m area122.4m2, 8.5x16.2m (front-gable width x depth), only candidate within 200m, NW of point across lot (south 59ft of west 90ft Lot 12); size/orientation convergence, identity_held for distance.
Chosen GERS `0268f109-bf02-4793-9ccf-586f46b9dde2` v1, score 8.8, dist 31.2 m,
area 122.4 m², Overture height None, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-95.15670350, 36.63547422), never the NRHP point
(-95.15643525599995, 36.635210002000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -4.1..4.4 m at -28°, v -8.0..8.2 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): dominant front Tudor gable widened/raised with trim strips, dark entry/display, framed vent, light brick over dark lower band, alternating dark side windows (identity held unchanged).

Heights eave 3.4 m / total 6.4 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 95000030 Spraker Service Station
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/2.5/2.5/2 = 2.50
Verdict: HELD
Largest discrepancy: identity_held at 31.2 m (score 8.8, only candidate) and dominant front-facing Tudor gable with entry/display window is lost in a long side-gable block.
footprintProblem: none
Critique: Steep dark roof and long 8.5x16.2 m plan approximate size/orientation; dark lower/light upper brick banding, gable vents and alternating side windows weak in render.
Regression/detail check: Side openings sparse but regular; no spurious dormers/chimney silhouette beyond coded vent/chimney.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: identity_held at 31.2 m unchanged; front Tudor gable now dominant.
footprintProblem: none
