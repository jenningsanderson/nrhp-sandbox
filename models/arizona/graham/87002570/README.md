---
nrhp_ref: '87002570'
name: O'Brien, Mathew, House
state: arizona
county: graham
city: Safford
address: 615 First Ave.
gers_id: eb4c3c4c-c451-4028-ae64-de0dd3946d30
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 34.6m south
lon: -109.70733633
lat: 32.8324893
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002570
sculpt: sculpt.py
anchor:
  lon: -109.70733633
  lat: 32.8324893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008ff8bab1456d5bc0c83c974e906a4040887a66ee466d5bc0877b1b51906a40407c597ff0466d5bc0941ba08f8d6a4040f419506f466d5bc0ff5bc98e8d6a4040be79bb6f466d5bc0839c418d8c6a40408ab78432436d5bc0715f62878c6a4040f5f7ad31436d5bc0a5e2b5018e6a4040fca078df426d5bc01123df008e6a40409c8136de426d5bc0bc32b962906a4040adcfe682446d5bc00f311466906a4040adcfe682446d5bc0f2176998906a40408ff8bab1456d5bc01b97169a906a40408ff8bab1456d5bc0c83c974e906a4040
  bbox:
  - -109.7074548
  - 32.8324136
  - -109.7072063
  - 32.8325379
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
    iteration continues; identity reassigned named 34.6m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002570 — O'Brien, Mathew, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1920s Western Colonial Revival wood frame stucco 30x55ft, hip with cross gable asphalt, projecting eaves exposed rafters, 9/1 windows in groups of three, four-light central door, full-front gable porch on heavy square stucco columns with triangular knee braces, central gable wood vent, stucco-covered exterior brick chimneys; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `eb4c3c4c-c451-4028-ae64-de0dd3946d30` v2, score 21.6, dist 34.6 m,
area 285.3 m², name "Mathew O'Brien House", sources OpenStreetMap, Microsoft ML Buildings.
named footprint 34.6m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean (-109.70733633, 32.83248930), never the NRHP point
(-109.70732475499995, 32.83285099700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.2×13.7 m block on footprint axes (u at -0.1°),
   hip roof, eave 3.6 m / total 6.2 m.
2. Openings/features: 5-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   2 chimney(s), cornice band, vent; lettering not modelled.
5. Fix round (stage-5): shrunk to 55x30 ft; full-front gable porch on heavy square stucco piers with knee braces attached, triple 9/1 window groups, pediment vent, exterior stucco chimneys. Modelled block 16.8x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.82, 0.76, 0.66, 1] / roof [0.42, 0.36, 0.3, 1], texture stucco, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002570 O'Brien, Mathew, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/1/3/2 = 2.00
Verdict: HELD
Largest discrepancy: full-front gable porch on heavy square stucco columns is missing entirely — columns float detached metres from a squat 23.2x13.7 m hip slab (form 30x55 ft); identity held
footprintProblem: too-big

Evidence: 1920s Western Colonial Revival stucco, hip with cross gable, grouped 9/1 windows, four-light central door, full-front porch with knee braces, central gable vent, stucco chimneys. Render shows none of the porch/cross-gable/vent identity. Palette plausible. Detail: porch is the largest feature and must be attached and gabled; window groups of three missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: full-front gable porch/triple 9/1 groups do not read on visible elevations and stucco chimneys are oversized; identity held (named footprint 34.6 m south)
footprintProblem: too-big

Documented 55x30 ft size and attached porch piers fix the floating columns. Porch with knee braces, pediment vent and window groups remain unverifiable/token in render; stucco palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
