---
nrhp_ref: '84002770'
name: Red River Valley University
state: north-dakota
county: Richland
city: Wahpeton
address: N. 6th St.
gers_id: ae7014ba-30d7-447a-b6dd-eb8d75edb1af
status: finished
held_reason: null
lon: -96.6081573
lat: 46.27405437272727
eave_height_m: 13.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002770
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
  lon: -96.6081573
  lat: 46.27405437272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000000e5bc4c1ef2658c089c1b2881723474097f9b3c4ef2658c0dd83c602152347406ded331df02658c072439d0315234740cd0c761ef02658c0a32996b613234740f618f6c5ef2658c0a32996b613234740ebf70ec8ef2658c0cdf6329b1123474021a17774ed2658c050792a9611234740b6604e75ed2658c0395101e61023474093beb5b8eb2658c0e652a6e210234740fefedeb7eb2658c0fd7acf921123474053060e68e92658c015bd9d8e11234740be463767e92658c0a38bf27112234740e322522ee82658c0e54c6e6f122347404e637b2de82658c0852a903413234740adca749ee72658c0f06ab93313234740844bc79ce72658c0ae75f39e142347400008b364e92658c001744ea2142347407769c361e92658c03bc8467b17234740226294b1eb2658c0b8454f80172347408da2bdb0eb2658c082a21e4718234740b044566ded2658c0d6a0794a1823474045042d6eed2658c00c44aa83172347400e5bc4c1ef2658c089c1b28817234740
  bbox:
  - -96.6084057
  - 46.2739528
  - -96.6078865
  - 46.2741788
publishable: true
---

# 84002770 — Red River Valley University

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Red River Valley University / Old Main, N 6th St, Wahpeton. Section 7 + Photos 1-3: 3.5-story red brick on battered quarry-faced sandstone basement, H-plan cross-gable roofs, five-story square bell tower centred on south facade with pyramidal hipped roof and main entry, rear hip apsidal projection, west circular stair tower conical roof, east octagonal tower, arched windows. Footprint named Old Main point-in, H-plan outline matches.

Chosen GERS `ae7014ba-30d7-447a-b6dd-eb8d75edb1af` v1, score 90.0, 0.0m from
NRHP point, 706.2m2, sources ['OpenStreetMap']. Identity: certain: point-in, Overture name Old Main, score 90.
Anchor = footprint ring vertex-mean (-96.6081573, 46.27405437272727), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.5m, total 24.0m. Eave 13.5m 3.5 stories, cross-gable ridge 17m, bell tower 24m from Photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
