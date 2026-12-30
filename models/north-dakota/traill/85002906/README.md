---
nrhp_ref: '85002906'
name: First National Bank
state: north-dakota
county: Traill
city: Mayville
address: 22 W. Main St.
gers_id: d4b30842-6e61-4275-a725-8cd210b0ef54
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Red brick and canted-corner
  peak/finial now read, but pressed-metal cornice/corbels and window rhythm remain sparse/weak.
lon: -97.3267678
lat: 47.5002972
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002906
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Red brick and
    canted-corner peak/finial now read, but pressed-metal cornice/corbels and window rhythm remain sparse/weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.3267678
  lat: 47.5002972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cbe31f6ce75458c086cb2a6c06c047404d04bbabe85458c012746a1d0bc04740a0e87063e95458c0dd60a8c30ac047408875f409ea5458c094a872350dc04740e09d7c7aec5458c01ec0c7050cc04740ac90f293ea5458c06f8f94e304c04740cbe31f6ce75458c086cb2a6c06c04740
  bbox:
  - -97.3269335
  - 47.5001492
  - -97.3266249
  - 47.5004031
publishable: false
---

# 85002906 — First National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2-story red brick High Victorian Italianate bank, original 25x60ft + rear/west additions, canted SE corner with pressed-metal peak + wheat bundle, elaborate pressed-metal cornice/brick corbels, buff sandstone lintels/water table, sunrise pediment over corner door, altered storefronts/windows. Photo viewed (from south).

Chosen GERS `d4b30842-6e61-4275-a725-8cd210b0ef54` v1, score 90.0, dist 0.0m,
area 365.8m2, sources ['OpenStreetMap']. Identity: confident: point-in-footprint, score 90; additions included in footprint.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3267678, 47.5002972), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.8m, total 10.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): pressed-metal cornice corbels, canted-corner peak with wheat-bundle finial and buff sandstone lintels enlarged; red brick via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
