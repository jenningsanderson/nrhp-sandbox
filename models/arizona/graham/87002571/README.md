---
nrhp_ref: '87002571'
name: Oddfellows Home
state: arizona
county: graham
city: Safford
address: 808 Eighth Ave.
gers_id: 3e5b211e-1f7b-43fc-ae8c-b3399d318790
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned City Hall Annex 31m south
lon: -109.71686127
lat: 32.83037758
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002571.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002571.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002571
sculpt: sculpt.py
anchor:
  lon: -109.71686127
  lat: 32.83037758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000b7634568df6d5bc002c985144d6a404021b2a3cce16d5bc0d949d8124d6a4040575238cce16d5bc08b9823754c6a4040d459773de26d5bc08b9823754c6a40403f9aa03ce26d5bc03916ca784a6a40409253e009e26d5bc03916ca784a6a4040c8f37409e26d5bc0e68d38094a6a4040ce99a37de26d5bc051ce61084a6a404039dacc7ce26d5bc07c9bfeec476a404051d77f42e26d5bc0115bd5ed476a404086771442e26d5bc0d057daf3466a4040dad42fc7e16d5bc06517b1f4466a40400f75c4c6e16d5bc029a3db5c466a4040f31fd26fdf6d5bc05322895e466a4040bd7f3d70df6d5bc094258458476a404029081edfde6d5bc029e55a59476a4040882760e0de6d5bc04a4d710b4c6a4040b7634568df6d5bc0b58d9a0a4c6a4040b7634568df6d5bc002c985144d6a4040
  bbox:
  - -109.7169489
  - 32.8302723
  - -109.716728
  - 32.8304773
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
    iteration continues; identity reassigned City Hall Annex 31m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002571 — Oddfellows Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1921 Tudor Revival brick with stone detail, 2 stories 45x75ft, gable with two cross gables wood shingle, plain boxed cornice, casement windows (10-light second story), double wood door in quoined stone arch, arched arcade with central oriel, stone belt courses; form+photo viewed, Text is resubmission only. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `3e5b211e-1f7b-43fc-ae8c-b3399d318790` v2, score 8.9, dist 31.1 m,
area 412.0 m², name 'Safford City Hall Annex', sources OpenStreetMap, Microsoft ML Buildings.
Safford City Hall Annex footprint 31m south (city-owned library/museum in 1987 form); identity_held, score<34, offset pattern + depth match
Anchor = footprint ring vertex-mean (-109.71686127, 32.83037758), never the NRHP point
(-109.71654378699998, 32.830691039000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.0×24.2 m block on footprint axes (u at 68.5°),
   gable_u roof, eave 6.8 m / total 9.6 m.
2. Openings/features: 5-bay front rhythm, 2 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (arcade),
   1 chimney(s), cornice band, crossgable; lettering not modelled.
5. Fix round (stage-5): shrunk to 75x45 ft; two perpendicular cross gables, attached arched arcade, central oriel, quoined arch door, stone belt courses; unevidenced chimney removed. Modelled block 22.9x13.7 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.55, 0.36, 0.29, 1] / roof [0.4, 0.34, 0.29, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002571 Oddfellows Home (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: arched arcade with central oriel is missing (posts detached), on a 26.0x24.2 m block (rectangle/footprint = 1.53; form 45x75 ft); identity held at score 8.9
footprintProblem: too-big

Evidence: 1921 Tudor Revival brick/stone, 2 storeys, gable with two cross gables, casements, quoined stone arch door, arched arcade/oriel, stone belt courses. Render cross-gables mush together, arcade arches absent, windows sparse, belt courses unreadable. Brick palette plausible. Detail: verify identity (Safford City Hall Annex footprint 31 m south) before investing in arcade detail.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: arched arcade/central oriel/quoined arch do not read, cross gables read as small roof pyramids, long wall largely blank; identity held at score 8.9
footprintProblem: too-big

Documented 75x45 ft two-storey massing and belt-course lines improve stage-3 and detached posts are gone. Tudor arcade/oriel identity and identity itself (City Hall Annex footprint 31 m south) remain unresolved; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
