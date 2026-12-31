---
nrhp_ref: '87001791'
name: Noonan, Walter T., House
state: north-dakota
county: Dickey
city: Oakes
address: 215 S. Seventh St.
gers_id: 7cd924e8-282c-45d2-bfbf-d2707cf722eb
status: finished
held_reason: null
lon: -98.091026975
lat: 46.13611805
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001791
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 4
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.091026975
  lat: 46.13611805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ba17ce6d18558c035046cac691147408983dfe1d18558c080a378f06e114740c305eaded48558c0fd2081f56e1147404083f2e3d48558c0b28174b1691147403ba17ce6d18558c035046cac69114740
  bbox:
  - -98.0911188
  - 46.1360374
  - -98.0909352
  - 46.1361987
publishable: true
---

# 87001791 — Noonan, Walter T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1924 Mediterranean 2.5-story stucco house facing east, broad overhanging eaves, clay tile hipped roof, four hipped dormers, two tall stucco chimneys with paired tile pots, terra-cotta panels/course, brick surrounds, single-story solarium south, raised brick piazza east/south with piers/iron railing, 9/1 windows. Garage excluded. Photo viewed.

Chosen GERS `7cd924e8-282c-45d2-bfbf-d2707cf722eb` v2, score 0.0, dist 900.0m,
area 270.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: named 'Noonan House Bed & Breakfast' GERS at 215 S Seventh; GIS point erroneous; held.
Status: held pending judge. Held: reassigned to named Noonan House footprint at true address; NRHP GIS point ~900m south rejected, held.
Anchor = footprint ring vertex-mean (-98.091026975, 46.13611805), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.6m, total 10.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
