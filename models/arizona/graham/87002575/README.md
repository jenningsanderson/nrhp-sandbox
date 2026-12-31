---
nrhp_ref: '87002575'
name: Packer, Alonzo Hamilton, House
state: arizona
county: graham
city: Safford
address: 1203 Central
gers_id: 66e1c03d-7ace-4f48-bbae-71ae6d7cded2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.71097724
lat: 32.82606235
eave_height_m: 3.6
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002575.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002575.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002575
sculpt: sculpt.py
anchor:
  lon: -109.71097724
  lat: 32.82606235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d01f3fc07f6d5bc0fe11e1babd694040c4263273816d5bc058152bb4bd694040f9c6c672816d5bc0ec78dd6cbd6940400b60cac0816d5bc0c3f92f6bbd694040b8616fbd816d5bc06b5e7aa0ba694040accd5a65816d5bc0001e51a1ba694040e26def64816d5bc09553f135ba69404042f2295b7f6d5bc0d00f7e3dba6940402ab05b5f7f6d5bc06ffbd467bd69404006c0d3bf7f6d5bc0467c2766bd694040d01f3fc07f6d5bc0fe11e1babd694040
  bbox:
  - -109.7110445
  - 32.8259952
  - -109.7108982
  - 32.8261026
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
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002575 — Packer, Alonzo Hamilton, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1892 Queen Anne painted brick 30x25ft, rolled hip roof wood shingle, plain boxed cornice, 1/1 windows under segmental arches, single-light central entry curvilinear leaded transom, full-front hip porch four Corinthian columns jigsaw balustrade, cast-stone quoins, diamond lattice attic vent; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `66e1c03d-7ace-4f48-bbae-71ae6d7cded2` v2, score 46.0, dist 12.8 m,
area 153.4 m², name 'Alonzo Hamilton Packer House', sources OpenStreetMap, Microsoft ML Buildings.
2 contributing; separate garage not modelled
Anchor = footprint ring vertex-mean (-109.71097724, 32.82606235), never the NRHP point
(-109.71105310899998, 32.82621486900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×16.2 m block on footprint axes (u at 30.5°),
   hip roof, eave 3.6 m / total 6.0 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (full),
   1 chimney(s), cornice band, vent; lettering not modelled.
5. Fix round (stage-5): shrunk to 30x25 ft; full-front hip porch on four columns with balustrade attached, segmental-arch windows, cast-stone quoins, diamond vent in front pediment; unevidenced chimney removed. Modelled block 9.1x7.6 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.78, 0.72, 0.64, 1] / roof [0.44, 0.38, 0.32, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002575 Packer, Alonzo Hamilton, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: full-front hip porch on four Corinthian columns is missing (posts detached, vent disc floating on roof) on a 16.4x16.2 m block for a 30x25 ft house (rectangle/footprint = 1.73)
footprintProblem: too-big

Evidence: 1892 Queen Anne painted brick, rolled hip roof, segmental-arch 1/1 windows, curvilinear leaded transom, full-front porch with jigsaw balustrade, cast-stone quoins, diamond lattice vent. Render is a squat hip slab with almost no openings on visible elevations. Painted-brick light palette plausible. Detail: porch, quoins, arch windows and vent placement all need work.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: full-front hip porch, balustrade and diamond vent do not read on visible elevations; block centred inside an oversized footprint
footprintProblem: too-big

Documented 30x25 ft size, rolled hip, segmental-arch windows and cast-stone quoins improve stage-3; floating vent disc gone. Four-column porch identity remains unverifiable in render; painted-brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
