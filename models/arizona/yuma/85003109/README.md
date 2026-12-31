---
nrhp_ref: '85003109'
name: US Post Office--Yuma Main
state: arizona
county: yuma
city: Yuma
address: 370 W. Third St.
gers_id: 11e53fd8-16e7-4319-85ac-64173f418a1b
overture_version: 3
status: held
held_reason: identity paired decision with Lee Hotel
lon: -114.61819893
lat: 32.7214713
eave_height_m: 7.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003109
sculpt: sculpt.py
anchor:
  lon: -114.61819893
  lat: 32.7214713
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001d75745c8da75cc0daa040e9555c4040b7da79d18da75cc04dcd2f945d5c4040ccbf4cca93a75cc0a78efa905c5c40407f3caa5093a75cc0870442a1545c40401d75745c8da75cc0daa040e9555c4040
  bbox:
  - -114.6183954
  - 32.7213327
  - -114.618003
  - 32.7216058
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity paired decision with Lee Hotel
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003109 — US Post Office--Yuma Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Two-story Spanish Colonial Revival / Beaux-Arts post office, tile hipped roof, front entrance defined by six-column loggia with Corinthian capitals and accentuated arch voussoirs, granite steps (six flights noted), tile covered with terra cotta and carved tufa stone, full basement, light well, inscription band over loggia. Photo: five-arch loggia, upper rectangular windows, tile roof. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `11e53fd8-16e7-4319-85ac-64173f418a1b` v3, score 32.2, dist 7.8 m,
area 907.4 m², height 9.382539749145508, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Gowan Company.
identity_held: two candidates 7.3/7.8m; 7874d009 (h7.2, 780m2) assigned to Lee Hotel by size, this takes 11e53fd8 Gowan Company footprint (907m2, h9.4) by height/loggia-front convergence.
Anchor = footprint ring vertex-mean (-114.61819893, 32.72147130), never the NRHP point [-114.61793544099999, 32.721330059000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.3×26.9 m frame (u at 185.7°, front S at +v);
   modelled main mass u -16.1..16.1, v -11.9..12.3 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Loggia narrowed from near-full 32 m front to a central open five-arch portion (six columns, arches between them, recessed entry behind, podium/steps central); flanking front windows restored and inscription band added above loggia (lettering not modelled).

Heights eave 7.6 m / total 9.5 m from nomination dimensions, story count and
photo proportion. Palette wall [0.83, 0.76, 0.65, 1], roof [0.63, 0.33, 0.25, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 85003109 US Post Office--Yuma Main

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Six-column loggia spans nearly full 32 m front as flat arched windows rather than an open five-arch loggia portion; inscription band absent (lettering not modelled)
footprintProblem: none

## Critique
Two-story tile-hipped block, five arched loggia openings, six columns, entablature, raised podium/basement and granite steps, upper rectangular windows and stucco/tufa palette match photo/nomination. Identity_held: Gowan Company footprint chosen by height/loggia convergence over Lee Hotel candidate.

## Regression / detail check
Arch/column rhythm regular and counts correct; no spurious chimney/dormer. Corinthian capitals/voussoirs not legible at scale.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: identity is height/loggia convergence on Gowan footprint and loggia may now read narrow; inscription band blank
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Loggia narrowed to central open five-arch portion with six columns, recessed entry, podium/steps, flanking front windows and inscription band (lettering not modelled); tile hip roof, entablature and stucco/tufa palette match photo.

Regression/detail check: Vs stage-3: loggia/inscription corrections; arches regular, columns not over-complicated, no lettering invented.
