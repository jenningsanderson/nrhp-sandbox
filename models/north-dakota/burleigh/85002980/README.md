---
nrhp_ref: '85002980'
name: Burleigh County Courthouse
state: north-dakota
county: Burleigh
city: Bismarck
address: E. Thayer Ave.
gers_id: 618888e6-71ca-41ea-964c-d871edb74901
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Complex annex/jail-merged
  portion unchanged; bronze doors/transom, courtroom windows and tile terrace remain small.
lon: -100.7838061
lat: 46.8080935
eave_height_m: 12.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002980.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002980.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002980
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Complex annex/jail-merged
    portion unchanged; bronze doors/transom, courtroom windows and tile terrace remain small.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.7838061
  lat: 46.8080935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000c0ec9e3c2c3259c004745fce6c67474095acd4fd2d3259c069af99d76c674740a1e4c40d2e3259c054b3bdcc666747407e422c512c3259c0ef7783c366674740e98255502c3259c0bf4f0b14676747401b30a3b3273259c0a2da3bfe666747407b4fe5b4273259c00d912e9166674740cf0e5df5253259c0d1d4a189666747408d36d8e5253259c0513fb9b76c674740630d17b9273259c022bb1cc06c674740b6f468aa273259c04ef9c6c672674740bd5bb45b263259c03cbce7c072674740c360a351263259c0e7c589af76674740463fbf94263259c0114537b176674740ec246c89263259c02619390b7b674740ef2884c42c3259c0a9c9422a7b674740dd02aed02c3259c094c72eac76674740600fdc372d3259c05206b3ae766747405a0aed412d3259c0cba4e1ef72674740e954432c2c3259c04e27d9ea72674740c0ec9e3c2c3259c004745fce6c674740
  bbox:
  - -100.7840609
  - 46.8078167
  - -100.7835631
  - 46.8084462
publishable: false
---

# 85002980 — Burleigh County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Burleigh County Courthouse 1931 Ira Rush: 3-story Indiana limestone over pink granite base, flat roof, 1/1 metal sash with aluminum spandrels 2nd/3rd, courtroom 3-pane windows, tile terrace, bronze doors + carved stone transom design south front; 1962 annex + historic jail excluded (principal courthouse only). Photo viewed (from south). Footprint 2041m2 is courthouse+annex+jail complex; south portion modelled.

Chosen GERS `618888e6-71ca-41ea-964c-d871edb74901` v2, score 90.0, dist 0.0m,
area 2041.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: complex footprint; principal portion modelled, held.
Status: held pending judge. Held: complex footprint 2041m2 (annex+jail merged); courthouse portion modelled, identity held.
Anchor = footprint ring vertex-mean (-100.7838061, 46.8080935), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.6m, total 13.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): bronze doors with carved transom panel, courtroom three-pane windows, spandrel bands and tile terrace made legible; complex-footprint portion trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
