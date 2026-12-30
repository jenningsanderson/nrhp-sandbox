---
nrhp_ref: '77001017'
name: St. Mary's Catholic Church
state: north-dakota
county: Billings
city: Medora
address: 4th St. and 3rd Ave.
gers_id: 50382ff0-c74b-4377-b684-70c753bb7c85
status: finished
held_reason: null
lon: -103.5226787
lat: 46.91456372
eave_height_m: 4.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001017
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.5226787
  lat: 46.91456372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a82dbf1d72e159c0b70254820f754740d2ac6c1f72e159c0989bb9d1117547400bfec8be75e159c0865edacb11754740e27e1bbd75e159c0a5c5747c0f754740a82dbf1d72e159c0b70254820f754740
  bbox:
  - -103.5228116
  - 46.9145351
  - -103.5225901
  - 46.9146063
publishable: true
---

# 77001017 — St. Mary's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

24x50ft 1-story yellow-brick church, common bond, brick foundation, 3-course water table; open wooden belfry straddling facade end of gabled roof, corner posts, pyramidal roof with cross, wood shingles, broad fascia; four 6/6 lancet-arch windows each side, cornerstone right of door, rear chimney, small sacristy. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `50382ff0-c74b-4377-b684-70c753bb7c85` v3, score 57.8, dist 7.2m,
area 132.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain by name: name-sim 1.00 'St. Mary's Catholic Church', score 57.8, 132.3m2 vs nomination 24x50ft; heritage-center footprint at point rejected.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.5226787, 46.91456372), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.4m, total 10.2m. Eave 4.4m; gable ridge 7.4m; belfry/cross total 10.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
