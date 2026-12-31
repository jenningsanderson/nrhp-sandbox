---
nrhp_ref: '80004544'
name: O'Connor House
state: north-dakota
county: Pembina
city: St. Thomas
address: Off US 81
gers_id: fc3a3109-2975-4f1a-8680-97dc93a6d823
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Turret bellcast
  cap and fishscale gables render as jagged/striped tiers; wrap porch lacks railing and the long rear
  block remains plain.
lon: -97.4485257375
lat: 48.615855425
eave_height_m: 7.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004544
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Turret bellcast
    cap and fishscale gables render as jagged/striped tiers; wrap porch lacks railing and the long rear
    block remains plain.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.4485257375
  lat: 48.615855425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000010a8a388b15c58c0462cbd91d44e48408d25ac8db15c58c0c8a87c19d64e48403c9bfae5b85c58c0b63d8befd54e4840d75fc0dcb85c58c07ce99216d34e48409dddb5dfb55c58c0b2a03028d34e4840fcfcf7e0b55c58c03ae05fa9d34e48400a890f47b25c58c02ed681bdd34e4840c9c79349b25c58c05e6e8b8dd44e484010a8a388b15c58c0462cbd91d44e4840
  bbox:
  - -97.4487853
  - 48.6158169
  - -97.4483358
  - 48.6159088
publishable: false
---

# 80004544 — O'Connor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

O'Connor House (1898), St. Thomas. Section 7 + Photos 1-3: 2.5-story Queen Anne wood frame, steep gabled/hipped roofs, octagonal corner turret with bellcast roof/metal cap/finial, wrap-around hipped porch south+west on wooden columns, semi-hexagonal bay south, overhanging gables with fishscale shingles south+west, narrow lath siding. Footprint point-in, long E-W incl. porch/rear; house modelled west/central, front south-west.

Chosen GERS `fc3a3109-2975-4f1a-8680-97dc93a6d823` v2, score 90.0, 0.0m from
NRHP point, 276.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint score 90.
Anchor = footprint ring vertex-mean (-97.4485257375, 48.615855425), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 13.5m. Eave 7.6m, main ridge 11.5m, turret 13.5m from Photos; Overture height 4.88m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): semi-hexagonal south bay added with paired windows, fishscale-shingle gable courses + gable windows on south/north gables, turret cap rebuilt as a flared bellcast stack to the finial, and the long rear block lowered (eave 5.2→4.6m, ridge 8.2→7.0m) with trim band and rear/east windows so it no longer dominates. Wrap-porch columns and regular window rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
