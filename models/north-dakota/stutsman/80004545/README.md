---
nrhp_ref: '80004545'
name: Dickey, Alfred E., Free Library
state: north-dakota
county: Stutsman
city: Jamestown
address: 105 3rd St., SE
gers_id: 4f05c1ea-c298-4afc-ac1b-af0e11b81cee
status: finished
held_reason: null
lon: -98.707977225
lat: 46.90656393333333
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004545
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.707977225
  lat: 46.90656393333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007d03386252ad58c006c6b0790b744740052c5ed152ad58c0b3c755760b7447404df2c8c452ad58c0ba34d99a08744740f5b2374250ad58c0ae2afbae087447406c14483f50ad58c0ea002d0208744740d82c978d4ead58c0ccb96f100874474061cb86904ead58c090e33dbd087447406ede38294cad58c084d95fd1087447402618ce354cad58c07d6cdcac0b744740d9edb3ca4cad58c000efd3a70b7447407fea69d14cad58c053e7f6370d744740ee5f596952ad58c059bed3090d7447407d03386252ad58c006c6b0790b744740
  bbox:
  - -98.7081798
  - 46.9064944
  - -98.7077735
  - 46.9066534
publishable: true
---

# 80004545 — Dickey, Alfred E., Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Alfred E. Dickey Free Library (1919), First Ave & Third St, Jamestown. Section 7 + Text Photos 1-5 (Photos PDF not digitized): single-story brick Prairie School, horizontal emphasis, central projecting front bay full height crowned by decorated parapet, brick pilasters, stained-glass ribbon windows in terra-cotta surrounds, terra-cotta stringcourse/cornice, three brick stringcourses, side ribbon windows taller than front, basement double-sash, 1972 brick rear addition. South (front) facade photo. Point-in footprint chosen; Overture-named 'Alfred Dickey Library' footprint 51m east rejected (address/point convergence west).

Chosen GERS `4f05c1ea-c298-4afc-ac1b-af0e11b81cee` v2, score 90.0, 0.0m from
NRHP point, 453.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint at First/Third; named footprint east rejected as misplaced POI.
Anchor = footprint ring vertex-mean (-98.707977225, 46.90656393333333), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 7.4m. Eave 6.4m single tall story + raised basement, parapet 7.4m from photo; Overture height 6.28m corroborates.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
