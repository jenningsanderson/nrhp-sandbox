---
nrhp_ref: '14000625'
name: Freborg Homestead
state: north-dakota
county: McLean
city: Underwood
address: 3231 2nd St., NW.
gers_id: 570ac867-349d-450c-b970-2bffe80b9e40
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; T-plan/porch/addition
  volumes still merge messily; enclosed porch and south ribbon addition legible only in part, identity
  inferred as sole footprint in polygon.
lon: -101.2349285
lat: 47.446106
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000625
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; T-plan/porch/addition
    volumes still merge messily; enclosed porch and south ribbon addition legible only in part, identity
    inferred as sole footprint in polygon.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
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
  lon: -101.2349285
  lat: 47.446106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fb93f8dc094f59c08753e6e61bb94740fb93f8dc094f59c01d39d21918b94740029f1f46084f59c01d39d21918b94740029f1f46084f59c08753e6e61bb94740fb93f8dc094f59c08753e6e61bb94740
  bbox:
  - -101.234977
  - 47.446048
  - -101.23488
  - 47.446164
publishable: false
---

# 14000625 — Freborg Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1906 Gable Front T house 26x33.5ft, stone foundation, wood siding, enclosed north porch under hip roof, 1980s shed-roof south addition with ribbon windows, 1:1 windows, gables north/east/south. Homestead complex: house only modelled, barn/outbuildings excluded. Photos not digitized.

Chosen GERS `570ac867-349d-450c-b970-2bffe80b9e40` v4, score 30.0, dist 93.4m,
area 94.3m2, sources ['Microsoft ML Buildings']. Identity: assumptive: sole Overture footprint within NRHP polygon (overlap 1.00, score 30), size fits house+porches; held.
Status: held pending judge. Held: sole ML footprint inside homestead polygon; principal-house identity inferred, held.
Anchor = footprint ring vertex-mean (-101.2349285, 47.446106), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 8.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

T-plan clarified: distinct enclosed hip-roof porch volume in the east notch with its own windows/door and trim band, larger contiguous south ribbon windows, and a cross-gable leg; regular 1:1 rhythm kept (text-only). Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
