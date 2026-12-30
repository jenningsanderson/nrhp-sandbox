---
nrhp_ref: '80002930'
name: U.S. Post Office
state: north-dakota
county: Ward
city: Minot
address: 100 1st St., SW
gers_id: 9c462e9c-0a15-4267-b9bc-3707c42e10e1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; U-plan court/central
  pavilion/round arches improved; hip roof still over-dominant vs composition roof.
lon: -101.29505395454545
lat: 48.235155872727276
eave_height_m: 13.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002930
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; U-plan court/central
    pavilion/round arches improved; hip roof still over-dominant vs composition roof.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -101.29505395454545
  lat: 48.235155872727276
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000f4250ae3dd5259c0196e652e151e48402fe296eadd5259c0d6a0794a181e4840a65ab0f9dd5259c062156f641e1e48408cd82780e25259c06e1f4d501e1e48401acf5614e55259c0df6465451e1e4840de12ca0ce55259c06f2bbd361b1e4840511c9b78e25259c0fee5a4411b1e484015600e71e25259c0e2aa5736181e4840de12ca0ce55259c0be30992a181e4840a3563d05e55259c096bd5b0f151e4840daa38169e25259c0ba371a1b151e4840f4250ae3dd5259c0196e652e151e4840
  bbox:
  - -101.2952319
  - 48.2350177
  - -101.2947929
  - 48.2353025
publishable: false
---

# 80002930 — U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

US Post Office/Federal Building 1915 Italian Renaissance Revival, U-shaped 3-storey, original 100x67ft plus 1940 rear addition lengthening width 39ft6in, basement 11ft first 17ft second 13ft third 12ft, principal facade east central projection 33ft steps, north entrance steps, round-arch first-storey/fanlight openings, tall round-arch rear windows, built-up composition roof asphalt-shingle sides, brick stack. Section 7 read; Photos PDF fetched.

Chosen GERS `9c462e9c-0a15-4267-b9bc-3707c42e10e1` v2, score 0.0, dist 84.2m,
area 880.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: 880m2 footprint at 100 1st St SW federal building; top named M by EPIC is different building, rejected; held.
Status: held pending judge. Held: reassignment at true address (M by EPIC top candidate rejected), held.
Anchor = footprint ring vertex-mean (-101.29505395454545, 48.235155872727276), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.5m, total 15.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: U-shaped plan, central east projection/steps and round-arch first-storey openings weak; hip roof over-dominant vs composition roof. Stage-5 fix: brick via baseColorFactor, projecting central east pavilion with round-arch first-storey openings and broad steps, U-plan rear court wings and storey bands. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
