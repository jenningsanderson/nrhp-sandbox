---
nrhp_ref: '12000881'
name: Wilson, Woodrow, School
state: north-dakota
county: Cass
city: Fargo
address: 315 N. University Dr.
gers_id: ab98b60f-2cf6-4854-817d-ef902100337f
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Limestone trim/cornice
  on far front; visible elevations sparse X windows and plain brick block, symmetrical 3-bay front not
  legible.
lon: -96.7977152888889
lat: 46.87998334444444
eave_height_m: 12.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000881
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Limestone trim/cornice
    on far front; visible elevations sparse X windows and plain brick block, symmetrical 3-bay front not
    legible.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.7977152888889
  lat: 46.87998334444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000006afbb20f0d3358c0b5ba41599d704740a09b470f0d3358c0f59d5f94a07047405f5331df0b3358c0f59d5f94a070474095f3c5de0b3358c086afaf75a97047404165fcfb0c3358c0c7702b73a9704740a0843efd0c3358c03826d588aa70474021c77b7a113358c04963b48eaa70474044413a86113358c0575c1c959b704740ca1af5100d3358c0b05f668e9b7047406afbb20f0d3358c0b5ba41599d704740
  bbox:
  - -96.7979446
  - 46.8797472
  - -96.7975995
  - 46.880205
publishable: false
---

# 12000881 — Wilson, Woodrow, School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1917 Collegiate Gothic school, 3 stories, reddish wire-cut Flemish-bond brick, creamy limestone coved cornice/belt courses and entrance ornament, flat parapet, symmetrical west front in 3 bays with two entrances, tall classroom windows; Section 7 + drawings viewed.

Chosen GERS `ab98b60f-2cf6-4854-817d-ef902100337f` v1, area 1212.1m2, sources ['OpenStreetMap'].
Identity: held: reassigned to named Woodrow Apartments west (historic school) footprint, GIS point ~85m N in housing; east footprint is new apartment wing, excluded. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.7977152888889, 46.87998334444444), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 13.2m. Front face: W.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.7: "Creamy limestone coved cornice/belt courses, two entrances and symmetrical 3-bay west front weak." Stage-5 fix in `sculpt.py` `refine()`: creamy limestone belt courses and stacked coved cornice on the W front, 3-bay pilasters, and two arched entrances with steps. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
