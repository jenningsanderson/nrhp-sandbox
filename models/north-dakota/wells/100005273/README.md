---
nrhp_ref: '100005273'
name: Harvey Power Plant
state: north-dakota
county: Wells
city: Harvey
address: SE corner of US 52 Bus. and Judy Blvd.
gers_id: a4eaf0d4-534a-4f2c-9b82-7182d6c33453
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Form unverified:
  NPS nomination not digitized, monitor/arched openings inferred and contributing structure omitted.'
lon: -99.92064175
lat: 47.76556695
eave_height_m: 7.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005273
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Form unverified:
    NPS nomination not digitized, monitor/arched openings inferred and contributing structure omitted.'
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.92064175
  lat: 47.76556695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb9b68fce7fa58c0430f6be0fde14740b1a94e62ebfa58c0dba7e33103e24740bb2e579aeffa58c0bf16aa51fee14740d5207134ecfa58c0277e3100f9e14740cb9b68fce7fa58c0430f6be0fde14740
  bbox:
  - -99.9208742
  - 47.7654114
  - -99.9204093
  - 47.7657225
publishable: false
---

# 100005273 — Harvey Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1930 former power plant, first/only substantial Harvey generation facility, served to 1954, 1 contributing building+1 structure. NPS not digitized; SHPO/search substitute evidence, form inferred from industrial footprint/photo descriptions, gaps flagged.

Chosen GERS `a4eaf0d4-534a-4f2c-9b82-7182d6c33453` v1, score 90.0, dist 0.0m,
area 605.1m2, sources ['OpenStreetMap']. Identity: certain identity point-in-footprint score 90; evidence not digitized, held.
Status: held pending judge. Held: NPS Text/Photos not digitized; substitute SHPO/search evidence only, held.
Anchor = footprint ring vertex-mean (-99.92064175, 47.76556695), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 10.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Monitor/clerestory made legible (gabled monitor roof, clerestory window row), tall arched industrial windows darkened with brick piers between and a large arched equipment door; form remains inferred and the contributing structure remains omitted because the NPS nomination is not digitized — no invented verification. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
