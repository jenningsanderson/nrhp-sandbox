---
nrhp_ref: '87002584'
name: Williams, Dan, House
state: arizona
county: graham
city: Safford
address: 603 Relation
gers_id: b43fc514-36a9-4e65-adf2-d2e404ef2edd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned named 37.8m south
lon: -109.7140456
lat: 32.82373785
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002584
sculpt: sculpt.py
anchor:
  lon: -109.7140456
  lat: 32.82373785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000010a26b15b36d5bc061f426d071694040d4275e0ab46d5bc0e4761ecb71694040ce0b6602b46d5bc0156987646d6940403f6ebf7cb26d5bc0e6e4ea6c6d694040c80caf7fb26d5bc0cd9ce4fd6e6940408d391966b26d5bc0625cbbfe6e69404016d80869b26d5bc0024e4a9c706940403969d086b26d5bc06d8e739b7069404063e87d88b26d5bc0ea4dfb9c7169404045420015b36d5bc02b0f779a7169404010a26b15b36d5bc061f426d071694040
  bbox:
  - -109.7141138
  - 32.8236509
  - -109.7140136
  - 32.8237858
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
    iteration continues; identity reassigned named 37.8m south
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002584 — Williams, Dan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1895 Queen Anne brick 30x40ft, medium gable with cross gable wood shingle, chimney center right, projecting eaves, 1/1 windows in pairs, recessed low hip-roof corner porch on posts; form+photo viewed (Text not digitized). Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `b43fc514-36a9-4e65-adf2-d2e404ef2edd` v2, score 21.7, dist 37.8 m,
area 129.5 m², name 'Dan Williams House', sources OpenStreetMap, Microsoft ML Buildings.
named footprint 37.8m south chosen; identity_held
Anchor = footprint ring vertex-mean (-109.71404560, 32.82373785), never the NRHP point
(-109.71412782699997, 32.824126883000076).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×9.8 m block on footprint axes (u at -86.5°),
   gable_v roof, eave 3.4 m / total 6.0 m.
2. Openings/features: 3-bay front rhythm, 1 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (partial),
   1 chimney(s), cornice band, crossgable; lettering not modelled.
5. Fix round (stage-5): modelled at documented 40x30 ft; perpendicular cross gable closing valley, paired windows, recessed corner porch with hip roof on posts attached. Modelled block 12.2x9.1 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.6, 0.38, 0.3, 1] / roof [0.44, 0.38, 0.32, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 87002584 Williams, Dan, House (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: cross-gable roof geometry is broken/open at the valley and the recessed corner porch is a side slab with a detached post; identity held
footprintProblem: none

Evidence: 1895 Queen Anne brick 30x40 ft, medium gable with cross gable, centre-right chimney, paired 1/1 windows, recessed low hip-roof corner porch on posts. Footprint fit is comparatively good (129.5 m2, rectangle/footprint = 1.15) and chimney present, but roof intersection and porch fail. Brick palette plausible. Detail: fix valley, pair windows, recess porch at corner.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: identity held (named footprint 37.8 m south) and one paired-window group is oversized; corner porch/pediment detail token
footprintProblem: none

Perpendicular cross gable closes stage-3's open valley, recessed corner porch is attached on posts, paired windows and chimney present, footprint fit comparatively good. Below pass on identity confidence and opening regularity; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
