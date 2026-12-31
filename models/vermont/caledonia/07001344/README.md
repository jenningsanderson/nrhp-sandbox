---
nrhp_ref: '07001344'
name: Fairbanks Museum
state: vermont
county: Caledonia
city: St. Johnsbury
address: 1302 Main St.
gers_id: f0a2062a-f745-40ae-b3b8-203496468d21
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix partly
  lands: Longmeadow-red walls, parapeted gables, three-bay loggia arcade with balustrades, tower at loggia
  inside corner. Remaining: main block is still a long near-blank bar with sparse cream windows, not the
  1.5-story museum massing in photos 1/3; tower is a short cone-capped drum vs the tall octagonal-to-cylindrical
  stair tower; west-ell tripartite windows/elliptical tympanum not legible; slate roof flat grey-green.'
lon: -72.01985739599999
lat: 44.420081756
eave_height_m: 9.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001344
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Stage-5 fix partly
    lands: Longmeadow-red walls, parapeted gables, three-bay loggia arcade with balustrades, tower at
    loggia inside corner. Remaining: main block is still a long near-blank bar with sparse cream windows,
    not the 1.5-story museum massing in photos 1/3; tower is a short cone-capped drum vs the tall octagonal-to-cylindrical
    stair tower; west-ell tripartite windows/elliptical tympanum not legible; slate roof flat grey-green.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  - 3.0
footprint_problem: complex U-plan footprint modelled as main block + west ell + south wing; curved loggia
  wall simplified to straight arcade
sculpt: sculpt.py
anchor:
  lon: -72.01985739599999
  lat: 44.420081756
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000014179172410152c07b22991fc9354640f402475d460152c0f1603024cc3546403b223a5f470152c02ecd08cac83546400c8dccc8450152c0edc90dd0c73546404d9363fc450152c07c28d192c735464041898510460152c03b0b314dc735464041898510460152c08ead6708c735464059b44afa450152c09a5b21acc63546400688ddd2450152c0a637ed73c635464089c5b997450152c0be4ba94bc63546406b0bcf4b450152c0b213b93bc6354640ad702601450152c095fa0d6ec63546401e882cd2440152c0d0888851c635464053c66416460152c0f67013ffc135464095b5f237460152c0ea663513c235464089c21d5e460152c0d829560dc23546400052407f460152c079f30afac1354640ac6aee8d460152c0c18b63c9c1354640dbff5b24480152c0028f5ec3c23546400a6a53d0480152c0a9abf188c035464042ebe1cb440152c04b677110be354640e48cbc07430152c0663a2aedc3354640794f2f42420152c019b78773c33546404a720a3c410152c0948444dac6354640ccf165fd410152c023c96251c735464014179172410152c07b22991fc9354640
  bbox:
  - -72.0200692
  - 44.4198628
  - -72.0196066
  - 44.4202924
publishable: false
---

# 07001344 — Fairbanks Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story U-shaped Richardsonian Romanesque museum (1890-91), reddish-brown Longmeadow sandstone ashlar, grey-green/purple slate roof, parapeted gables (Section 7).
- Main gable block parallel to Main St; large west ell with tripartite windows both stories, elliptical tympanum carving, zigzag stone course; 3-bay arched entry loggia on south side of ell with Syrian-arch entrance.
- 1895 south wing completes U-plan. Photos show sandstone massing, loggia arches and parapeted gables.

## Match decision

confident (point-in-footprint + name-sim, score 106.7). Chosen f0a2062a-f745-40ae-b3b8-203496468d21 score 106.7, dist 0.0m,
area 801.3m2, Overture height 12.4, name 'Fairbanks Museum and Planetarium',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Fairbanks Museum and Planetarium'"]. Anchor = footprint ring vertex-mean
(-72.01985739599999, 44.420081756), never the NRHP point [-72.01983708499995, 44.42005496200005].
Footprint problem: complex U-plan footprint modelled as main block + west ell + south wing; curved loggia wall simplified to straight arcade.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.0m/ridge 13.0m from 1.5 tall stories + photos; Overture height 12.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 2.5,
openings/bays 2.5, features 2.5, materials/color
2.5, footprint fit 3.0). Largest discrepancy:
Main block is a 40.7m-long uniform bar with seven small windows per floor per side, not the 1.5-story parapeted-gable museum in the photos; walls render pale beige, not reddish-brown Longmeadow sandstone; the west ell's tripartite windows/elliptical tympanum are single small windows and a disc, the three-bay loggia is arched windows in a wall with a floating slab on columns in the courtyard (no Syrian arch/balustrade), and the tower is a plain cylinder with a cone at the ell corner, not the octagonal-to-cylindrical stair tower at the loggia inside corner. Identity: confident (point-in-footprint + name-sim, score 106.7). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Main block fenestration rebuilt as tall arched window groups with a smaller upper row and parapeted gable ends with stepped shoulders/coping instead of seven small uniform windows per floor; walls reddened to Longmeadow sandstone with wall colour as baseColorFactor; west ell given centred tripartite windows both stories under an elliptical tympanum panel and zigzag course; loggia rebuilt as a three-bay arcade with piers, dark recessed arches, balustrades, entablature and slate shed roof (floating courtyard slab/columns removed); tower moved to the loggia/main-block inside corner as an octagonal lower stage with window bands and gablets, cylindrical upper stage, stepped cone and finial; small south stair tower added.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
