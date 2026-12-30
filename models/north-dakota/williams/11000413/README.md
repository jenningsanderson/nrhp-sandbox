---
nrhp_ref: '11000413'
name: Williston High School
state: north-dakota
county: Williams
city: Williston
address: 612 1st Ave. W.
gers_id: 96a0e11e-2fd7-4eaf-92da-22dab07db44d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Central Art Deco
  tower/pyramid/lantern still small and rear in render; grouped classroom sash largely lost behind spandrel
  bands/fins, identity a reassigned fragment.
lon: -103.62346488
lat: 48.150001270000004
eave_height_m: 11.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000413
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Central Art Deco
    tower/pyramid/lantern still small and rear in render; grouped classroom sash largely lost behind spandrel
    bands/fins, identity a reassigned fragment.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.62346488
  lat: 48.150001270000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005a42e32ee7e759c0ce00721d3e134840a585cb2aece759c02ef53d343d134840597e2ab8e9e759c0949a875d25134840bb3ce7b8e4e759c034a6bb46261348406d40df71e5e759c007239b502d13484063a131eee1e759c0fad005f52d134840c707e2e1e2e759c0e46fd63b3713484024b31fcee8e759c0087a0327361348408f386403e9e759c0e9b6442e38134840902a2f9ee6e759c03c3fd69d381348405a42e32ee7e759c0ce00721d3e134840
  bbox:
  - -103.6237895
  - 48.1495778
  - -103.6231647
  - 48.1503331
publishable: false
---

# 11000413 — Williston High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1930-31 Art Deco 3-story brick/concrete school facing west, fills 300x140ft site, symmetrical, central tower entrance with shallow pyramid roof and lantern motif, large grouped sash classroom windows, brick spandrels/geometric ornament, flat parapet roof. Text Section 7 read; Photos not digitized.

Chosen GERS `96a0e11e-2fd7-4eaf-92da-22dab07db44d` v2, score 15.4, dist 24.6m,
area 2309.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: nearest small fragments rejected; 2309m2 footprint 24.6m from point fits 3-story school massing; held.
Status: held pending judge. Held: reassigned to largest footprint fragment by size; smaller fragments excluded, held.
Anchor = footprint ring vertex-mean (-103.62346488, 48.150001270000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.5m, total 15.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Central Art Deco tower stepped and raised with pyramid roof, lantern, tall piers and stacked tower windows; spandrel bands, stepped parapet blocks and vertical Deco fins added, grouped classroom bays darkened and kept symmetrical/regular (text-only). Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
