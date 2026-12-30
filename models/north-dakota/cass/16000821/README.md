---
nrhp_ref: '16000821'
name: Black Building
state: north-dakota
county: Cass
city: Fargo
address: 114 Broadway N.
gers_id: 785d253e-584a-4a32-ae4c-d0549994cb34
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Black spandrels,
  sign, storefronts and limestone piers read; north setbacks/stepped parapet still weak.
lon: -96.7880784
lat: 46.87759195555556
eave_height_m: 37.0
total_height_m: 38.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000821.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000821.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000821
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Black spandrels,
    sign, storefronts and limestone piers read; north setbacks/stepped parapet still weak.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.7880784
  lat: 46.87759195555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000ab8aba206c3258c0dab4adc15670474075ea25216c3258c027c286a7577047403ca5deae723258c027c286a75770474035c52d30753258c09202b0a6577047406b65c22f753258c0cfcaac945470474035c52d30753258c077ed77cd5070474075ea25216c3258c00cad4ece50704740ab8aba206c3258c028e89bd953704740ab8aba206c3258c0db029da454704740ab8aba206c3258c0dab4adc156704740
  bbox:
  - -96.7884026
  - 46.8774659
  - -96.7878496
  - 46.877675
publishable: false
---

# 16000821 — Black Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1931 eight-story, 122ft Black Building: Indiana limestone east Broadway facade wrapping one bay, light brick other sides, black spandrels, symmetrical face, taller retail first two floors, north setbacks at 3rd/4th floors, vertical sign; Section 7 + photo viewed.

Chosen GERS `785d253e-584a-4a32-ae4c-d0549994cb34` v2, area 975.0m2, sources ['OpenStreetMap'].
Identity: held: reassigned to named Black Building footprint ~90m S of GIS point (point-in Loretta Building rejected as wrong building). Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.7880784, 46.87759195555556), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 37.0m, total 38.2m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.9: "North setbacks, black spandrels and vertical sign weak/absent; Indiana limestone facade wrapping not legible." Stage-5 fix in `sculpt.py` `refine()`: black spandrel bands, limestone E piers wrapping one N bay, retail storefronts, N setback ledges with stepped parapet, and enlarged vertical sign with letter blocks. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
