---
nrhp_ref: '87002585'
name: Wilson, J. Mark, House
state: arizona
county: graham
city: Safford
address: 712 Relation
gers_id: d2d35d08-fa81-4c14-bcc1-39c914fdcacc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 25.6m south
lon: -109.71588194
lat: 32.8243072
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002585
sculpt: sculpt.py
anchor:
  lon: -109.71588194
  lat: 32.8243072
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a1cbe550d06d5bc0217f1fc4846940409a8f108ad26d5bc0f2fa82cc84694040c40ebe8bd26d5bc0341e5b85836940401dcdec4ed26d5bc09f5e848483694040d0ea8953d26d5bc0ca3159dc7f69404030cbe891d06d5bc02435a3d57f694040728c648fd06d5bc0463360da81694040fbffdda7cf6d5bc0f33405d7816940403cc159a5cf6d5bc09959958e83694040cb4a9352d06d5bc05798199183694040a1cbe550d06d5bc0217f1fc484694040
  bbox:
  - -109.7159757
  - 32.8242137
  - -109.7157987
  - 32.8243652
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity reassigned named 25.6m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002585 — Wilson, J. Mark, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1929 Cottage Bungalow/Period Revival brick 1.5 stories 40x30ft, steep gable with cross gable wood shingle, projecting eaves exposed rafters, double-hung sash, random ashlar stone arch with keystone, lancet-shaped brick gable vent, no porch; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `d2d35d08-fa81-4c14-bcc1-39c914fdcacc` v2, score 30.2, dist 25.6 m,
area 208.0 m², name 'J. Mark Wilson House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 25.6m south chosen over nearer unnamed incl. 29.8m2 shed; identity_held
Anchor = footprint ring vertex-mean (-109.71588194, 32.82430720), never the NRHP point
(-109.71588370699999, 32.82459591700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×18.5 m block on footprint axes (u at 75.2°),
   gable_v roof, eave 3.8 m / total 7.0 m.
2. Openings/features: 3-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (none),
   1 chimney(s), cornice band, crossgable; lettering not modelled.
5. Fix round (stage-5): shrunk to 40x30 ft; steep cross-gabled silhouette, stone arch entry, lancet gable vent in cross-gable plane; no porch (documented), unevidenced chimney removed. Modelled block 12.2x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.58, 0.36, 0.28, 1] / roof [0.4, 0.34, 0.28, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002585 Wilson, J. Mark, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: steep gable/cross-gable 1.5-storey form is modelled as a squat 18.9x18.5 m block (form 40x30 ft, rectangle/footprint = 1.68); stone arch and lancet gable vent missing; identity held
footprintProblem: too-big

Evidence: 1929 Cottage Bungalow/Period Revival brick, steep gable with cross gable, exposed rafters, random ashlar stone arch with keystone, lancet brick vent, no porch (correctly none modelled). Render roof pitch/plan proportions are wrong and openings sparse. Brick palette plausible. Detail: no porch to add; fix steep cross-gable silhouette and arch/vent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/2/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: stone arch entry and lancet gable vent do not read on visible elevations, openings sparse with a largely blank wall; identity held (named footprint 25.6 m south)
footprintProblem: too-big

Steep cross-gabled 1.5-storey silhouette at documented 40x30 ft is a strong massing fix and correctly no porch. Arch/vent identity features remain unverifiable in render; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
