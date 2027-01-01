---
nrhp_ref: 916
name: First National Bank Building
state: colorado
county: routt
city: Steamboat Springs
address: 803-807 Lincoln Ave., and 57 1/2 8th St.
gers_id: 0d762742-03d9-42d7-8ad7-5feaeaf9ed59
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.8351062
lat: 40.4859838
eave_height_m: 7.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001624
sculpt: sculpt.py
anchor:
  lon: -106.8351062
  lat: 40.4859838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000916456EF70B55AC0DC44D2133B3E44407095271076B55AC0C30DF8FC303E44405A7336D373B55AC0E81D5D5B2E3E44407A4265B26EB55AC001553772383E4440916456EF70B55AC0DC44D2133B3E4440
  bbox:
  - -106.835331
  - 40.4857897
  - -106.8348814
  - 40.4861779
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001624 — First National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1905 nearly square two-story Romanesque Revival, overall with 1-story rear addition 50x140ft; first story rock-faced beige sandstone, second red brick with sandstone quoins, flat asphalt roof brick parapet corbelled entablature, central recessed semicircular-arch north entry with carved sign block, tall windows.

## Match decision

score90 point-in-footprint margin56.4; 43.2x14.6m footprint matches 140x50ft overall incl rear addition; next candidate adjacent row rejected.
Chosen GERS `0d762742-03d9-42d7-8ad7-5feaeaf9ed59` v1, score 90.0, dist 0.0 m,
area 632 m², margin 56.4, sources OpenStreetMap, Overture height None, name 'Steamboat Art Museum', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.8351062, 40.4859838), never the NRHP point [-106.83512922399996, 40.48597480700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.2×14.6 m block (u at 52.1°, front +v), flat roof, 2 stories.
2. Openings/features: 5 front/back bays, 8 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.6 m / total 8.1 m — two-story commercial form/photo proportion; parapet above eave.
Gaps/inference: rear 1-story addition not separately massed (footprint is overall rectangle); stone/brick storey split shown by band only. Mapillary not used.

## Judge reviews

# Independent judge — 00001624 First National Bank Building (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/3 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: nearly-square 2-story bank + low rear addition reads as one long 2-story slab; central semicircular-arch entry, carved sign block, corbelled parapet and stone/brick storey split barely legible, windows tiny/sparse
footprintProblem: oversize-merged — overall 50x140ft footprint includes 1-story rear addition modelled at full 2-story height
