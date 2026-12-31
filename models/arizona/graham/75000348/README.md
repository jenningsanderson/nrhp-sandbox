---
nrhp_ref: '75000348'
name: Power's Cabin
state: arizona
county: graham
city: Willcox
address: NW of Willcox in Coronado National Forest
gers_id: 98747bba-d7b5-4b8f-814a-190fc97ffe32
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive name-sim only candidate
lon: -110.34539488
lat: 32.593899
eave_height_m: 2.4
total_height_m: 3.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000348
sculpt: sculpt.py
anchor:
  lon: -110.34539488
  lat: 32.593899
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000087b542a21a965bc06371491f044c404058ec8a741a965bc0f125f9b6054c4040a5106d6c1b965bc0987ed305064c4040d4d9249a1b965bc00aca236e044c404087b542a21a965bc06371491f044c4040
  bbox:
  - -110.3454347
  - 32.5938758
  - -110.3453647
  - 32.5939338
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive name-sim only candidate
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000348 — Power's Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

One-room log cabin, Arizona cypress poles 6-10in, shake roof, stone/masonry chimney, small shed on one end; text+photos viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `98747bba-d7b5-4b8f-814a-190fc97ffe32` v1, score 24.0, dist 40.1 m,
area 30.8 m², name 'Powers Cabin', sources OpenStreetMap.
only candidate, name-sim 0.96, 40m from point; identity_held (score<34, name convergence)
Anchor = footprint ring vertex-mean (-110.34539488, 32.59389900), never the NRHP point
(-110.34583370799999, 32.59403744700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.9×5.7 m block on footprint axes (u at -8.2°),
   gable_u roof, eave 2.4 m / total 3.6 m.
2. Openings/features: 2-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (none),
   1 chimney(s), cornice band, shedend; lettering not modelled.
5. Fix round (stage-5): smaller stone chimney at end wall, sparse one-room openings, shed end attached; no dormer/vent. Modelled block 5.9x5.7 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.45, 0.33, 0.22, 1] / roof [0.5, 0.42, 0.33, 1], texture log, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 75000348 Power's Cabin (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: oversized chimney and an undocumented dormer-like roof vent on a one-room log cabin; identity remains held (score 24, 40 m, name convergence only)
footprintProblem: none

Evidence: one-room Arizona-cypress log cabin, shake roof, stone/masonry chimney, small shed on one end. Gable massing, shed end and sparse openings are broadly right and footprint rectangle/footprint area = 1.09, but roof planes intersect messily and chimney scale dominates. Log/shake palette plausible from B/W evidence. Detail check: remove/justify roof vent, regularise the two windows, verify identity before any pass.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: stone chimney still dominates the one-room cabin and roof/shed intersections remain messy; identity held (score 24, 40 m, name convergence only)
footprintProblem: none

Gable massing, shed end and sparse openings are broadly right and the undocumented dormer/vent is gone. Chimney scale and intersecting roof planes remain silhouette defects. Log/shake palette plausible from B/W evidence.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
