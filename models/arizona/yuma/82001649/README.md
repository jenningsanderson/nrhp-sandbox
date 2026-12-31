---
nrhp_ref: '82001649'
name: Norton House
state: arizona
county: yuma
city: Yuma
address: 226 S. 1st Ave.
gers_id: de078c28-a676-482b-b6ec-833397bf5d48
overture_version: 2
status: held
held_reason: assumptive identity
lon: -114.62114668
lat: 32.72281102
eave_height_m: 3.66
total_height_m: 3.74
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001649.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001649.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001649
sculpt: sculpt.py
anchor:
  lon: -114.62114668
  lat: 32.72281102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003d93a23ac2a75cc0bb511a20875c40401a19e42ec2a75cc0222933ef825c4040514f1f81bfa75cc0abde2b04835c40403f29498dbfa75cc0d9c6e935875c40403d93a23ac2a75cc0bb511a20875c4040
  bbox:
  - -114.6212298
  - 32.7227458
  - -114.6210635
  - 32.7228763
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive identity
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001649 — Norton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

c.1894 one-story adobe, rectangular 40x35ft, original 12ft walls, exterior plaster removed exposing adobe, truncated hip replaced by flat roof in 1970s rehab, front/rear porches removed, main entry pair of French doors to central hall, discrete facade openings. Photo: east elevation. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `de078c28-a676-482b-b6ec-833397bf5d48` v2, score 34.4, dist 5.6 m,
area 216.6 m², height 5.5511298179626465, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
score>=34 nearest; footprint 16x14m larger than 40x35ft core (additions/porch footprint), modelled core inset within it.
Anchor = footprint ring vertex-mean (-114.62114668, 32.72281102), never the NRHP point [-114.62104009299998, 32.72292204300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.2×15.3 m frame (u at -89.0°, front E at +v);
   modelled main mass u -5.9..5.9, v -5.8..6.9 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Modelled core resized to documented 40x35 ft (12.19x10.67 m, front-aligned within oversize footprint); undocumented parapet band removed, flat roof with thin coping only.

Heights eave 3.66 m / total 3.95 m from nomination dimensions, story count and
photo proportion. Palette wall [0.72, 0.58, 0.42, 1], roof [0.5, 0.46, 0.42, 1], texture adobe.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001649 Norton House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Footprint (16x14 m, 217 m2) is larger than documented 40x35 ft core; modelled depth remains too deep and flat-roof parapet band is not documented
footprintProblem: too-big

## Critique
Flat replacement roof, 12 ft wall height, central French-door entry flanked by tall windows, and exposed-adobe palette match evidence/photo. Removed porches correctly absent. Side/rear openings are inferred rhythm only.

## Regression / detail check
Regular tall openings, no spurious chimney/dormer/signage. Footprint includes additions/porch area, so fit is inset-core rather than exact.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: documented core is a front-aligned subset of the oversize 217 m2 footprint; side/rear openings inferred
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Core resized to documented 40x35 ft, undocumented parapet band removed leaving flat roof/thin coping, 12 ft walls, central French doors flanked by tall windows, exposed-adobe palette, removed porches correctly absent.

Regression/detail check: Vs stage-3: size/parapet correction only; no porch/chimney invented, facade openings regular.
