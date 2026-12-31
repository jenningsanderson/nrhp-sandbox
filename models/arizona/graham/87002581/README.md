---
nrhp_ref: '87002581'
name: Talley, William, House
state: arizona
county: graham
city: Safford
address: 219 Eleventh St.
gers_id: 1d349229-7654-4055-84d1-bb026e9be37a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 33.7m south
lon: -109.70978962
lat: 32.8272715
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002581
sculpt: sculpt.py
anchor:
  lon: -109.70978962
  lat: 32.8272715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000000a1a8e426d6d5bc0f56569a7e6694040da081fa56d6d5bc0f56569a7e6694040da081fa56d6d5bc037cbc05ce669404021cced5e6e6d5bc037cbc05ce669404021cced5e6e6d5bc0defbc0fae46940402d1be7806e6d5bc0defbc0fae46940402d1be7806e6d5bc01415bbc7e3694040d9ee79596e6d5bc01415bbc7e3694040a44ee5596e6d5bc0e5f27a8be269404074571b086e6d5bc0e5f27a8be26940403fb786086e6d5bc022a1d22de069404087c844a56c6d5bc08de1fb2ce069404087c844a56c6d5bc05eb9837de0694040224b8b9f6b6d5bc05eb9837de069404058eb1f9f6b6d5bc0fdaa121be2694040fee4396c6c6d5bc0926ae91be2694040fee4396c6c6d5bc03e0a325de3694040e1b721c66b6d5bc03e0a325de36940401658b6c56b6d5bc0ea190cbfe56940408d9f21776c6d5bc07fd9e2bfe56940408d9f21776c6d5bc0844e63d6e66940400a1a8e426d6d5bc0844e63d6e66940400a1a8e426d6d5bc0f56569a7e6694040
  bbox:
  - -109.7098696
  - 32.8271538
  - -109.7096937
  - 32.8273571
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity reassigned named 33.7m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002581 — Talley, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1926 Spanish Colonial Revival wood frame stucco 40x30ft, gable with cross gable red Spanish tile, flush curved cornice, triple-arched focal windows, heavy plank door brick surround, shed-roof porch triple round arch on brick piers; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `1d349229-7654-4055-84d1-bb026e9be37a` v2, score 22.5, dist 33.7 m,
area 281.6 m², name 'William Talley House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 33.7m south chosen; identity_held
Anchor = footprint ring vertex-mean (-109.70978962, 32.82727150), never the NRHP point
(-109.70991070499997, 32.827646249000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.6×18.0 m block on footprint axes (u at -72.2°),
   gable_u roof, eave 3.6 m / total 6.0 m.
2. Openings/features: 4-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, arcade; lettering not modelled.
5. Fix round (stage-5): shrunk to 40x30 ft; shed-roof porch with triple round arches on brick piers attached, triple-arched focal windows, cross gable; unevidenced chimney removed. Modelled block 12.2x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.84, 0.78, 0.68, 1] / roof [0.62, 0.34, 0.24, 1], texture stucco, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002581 Talley, William, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: shed-roof porch with triple round arches on brick piers and triple-arched focal windows are missing (posts detached, side slab instead); 23.6x18.0 m for 40x30 ft, identity held
footprintProblem: too-big

Evidence: 1926 Spanish Colonial Revival stucco, gable/cross gable with red Spanish tile, curved cornice, triple-arched windows, plank door with brick surround, arched porch. Red tile roof colour is a plus, but roof form mushes and arches are absent. Rectangle/footprint = 1.51. Detail: arches are the identity feature; do not substitute a plain slab porch.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: steep red-tile roof massing mushes the cross gable and triple-arched porch/windows are cramped; identity held (named footprint 33.7 m south)
footprintProblem: too-big

Documented size, attached triple-arch porch on brick piers, arched focal windows and red Spanish tile are a real identity gain. Roof proportions and footprint mismatch keep it below the bar.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
