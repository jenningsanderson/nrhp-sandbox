---
nrhp_ref: '86001138'
name: Elk's Lodge No. 468
state: arizona
county: mohave
city: Kingman
address: Fourth and Oak Sts.
gers_id: 58ed4384-1f75-46ec-958d-c210c4cae00d
overture_version: 2
status: finished
held_reason: null
lon: -114.05312955
lat: 35.19086172
eave_height_m: 7.6
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001138
sculpt: sculpt.py
anchor:
  lon: -114.05312955
  lat: 35.19086172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000035913e5269835cc05b23827170984140a6327b8f69835cc0996148f36c9841408c48b9a063835cc0bd6b75de6b9841401ba77c6363835cc014ed855d6f98414035913e5269835cc05b23827170984140
  bbox:
  - -114.0533179
  - 35.1907919
  - -114.0529412
  - 35.1909315
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001138 — Elk's Lodge No. 468

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1903-04/1913 Elks Lodge Richardsonian Romanesque influence, 2 stories+basement 95x35ft rusticated cut stone rubble foundation, flat roof hipped at eaves shingles open eaves, all windows round-arched keystone multi-paned, entry inside brick/concrete arcade central round-arched double door, second-story enclosed frame porch 1/1 windows, sill-high belt course. Form read; photo page truncated in render, form description used.

## Match decision

Chosen GERS `58ed4384-1f75-46ec-958d-c210c4cae00d` v2, score 90.0, dist 0.0 m,
area 393.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score90 dist0 area393.2m2; margin 60.4.
Anchor = footprint ring vertex-mean (-114.05312955, 35.19086172), never the NRHP point
(-114.05311513199996, 35.19084191800005). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.2×11.9 m block on footprint axes (u at -6.3°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): full pitched hip replaced by flat roof field with shallow hipped eave skirt and cornice, rusticated stone coursing, open eaves, round-arched keystone rhythm both floors. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 7.6 m / total 8.35 m from form stories + photo proportion.
Palette wall [0.58, 0.52, 0.46, 1] / roof [0.46, 0.43, 0.4, 1] / accent [0.32, 0.28, 0.24, 1], texture stone, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 86001138 Elk's Lodge No. 468 (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: flat roof hipped at eaves reads as a full pitched hip roof
footprintProblem: none

## Critique
Long 95x35 ft stone massing, round-arched keystone windows, belt course, arcade entry and enclosed second-story porch are well captured; window regularity good. Rusticated stone is plain tan and roof form is the main silhouette error. Photo page truncated; form-based.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: rusticated stone coursing is stripe-like and photo evidence was truncated/form-based
footprintProblem: none

### Critique
Full pitched hip replaced by a flat roof field with shallow hipped eave skirt and cornice, rusticated coursing, open eaves and round-arched keystone rhythm on both floors now match the documented 95x35 ft stone lodge. Long massing, belt course, arcade entry and enclosed second-story porch were already well captured; point-in score-90 footprint is strong.

### Regression / detail check
Vs stage-3: roof silhouette corrected, arched windows regular, no overlapping regression. Coursing bands are documented stonework, if simplified; no signage/statue issue.
