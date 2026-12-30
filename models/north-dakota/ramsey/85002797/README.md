---
nrhp_ref: '85002797'
name: Bangs--Wineman Block
state: north-dakota
county: Ramsey
city: Devils Lake
address: 402--408 Fourth St.
gers_id: 1ca4fd16-9b54-4a27-a474-9f3b8010992d
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick/parapets/dentils
  present but Chicago/oriel windows and storefronts weak at render scale; block still low/plain.
lon: -98.86016488571428
lat: 48.11143808571428
eave_height_m: 12.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002797.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002797.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002797
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Brick/parapets/dentils
    present but Chicago/oriel windows and storefronts weak at render scale; block still low/plain.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.86016488571428
  lat: 48.11143808571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000088b839950cb758c0bac55796430e4840c45dbd8a0cb758c02d0cec8c4a0e4840167ebacb0fb758c0fe874f954a0e48403f1471df0fb758c0b7627fd93d0e4840b3b3e89d0ab758c040ea65ca3d0e48404257c7960ab758c0c05ab56b420e48407d9752970cb758c03dd8bd70420e484088b839950cb758c0bac55796430e4840
  bbox:
  - -98.8603438
  - 48.1112607
  - -98.8600213
  - 48.1116511
publishable: false
---

# 85002797 — Bangs--Wineman Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Bangs-Wineman Block 3-story brick commercial/opera block, raised parapets Fourth Street/Fourth Avenue, brick parapet panelling dentilled cornice patterned brickwork, red sandstone coquillons, Chicago-style 3-part windows west 2nd/3rd floors, double-hung north, altered storefronts varied materials signage, 1-story concrete-block alley addition excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `1ca4fd16-9b54-4a27-a474-9f3b8010992d` v1, score 0.0, dist 994.3m,
area 776.0m2, sources ['OpenStreetMap']. Identity: reassigned: named Bangs-Wineman Block footprint 776m2; GIS point ~900m north, top candidate rejected; held.
Status: held pending judge. Held: named reassignment at true address (GIS latitude wrong), held.
Anchor = footprint ring vertex-mean (-98.86016488571428, 48.11143808571428), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 13.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Raised parapets, dentilled cornice, patterned brick, Chicago 3-part/oriel windows and storefronts missing; block too low/plain. Stage-5 fix: brick via baseColorFactor, raised parapets on two street fronts with panels, dentilled cornice brackets, Chicago three-part windows, storefront glazing and projecting oriel bay. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
