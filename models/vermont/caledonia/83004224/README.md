---
nrhp_ref: '83004224'
name: Grouselands
state: vermont
county: Caledonia
city: Danville
address: Town Hwy. 26
gers_id: 618a6f6a-c163-46c3-99e9-17bbb5a04d57
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Bellcast gambrel
  in red slate, columned Doric veranda, trapezoidal bay and darkened shingle texture fix the stage-3 roof/veranda
  discrepancy; still held because red roofing is carried over service wing and horsebarn as well as the
  main block, horsebarn garage doors render as torn red shapes on the rear view, and service-wing/horsebarn
  windows stay sparse in the merged connected mass.
lon: -72.1199642125
lat: 44.4936251125
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004224
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Bellcast gambrel
    in red slate, columned Doric veranda, trapezoidal bay and darkened shingle texture fix the stage-3
    roof/veranda discrepancy; still held because red roofing is carried over service wing and horsebarn
    as well as the main block, horsebarn garage doors render as torn red shapes on the rear view, and
    service-wing/horsebarn windows stay sparse in the merged connected mass.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
footprint_problem: complex connected footprint; bellcast gambrel approximated with steep gable, shed/sugarhouse
  not modelled
sculpt: sculpt.py
anchor:
  lon: -72.1199642125
  lat: 44.4936251125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002bba9ae1ab0752c023e81ec8303f46406ca92803ac0752c05d6a29c5333f46408fd5f72bae0752c00f43ab93333f4640ad05ac0bae0752c0ac6f05b9303f4640b24c1afeae0752c023ba0ca4303f464071016894ae0752c045251a49273f464036340aeeac0752c06fd2d96e273f46404e000f56ad0752c0e1f890a6303f46402bba9ae1ab0752c023e81ec8303f4640
  bbox:
  - -72.1200557
  - 44.4933864
  - -72.1198658
  - 44.4937674
publishable: false
---

# 83004224 — Grouselands

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Continuously connected complex: main house + service wing + attached horsebarn, remodelled 1904 into Shingle-style country estate (Section 7).
- Main block c.1865 2.5-story 3x2-bay Italianate transformed: bellcast gambrel roof of red slate, undulating wood-shingle walls, large Doric veranda; 1.5-story service wing with paired eave brackets, 2/2 sash.
- 1906 1.5-story horsebarn: asbestos siding, double garage doors, hip-roofed wall-dormer hay door, cupola. Named footprint 'Broadview Farm B&B' (historic name Broadview).

## Match decision

reassigned-confident: named 'Broadview Farm B&B' 618a6f6a (Grouselands historically Broadview), 22.8m, connected-complex plan matches. Chosen 618a6f6a-c163-46c3-99e9-17bbb5a04d57 score 17.2, dist 22.8m,
area 360.3m2, Overture height 9.8, name 'Broadview Farm B&B',
evidence ['dist 22.8m']. Anchor = footprint ring vertex-mean
(-72.1199642125, 44.4936251125), never the NRHP point [-72.11999440199997, 44.493967447000045].
Footprint problem: complex connected footprint; bellcast gambrel approximated with steep gable, shed/sugarhouse not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 11.0m main block; Overture height 9.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.9 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
3.5, footprint fit 3.0). Largest discrepancy:
Bellcast gambrel red-slate main roof approximated as steep plain gable and large Doric veranda does not read; service wing/horsebarn merge into one long mass with sparse windows, shingle walls tan. Identity: reassigned-confident: named 'Broadview Farm B&B' 618a6f6a (Grouselands historically Broadview), 22.8m, connected-complex plan matches. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Main roof rebuilt as bellcast gambrel in red slate; large Doric veranda added (deck, hip roof, entablature, five Doric columns, rail); trapezoidal bay with diamond-light window, beltcourse, service-wing paired eave brackets, horsebarn garage-door leaves and cupola louvers added; shingle walls darkened to weathered brown-grey, glazing darkened.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
