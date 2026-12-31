---
nrhp_ref: '84002773'
name: Tufveson House
state: north-dakota
county: Ward
city: Minot
address: 426 4th Ave., NW
gers_id: 1e89fc63-a73e-4929-b076-b0a77a7910ac
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wrap porch/balustrade
  present; three decorative-shingle gable peaks render messy overlapping roof planes, Palladian window
  small.
lon: -101.30164233333333
lat: 48.240641333333336
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002773
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Wrap porch/balustrade
    present; three decorative-shingle gable peaks render messy overlapping roof planes, Palladian window
    small.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -101.30164233333333
  lat: 48.240641333333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000433c122f4f5359c07a724d81cc1e4840072461df4e5359c07a724d81cc1e4840072461df4e5359c0f7c77bd5ca1e4840bbeead484c5359c0f7c77bd5ca1e4840d3307c444c5359c0d7dea7aad01e48405a7ee02a4f5359c0d7dea7aad01e4840433c122f4f5359c07a724d81cc1e4840
  bbox:
  - -101.301708
  - 48.240565
  - -101.30153
  - 48.240743
publishable: false
---

# 84002773 — Tufveson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Tufveson House 2.5-story wood frame truncated hipped roof three gable peaks, cut fieldstone foundation, decorative shingled gable ends, wrap-around 1-story porch paneled skirt turned balustrade/newel Italianate brackets, six large beveled-glass fixed windows facade/east/west, Palladian window facade gable decorative shingles, 1/1 double-sash elsewhere, rear shed addition/garage excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `1e89fc63-a73e-4929-b076-b0a77a7910ac` v2, score 33.5, dist 6.5m,
area 252.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 6.5m score 33.5; held.
Status: held pending judge. Held: assumptive nearest <=25m (score 33.5), held.
Anchor = footprint ring vertex-mean (-101.30164233333333, 48.240641333333336), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.4m, total 11.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Wrap-around two-level porch/balustrade, Palladian gable window and decorative shingles weak; truncated hip with three peaks simplified. Stage-5 fix: clapboard colour via baseColorFactor, wrap-around porch with balustrade and side return, Palladian facade-gable window, decorative-shingle gable peaks on three sides, Italianate brackets and fieldstone foundation. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
