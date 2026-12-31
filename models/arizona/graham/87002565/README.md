---
nrhp_ref: '87002565'
name: Davis, William Charles, House
state: arizona
county: graham
city: Safford
address: 301 Eleventh St.
gers_id: 73405449-c1f7-4384-9bd3-7beaaad812b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 34.7m south (Safford point offset)
lon: -109.71031759
lat: 32.82729046
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002565
sculpt: sculpt.py
anchor:
  lon: -109.71031759
  lat: 32.82729046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a19229d5746d5bc00d8e9257e76940404025f8f0766d5bc0608ced5ae7694040340411f3766d5bc0685bcd3ae36940405e9d6340766d5bc03edc1f39e369404029fdce40766d5bc08632f90be26940405fd1add7746d5bc0c8f37409e2694040a19229d5746d5bc00d8e9257e7694040
  bbox:
  - -109.7103851
  - 32.8272106
  - -109.7102559
  - 32.8273729
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity reassigned named 34.7m south (Safford point offset)
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002565 — Davis, William Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1915 Queen Anne wood frame clapboard 40x25ft, gabled hip with gable, hexagonal asphalt shingle, projecting eaves curved rafters, two three-bay 1/1 windows, recessed corner porch single Tuscan column, diamond/round patterned shingles in pediment; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `73405449-c1f7-4384-9bd3-7beaaad812b4` v2, score 24.8, dist 34.7 m,
area 199.6 m², name 'William Charles Davis House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 34.7m south of NRHP point chosen over nearer unnamed houses; identity_held name convergence
Anchor = footprint ring vertex-mean (-109.71031759, 32.82729046), never the NRHP point
(-109.71055159199994, 32.82765286000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×12.2 m block on footprint axes (u at -89.5°),
   hip roof, eave 3.4 m / total 6.0 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, no extra feature; lettering not modelled.
5. Fix round (stage-5): shrunk to 40x25 ft; front pediment with patterned-shingle disc, two three-bay window groups, recessed corner porch on single Tuscan column; unevidenced chimney removed. Modelled block 12.2x7.6 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.8, 0.74, 0.62, 1] / roof [0.45, 0.4, 0.35, 1], texture wood, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002565 Davis, William Charles, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: front gable pediment with patterned shingles and three-bay windows are missing, and porch posts float detached beside a side porch slab; 18.0x12.2 m for 40x25 ft
footprintProblem: too-big

Evidence: 1915 Queen Anne clapboard, gabled hip, projecting eaves, two three-bay 1/1 windows, recessed corner porch with single Tuscan column, diamond/round shingles in pediment; identity held (named footprint 34.7 m south). Render is a generic hip block with side slab porch. Palette plausible. Detail: single-column corner porch, not a colonnade; bay windows and pediment are the identity features.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: patterned-shingle pediment is a small disc and the two three-bay window groups do not read; identity held (named footprint 34.7 m south)
footprintProblem: too-big

Documented size, hip roof and recessed corner porch on a single Tuscan column (attached, correctly not a colonnade) improve stage-3. Bay-window/pediment identity remains weak; clapboard palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
