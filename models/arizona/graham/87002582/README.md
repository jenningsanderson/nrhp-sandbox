---
nrhp_ref: '87002582'
name: Welker, James R., House
state: arizona
county: graham
city: Safford
address: 1127 Central
gers_id: 291e90fe-0c5c-48e2-bb6a-b4b07dfa2517
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 25.4m south
lon: -109.71094404
lat: 32.82650548
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002582
sculpt: sculpt.py
anchor:
  lon: -109.71094404
  lat: 32.82650548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d7f9b7cb7e6d5bc067edb60bcd694040dbc424b7816d5bc014ef5b08cd69404047054eb6816d5bc063505c44ca694040170e8464816d5bc063505c44ca694040170e8464816d5bc057ea5910ca6940402920ed7f806d5bc0eca93011ca6940402920ed7f806d5bc01cd2a8c0c9694040e88f1fe07f6d5bc0b1917fc1c9694040e88f1fe07f6d5bc004ecfe0cca694040f59c99057f6d5bc02d6bac0eca694040bffc04067f6d5bc0d305065acb694040423ae1ca7e6d5bc0d305065acb694040d7f9b7cb7e6d5bc067edb60bcd694040
  bbox:
  - -109.7110422
  - 32.8264695
  - -109.7108638
  - 32.82657
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity reassigned named 25.4m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002582 — Welker, James R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1915 Queen Anne Transitional brick/rusticated cast stone 45x30ft, hip roof with dormers asphalt, plain boxed cornice, 1/1 and bay window with leaded glass, single-light door, full-front hip porch three round columns, brick chimney; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `291e90fe-0c5c-48e2-bb6a-b4b07dfa2517` v2, score 30.8, dist 25.4 m,
area 164.2 m², name 'James R. Welker House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 25.4m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean (-109.71094404, 32.82650548), never the NRHP point
(-109.71093782499997, 32.82679996500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.9×12.6 m block on footprint axes (u at 9.3°),
   hip roof, eave 3.6 m / total 6.2 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   1 chimney(s), cornice band, dormer; lettering not modelled.
5. Fix round (stage-5): shrunk to 45x30 ft; full-front hip porch on three round columns attached, two front dormers, projecting bay window, brick chimney. Modelled block 13.7x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.6, 0.38, 0.3, 1] / roof [0.42, 0.36, 0.3, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002582 Welker, James R., House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: full-front hip porch on three round columns, dormers and bay window are missing (posts detached) on a squat 17.9x12.6 m hip block (form 45x30 ft); identity held
footprintProblem: too-big

Evidence: 1915 Queen Anne Transitional brick/cast stone, hip roof with dormers, 1/1 and leaded bay window, full-front porch, brick chimney; photo shows dormer and porch. Render roof is too shallow, dormer/bay absent, openings sparse. Brick palette plausible. Detail: dormer silhouette and porch attachment first.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: dormers read as tiny roof pyramids, bay window and full-front porch do not read on visible elevations; identity held (named footprint 25.4 m south)
footprintProblem: too-big

Documented 45x30 ft hip massing and brick chimney improve stage-3, detached posts gone. Porch on three round columns, dormer silhouette and leaded bay remain token/unverifiable; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
