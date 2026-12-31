---
nrhp_ref: '79003726'
name: Lewis House
state: north-dakota
county: Cass
city: Fargo
address: 1002 3rd Ave., S.
gers_id: bfa53766-5694-48f9-8a74-62deef0d168b
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Palladian/balcony/dormer
  fixes on front not legible from side; visible windows sparse X forms, plain gabled block.
lon: -96.794832875
lat: 46.8713358
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003726
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Palladian/balcony/dormer
    fixes on front not legible from side; visible windows sparse X forms, plain gabled block.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.794832875
  lat: 46.8713358
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000293c6876dd3258c066bd18ca896f4740bd68345edf3258c01920d1048a6f47408208cc9edf3258c01b18d412866f4740b83b6bb7dd3258c068b51bd8856f4740293c6876dd3258c066bd18ca896f4740
  bbox:
  - -96.7948987
  - 46.8712721
  - -96.794767
  - 46.8713995
publishable: false
---

# 79003726 — Lewis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Lewis House: 2.5-story light frame house, front gable with Palladian window in tympanum, paired double windows with transoms, porthole window, dentiled cornices, full-width porch with columns and balcony balustrade, rounded dormer bays; photo viewed.

Chosen GERS `bfa53766-5694-48f9-8a74-62deef0d168b` v1, area 119.5m2, sources ['OpenStreetMap'].
Identity: held: reassigned to named Lewis House footprint 116m E; point-in unnamed footprint rejected (named identity convergence). Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.794832875, 46.8713358), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.6m. Front face: N.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.9: "Palladian tympanum window, balcony balustrade, dentiled cornices and rounded dormer bays weak/absent." Stage-5 fix in `sculpt.py` `refine()`: Palladian tympanum flank windows with surround, dentil brackets on three eaves, rounded dormer bays with conical caps, and strengthened balcony balustrade. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
