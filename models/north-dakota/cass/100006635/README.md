---
nrhp_ref: '100006635'
name: Federal Building and U.S. Post Office
state: north-dakota
county: Cass
city: Fargo
address: 657 2nd Ave. North
gers_id: 89613313-2dcc-4afc-a6c4-8eb40f144bd9
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Colonnade/mezzanine/glazing
  added small; tower/plain sections on merged block footprint, NPS not digitized substitute source.
lon: -96.79012313157895
lat: 46.878392442105266
eave_height_m: 5.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006635
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Colonnade/mezzanine/glazing
    added small; tower/plain sections on merged block footprint, NPS not digitized substitute source.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -96.79012313157895
  lat: 46.878392442105266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000001a129c9f873258c0da53179579704740f064dc79873258c02c94f1947a704740a323b9fc873258c02cc203b97a7047404f7ee607893258c0569dd5027b704740c9ec87339a3258c0fa111a1c80704740275f1ad09c3258c03e6c335f6f7047408c27277f9c3258c0bbbb29406f70474045bde0d39c3258c05d77a9c76c704740c4358820983258c016139b8f6b70474000c40204983258c063f261516c704740a89e16cd943258c04064366d6b70474072439d03953258c0c41a78ff697047406254ade0923258c089a6a26769704740210f33ea903258c0066c62dc68704740644cb0ee8e3258c05ab2744f687047407c66a4398d3258c036ae7fd7677047400653831f8b3258c03cfb253d67704740242713b78a3258c01d1ec2f8697047409686d0f7893258c07cf8e8c3697047401a129c9f873258c0da53179579704740
  bbox:
  - -96.790822
  - 46.8781506
  - -96.7895188
  - 46.8789096
publishable: false
---

# 100006635 — Federal Building and U.S. Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1969-70 New Formalism Federal Building/Post Office (GSA substitute): single-story post-office workspace with mezzanine, 4-story office tower above eastern part, single-story black-granite section, tall colonnades, white quartz aggregate; NPS text/photos not digitized.

Chosen GERS `89613313-2dcc-4afc-a6c4-8eb40f144bd9` v2, area 5920.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: NPS not digitized (GSA fact-sheet substitute) + merged block footprint 5921m2; principal sections modelled. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79012313157895, 46.878392442105266), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.5m, total 17.0m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.4: "Tall colonnades, mezzanine and black-granite/white-quartz contrast weak; tower is a plain block on merged footprint." Stage-5 fix in `sculpt.py` `refine()`: tall S colonnade with entablature, mezzanine band, black-granite W cladding, and white-quartz tower fins with glazing panels. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
