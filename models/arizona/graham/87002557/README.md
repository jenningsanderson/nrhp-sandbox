---
nrhp_ref: '87002557'
name: Arizona Bank and Trust
state: arizona
county: graham
city: Safford
address: 429 Main
gers_id: 96bf5f98-629f-4040-82a8-312560b7aa75
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.7123486
lat: 32.83304784
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002557
sculpt: sculpt.py
anchor:
  lon: -109.7123486
  lat: 32.83304784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e22021ca976d5bc0f93482e8a46a4040e82510c0976d5bc0e67228e89b6a40402ad6ba1e966d5bc00ff2d5e99b6a40409b32dc25966d5bc04c33ddeba46a4040e22021ca976d5bc0f93482e8a46a4040
  bbox:
  - -109.7123895
  - 32.8328829
  - -109.7122876
  - 32.833158
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002557 — Arizona Bank and Trust

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1920 Neo-Classical Revival commercial, brick 30x90ft, flat roof flat parapet, terra-cotta engaged columns and entablature, three-bay storefront, second-story windows with terra-cotta trim; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `96bf5f98-629f-4040-82a8-312560b7aa75` v2, score 63.1, dist 1.9 m,
area 283.7 m², name '5th and Main Professional Suites', sources OpenStreetMap.
current name 5th and Main Professional Suites at NRHP point
Anchor = footprint ring vertex-mean (-109.71234860, 32.83304784), never the NRHP point
(-109.71239482699997, 32.83317391000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.4×9.4 m block on footprint axes (u at -89.6°),
   flat roof, eave 7.6 m / total 8.4 m.
2. Openings/features: 3-bay front rhythm, 2 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (none),
   0 chimney(s), cornice band, parapet; lettering not modelled.
5. Fix round (stage-5): three-bay storefront with terra-cotta engaged columns and entablature on modelled front wall; upper windows regularised. Modelled block 30.4x9.4 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.62, 0.42, 0.34, 1] / roof [0.4, 0.4, 0.42, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002557 Arizona Bank and Trust (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: the documented three-bay storefront with terra-cotta engaged columns/entablature is missing; long elevation has only sparse upper windows
footprintProblem: none

Evidence: 1920 Neo-Classical Revival brick, 30x90 ft, flat roof/parapet, terra-cotta engaged Ionic columns and entablature, three-bay storefront. Massing 30.4x9.4 m and flat parapet fit form and footprint well (rectangle/footprint = 1.01). Openings/features do not: no storefront glazing, columns or entablature readable, cornice band breaks across roof edge. Brick palette plausible. Detail: rebuild front bays; no chimney/signage expected to invent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: three-bay storefront reads as a two-opening token at the short end; terra-cotta engaged columns/entablature unreadable and long elevation windows sparse/irregular
footprintProblem: none

Flat-roof massing and footprint fit remain the tranche's best (30.4x9.4 m). Storefront glazing/columns must carry the Neo-Classical Revival identity and do not yet; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
