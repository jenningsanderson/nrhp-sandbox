---
nrhp_ref: '82002077'
name: Graham County Courthouse
state: arizona
county: graham
city: Safford
address: 800 Main St.
gers_id: 5fbc1a4c-0c22-4e74-9905-75339cb8b0e1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.7165676
lat: 32.83329442
eave_height_m: 10.5
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002077
sculpt: sculpt.py
anchor:
  lon: -109.7165676
  lat: 32.83329442
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c000000dce6d720dd6d5bc0b988efc4ac6a404082dd55b4de6d5bc0fb496bc2ac6a404023be13b3de6d5bc09714692cab6a404081334289e06d5bc043160e29ab6a404022140088e06d5bc0d3f0d2f2a86a404082f1c28cdf6d5bc0fd6f80f4a86a40405872158bdf6d5bc0bd44ab49a66a404005604dafde6d5bc05204824aa66a404070a076aede6d5bc0174e2db6a46a40406cefae0edb6d5bc0298b0cbca46a404001af850fdb6d5bc0f2fb485ba66a4040a84f17ceda6d5bc0f2fb485ba66a404072af82ceda6d5bc022dc099ba66a4040a82105aada6d5bc022dc099ba66a4040a82105aada6d5bc09f115b30a76a40401950148dda6d5bc033d13131a76a40401ae0826cd96d5bc0c8900832a76a40404ff6e0ffd86d5bc05d50df32a76a404079758e01d96d5bc06daf6076aa6a40405bcf108ed96d5bc0d8ef8975aa6a404090df36aeda6d5bc0af70dc73aa6a40405b3fa2aeda6d5bc0c065040aab6a4040f58d9e11db6d5bc0c065040aab6a40408a4d7512db6d5bc08a0453cdac6a404089bd0633dc6d5bc06085a5cbac6a40401e7ddd33dc6d5bc00c811255ae6a404071a6ae21dd6d5bc0e2016553ae6a4040dce6d720dd6d5bc0b988efc4ac6a4040
  bbox:
  - -109.7168296
  - 32.8331516
  - -109.7163696
  - 32.8334452
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: d44a6203-e6d6-4d74-bece-5fa9bde325aa
  judge_agent: 4ed2db9d-40f5-4327-9caa-6b3abcc2f9c2
  fix_agent: 06ce13d5-a08c-4f0a-98dd-c65bfccd565b
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002077 — Graham County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge HELD, see JUDGE.md).

## Evidence

1916 Neo-Classical, 2-story on raised basement (main floor 7ft above grade), 83x62ft, El Paso pressed red brick, flat roof, central pedimented portico Doric columns in antis flanked brick piers, stone steps, paired 1/1 windows in recessed spandrel panels, 5-bay sides, white galvanized cornice, stepped parapet; text Section 7 + photos 1-3 viewed. Mapillary not used — NPS form/photos sufficient (or labelled not-digitized above).

## Match decision

Chosen GERS `5fbc1a4c-0c22-4e74-9905-75339cb8b0e1` v2, score 63.6, dist 1.4 m,
area 852.6 m², name 'Graham County Courthouse', sources OpenStreetMap, Microsoft ML Buildings.
Score >=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-109.71656760, 32.83329442), never the NRHP point
(-109.71640062099999, 32.83321510300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44.7×34.5 m block on footprint axes (u at -10.4°),
   flat roof, eave 10.5 m / total 12.0 m.
2. Openings/features: 3-bay front rhythm, 2 floor(s), central door,
   side/rear windows following documented rhythm (unseen elevations inferred).
3. Refinement: porch/portico/arcade/false-front as documented (portico),
   0 chimney(s), cornice band, parapet; lettering not modelled.
5. Fix round (stage-5): modelled at documented 83x62 ft (was 44.7x34.5 m bbox); pedimented Doric portico, paired windows, 5-bay sides, raised basement, stepped parapet, north wing. Modelled block 25.3x18.9 m centred on footprint bbox centre; openings/porch on modelled walls. Regression check vs stage-3: no added complexity without evidence; unevidenced chimneys/dormers/signage removed where noted.

Palette wall [0.58, 0.32, 0.26, 1] / roof [0.45, 0.45, 0.47, 1], texture brick, from form material + B/W photo
tone (colour inferred where photo is monochrome — flagged gap).

## Judge reviews

# Judge — 82002077 Graham County Courthouse (Arizona tranche az1-1, Graham)

Independent judge (did not sculpt). Evidence: nomination Text/Photos from cache-az1-1
(form+photo for Safford MRA refs; Section 7 text where digitized), README evidence/match
summary, and render of candidate.gltf via pipeline/render_gltf_png.py. Note: that renderer
ignores the wall base-colour texture, so materials are judged from the README palette/
texture and form material, not the render's default tan walls. Pass bar: mean>=3.5,
none<3, footprint>=3. Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: model is 44.7x34.5 m against the form's 83x62 ft (25.3x18.9 m); rectangle/footprint area = 1.81, so the pedimented Doric portico shrinks to a token feature on a huge flat slab
footprintProblem: too-big

Evidence: 1916 Neo-Classical, 2 storeys on raised basement, pressed red brick, flat roof, central pedimented portico with Doric columns in antis, paired 1/1 windows, 5-bay sides, stepped parapet. Render: no pediment, thin short columns, sparse unpaired windows, thick grey parapet slab, raised basement barely readable. Brick palette in README is right (wall texture not shown by render tool). Detail: portico/steps/cornice must be rebuilt at form scale; footprint includes more than the courthouse block.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix). Evidence: prior JUDGE.md, README, cache-az1-1
nomination form/photo sheets, render of candidate.gltf (= rounds/stage-5.gltf, verified
identical) via pipeline/render_gltf_png.py vs rounds/stage-3.gltf. Renderer ignores wall
base-colour texture, so materials judged from README palette/texture + form material.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: pedimented Doric portico is attached but token-sized with a lattice-like stepped parapet, and the documented-size block sits centred inside a much larger footprint
footprintProblem: too-big

Shrinking from 44.7x34.5 m to the form's 83x62 ft, paired windows, raised basement and steps all improve stage-3. Portico columns/pediment and cornice remain too slight for Neo-Classical identity; brick palette plausible.
Regression check vs stage-3: detached/floating posts and oversized bbox massing are
removed and no unevidenced dormers/signage/statue-vs-spire complexity was added;
window regularity is not worse than stage-3, though several openings remain sparse or
oversized as noted. Silhouette details (chimneys, dormers, vents, signage, porch roofs)
were checked against the nomination summary/photo; token or far-elevation-only features
were not credited as readable.
