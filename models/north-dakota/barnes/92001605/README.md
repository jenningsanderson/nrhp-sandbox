---
nrhp_ref: '92001605'
name: All Saints' Episcopal Church
state: north-dakota
county: Barnes
city: Valley City
address: 516 N. Central Ave.
gers_id: 3b140b27-82fe-4598-af3c-5fb74e0f5635
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Merged church+parish-hall
  footprint/anchor unchanged; fieldstone reads smooth and jerkin-headed chancel is weak.
lon: -98.00228170000001
lat: 46.928215458333334
eave_height_m: 5.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001605
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Merged church+parish-hall
    footprint/anchor unchanged; fieldstone reads smooth and jerkin-headed chancel is weak.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -98.00228170000001
  lat: 46.928215458333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004efdcdd5208058c08b05195cce76474013584ae0208058c0adbb1ef1d07647408eaca179258058c0d70cbaced0764740c34c3679258058c0ef2076a6d0764740f2e43f49268058c04824c09fd076474087a4164a268058c071d17fc5d0764740daca4bfe278058c0b997eab8d0764740e0cf3af4278058c091dcf52dce764740c3499a3f268058c049168b3ace76474069465046268058c0420b64d1cf764740704edb75258058c0544843d7cf764740c951256f258058c0b456b439ce7647404efdcdd5208058c08b05195cce764740
  bbox:
  - -98.002441
  - 46.9281671
  - -98.0020041
  - 46.9282514
publishable: false
---

# 92001605 — All Saints' Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

All Saints' Episcopal Church, 516 N Central Ave, Valley City. Section 7 + Photos 1-3: one-story fieldstone Gothic Revival, tan brick trim/quoins, paired pointed-arch windows, jerkin-headed chancel roof east, rose window west nave end, side porch entry west/south, steep wood-shingle gable, buttresses, flat-roofed parish hall addition. Footprint long E-W merged church+hall; church modelled east/central, hall west flat portion. Assumptive nearest 14.8m.

Chosen GERS `3b140b27-82fe-4598-af3c-5fb74e0f5635` v2, score 25.2, 14.8m from
NRHP point, 266.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 14.8m merged footprint; church+hall plan converges.
Anchor = footprint ring vertex-mean (-98.00228170000001, 46.928215458333334), never the NRHP point.
Status: held — assumptive nearest <=25m (14.8m) + merged hall footprint; identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 10.8m. Nave eave 5.2m, ridge 9.4m, gable cross 10.8m from Photos; Overture height 4.80m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): parish-hall portion differentiated (flat-roof trim band, hall door and north windows) from the fieldstone church, tan-brick corner quoins, enlarged rose window, stepped buttress caps, foundation band and gable cross added; dark stained glazing replaces tan accent. Merged church+hall footprint/anchor trap unchanged; paired pointed-arch rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
