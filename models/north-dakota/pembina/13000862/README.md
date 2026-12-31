---
nrhp_ref: '13000862'
name: Vikur Lutheran Church at Mountain
state: north-dakota
county: Pembina
city: Mountain
address: 290 Main Ave.
gers_id: bf09cd4f-b9f9-44a9-a76c-11ef83a31042
status: held
held_reason: 'below judge pass bar (mean 3.7, verdict HELD); ships with quality noted; Merged 1552m2 church+hall
  footprint unchanged: church modelled in west portion only, hall excluded, anchor unverified; tower louver
  bands read over-dark.'
lon: -97.86659973333333
lat: 48.685797666666666
eave_height_m: 5.2
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000862
quality:
  verdict: HELD
  score: 3.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.7, verdict HELD); ships with quality noted; Merged 1552m2
    church+hall footprint unchanged: church modelled in west portion only, hall excluded, anchor unverified;
    tower louver bands read over-dark.'
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 4
  - 4
  - 4
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.86659973333333
  lat: 48.685797666666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005fa39bb3747758c0fd56a137cb574840cc3a2d897d7758c0aa584634cb574840d85b14877d7758c0d238d4efc2574840852c66df707758c0e475b3f5c2574840790b7fe1707758c015b3147fca5748405fa39bb3747758c081f33d7eca5748405fa39bb3747758c0fd56a137cb574840
  bbox:
  - -97.8670371
  - 48.6856365
  - -97.8662642
  - 48.6858892
publishable: false
---

# 13000862 — Vikur Lutheran Church at Mountain

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Vikur Lutheran Church at Mountain, 290 Main Ave. Section 7 + Text photos (Photos PDF not digitized): approx 28x70ft, white lap siding, concrete basement (1947 relocation), centred narthex with paired doors, Gothic transom + roundel, flanking roundels, tiered bell tower/steeple with louvers and roundel, Gothic lancet nave windows with stained glass, steep gable roof. Overture footprint merged 1552m2 (church + hall east); church modelled at west portion near NRHP point, hall excluded. Front west.

Chosen GERS `bf09cd4f-b9f9-44a9-a76c-11ef83a31042` v2, score 26.3, 13.7m from
NRHP point, 1552.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 13.7m (score 26.3) merged footprint; church west portion.
Anchor = footprint ring vertex-mean (-97.86659973333333, 48.685797666666666), never the NRHP point.
Status: held — assumptive nearest <=25m (13.7m) + merged footprint; west church portion modelled, hall excluded.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 17.0m. Nave eave 5.2m, ridge 9.8m, steeple 17m from photos; Overture height is complex mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): church identity strengthened within its west portion: concrete basement band, paired entrance doors with Gothic transom and flanking roundels, tiered louver bands and lancets on three tower faces, slimmer steeple with cross, and nave buttresses. Merged church+hall footprint trap unchanged (hall east excluded, anchor unverified) — cannot fix in geometry; regular lancet rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
