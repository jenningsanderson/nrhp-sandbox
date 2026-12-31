---
nrhp_ref: '96001066'
name: Sevareid, Alfred and Clara, House
state: north-dakota
county: McHenry
city: Velva
address: 405 2nd St., W
gers_id: 8f9b9ac3-6369-4c98-af06-eaf0d414f594
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Intersecting roof/dormer
  geometry still cluttered; four-window 9/1 sunporch band and rosettes small; red clapboard reads muted
  in render.
lon: -100.93143996
lat: 48.06152794
eave_height_m: 3.8
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001066
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Intersecting roof/dormer
    geometry still cluttered; four-window 9/1 sunporch band and rosettes small; red clapboard reads muted
    in render.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -100.93143996
  lat: 48.06152794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000519fe40e9b3b59c09f0436e7e0074840615a8a9a9e3b59c0926ae91be2074840080f89319f3b59c0bef50604df074840f853e3a59b3b59c035d07ccedd074840519fe40e9b3b59c09f0436e7e0074840
  bbox:
  - -100.9315914
  - 48.0614565
  - -100.931339
  - 48.0615878
publishable: false
---

# 96001066 — Sevareid, Alfred and Clara, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1.5-story wood-frame Craftsman bungalow, basically rectangular, front-gabled low-pitch roof, shed dormers south and north, curved rafter ends, 5in clapboard painted red with white trim, central brick chimney, enclosed rear porch, east front gable with enclosed sunporch and band of four 9/1 windows in second story, carved rosettes, south three-window bay, sandstone basement. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `8f9b9ac3-6369-4c98-af06-eaf0d414f594` v1, score 27.1, dist 12.9m,
area 180.3m2, sources ['OpenStreetMap']. Identity: held assumptive nearest: 180.3m2 16.6x10.8m footprint 12.9m from point; bungalow-with-sunporch scale converges.
Status: held pending judge. Held: assumptive nearest <=25m (12.9m, score 27.1 <34).
Anchor = footprint ring vertex-mean (-100.93143996, 48.06152794), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.8m, total 6.9m. Eave 3.8m 1.5 stories; front-gable ridge total 6.9m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Messy dormer boxes replaced with clean shed dormers (window bands, shed roofs) north and south; sunporch four-window 9/1 band given muntin grids and head/sill bands, rosette blocks on the sunporch head band, rafter-end bracket rows. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
