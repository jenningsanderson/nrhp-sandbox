---
nrhp_ref: '87002559'
name: Brooks, Paul, House
state: arizona
county: graham
city: Safford
address: 1033 Fifth Ave.
gers_id: 33bfd78f-961a-461d-9f79-42092e51bd64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71230582
lat: 32.8278867
eave_height_m: 3.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002559
sculpt: sculpt.py
anchor:
  lon: -109.71230582
  lat: 32.8278867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000030968ede956d5bc038e3eab6fa6940407dff8b0c976d5bc0f7216fb9fa694040485ff70c976d5bc068af3e1efa69404053aef02e976d5bc068af3e1efa694040a7ac4b32976d5bc017957950f5694040cb85cabf966d5bc082d5a24ff56940402aa50cc1966d5bc07270e998f36940409c638a83956d5bc0b3316596f3694040b4a5587f956d5bc0c28476f3f9694040fbf5f9de956d5bc056444df4f969404030968ede956d5bc038e3eab6fa694040
  bbox:
  - -109.7123533
  - 32.8277462
  - -109.7122496
  - 32.827964
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002559 — Brooks, Paul, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1926 Tudor Revival brick, 45x20ft, steep hip/gable cross roof wood shingle, projecting eaves exposed rafters, 6/6 windows groups of two/four, recessed corner porch, shed dormers; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `33bfd78f-961a-461d-9f79-42092e51bd64` v2, score 46.6, dist 11.0 m,
area 209.7 m², name 'Paul Brooks House', sources OpenStreetMap, Microsoft ML Buildings.
Score >=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-109.71230582, 32.82788670), never the NRHP point
(-109.71247034599998, 32.82794322700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.1×9.7 m block on footprint axes (u at 89.8°),
   gable_v roof, eave 5.6 m / total 8.2 m.
2. Openings/features: 3-bay front rhythm, 2 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, dormer; lettering not modelled.
5. Fix round (stage-5): shrunk to 45x20 ft; steep cross-gabled roof (perpendicular cross axis, closed valley), grouped 6/6 windows, recessed corner porch attached, shed dormers, prominent chimney. Modelled block 13.7x6.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.6, 0.38, 0.3, 1] / roof [0.38, 0.32, 0.28, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002559 Brooks, Paul, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: 24.1x9.7 m two-storey-windowed block for a 45x20 ft house, with an open/broken roof valley and detached porch post
footprintProblem: too-big

Evidence: 1926 Tudor Revival brick, steep hip/gable cross roof, exposed rafters, grouped 6/6 windows, recessed corner porch, shed dormers; photo shows steep cross-gabled roof and prominent chimney. Render roof geometry is broken at the valley, dormers unreadable, chimney reduced to a thin pipe, windows stacked as a plain 2-storey rhythm. Footprint 209.7 m2 vs form c.84 m2. Detail: fix roof intersection first; grouped windows and corner porch missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: steep cross-gable, shed dormers and recessed corner porch do not read in the render — it reads as a plain steep gable block inside an oversized footprint
footprintProblem: too-big

Documented 45x20 ft size, grouped windows, prominent chimney and closed roof valley fix stage-3's broken valley/detached post. Tudor identity features remain token/absent on visible elevations; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
