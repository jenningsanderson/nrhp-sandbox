---
nrhp_ref: '87002576'
name: Ridgeway, David, House
state: arizona
county: graham
city: Safford
address: 928 Central
gers_id: 0a6a0fcc-5a88-4505-8f31-a511bdc5ee22
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71154552
lat: 32.82928236
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002576
sculpt: sculpt.py
anchor:
  lon: -109.71154552
  lat: 32.82928236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000dd4731c896d5bc05d67e844276a404012a27c418b6d5bc08deb843c276a40405f84df3c8b6d5bc0dc943ce8236a40405bb6d617896d5bc0ac10a0f0236a40400dd4731c896d5bc05d67e844276a4040
  bbox:
  - -109.7116245
  - 32.8292208
  - -109.7114925
  - 32.8293234
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002576 — Ridgeway, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1905 Queen Anne cut stone 40ft wide, gable roof asphalt boxed cornice, double windows each side of entry with transom, open porch turned wood posts shed roof, decorative wood pediment; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `0a6a0fcc-5a88-4505-8f31-a511bdc5ee22` v2, score 43.8, dist 13.7 m,
area 137.5 m², name 'David Ridgeway House', sources OpenStreetMap, Microsoft ML Buildings.
Score >=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-109.71154552, 32.82928236), never the NRHP point
(-109.71175520799994, 32.82937902200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.3×11.2 m block on footprint axes (u at 0.5°),
   gable_v roof, eave 3.6 m / total 6.4 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, no extra feature; lettering not modelled.
5. Fix round (stage-5): attached open porch shed roof on five turned posts within porch span; decorative pediment over porch; double windows each side of entry. Modelled block 12.3x11.2 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.68, 0.6, 0.5, 1] / roof [0.42, 0.37, 0.31, 1], texture stone, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002576 Ridgeway, David, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: open porch on turned posts with shed roof and decorative wood pediment is not built — posts float detached from the gable block
footprintProblem: none

Evidence: 1905 Queen Anne cut stone, 40 ft wide, gable roof, double windows each side of entry with transom, open porch, decorative pediment. Gable massing 12.3x11.2 m and footprint fit (rectangle/footprint = 1.00) are among the tranche's better fits; window rhythm regular. Stone palette plausible. Detail: attach porch/shed roof, add pediment and entry transom; chimney present.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: attached porch is only glimpsed at the end elevation and decorative pediment/entry transom remain token
footprintProblem: none

Gable massing, footprint fit, chimney and double-window rhythm are sound and detached posts are gone. Still below pass: porch shed roof on turned posts and pediment need to read clearly; cut-stone palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
