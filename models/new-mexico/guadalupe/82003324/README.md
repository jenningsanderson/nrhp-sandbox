---
nrhp_ref: '82003324'
name: Casaus, Jesus M., House
state: new-mexico
county: guadalupe
city: Santa Rosa
address: 628 3rd St.
gers_id: 4a6b0121-af06-48b9-b8c6-64b1ffa4c88e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
lon: -104.6811965
lat: 34.93601475
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003324
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.6811965
  lat: 34.93601475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005307793d982b5ac03599f1b6d2774140cfc0c8cb9a2b5ac0191c25afce774140d5cbef34992b5ac08cf7e3f6cb7741405a12a0a6962b5ac0d7f84cf6cf7741405307793d982b5ac03599f1b6d2774140
  bbox:
  - -104.681323
  - 34.935912
  - -104.68107
  - 34.936118
publishable: false
---

# 82003324 — Casaus, Jesus M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1917-19 two-story Craftsman/Bungalow, stuccoed native stone walls/water table, stone foundation, low-pitched multiple gable metal-shingle roofs, main ridge paralleling street, west entry porch on battered piers with shingled gable, south open porch/pergola on battered piers, triple casements flanking entry and pergola, hip-roof east extension, shed dormer east, narrow stucco chimneys NW/east, ridge finials. Photo 1 front porch viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `4a6b0121-af06-48b9-b8c6-64b1ffa4c88e` v2, score 20.3,
dist 19.7 m, area 254.4 m², Overture name
None, evidence ['dist 19.7m']. Nearest 19.7m score 20.3; rotated rectangle 19.7x12.8m on diagonal Santa Rosa grid, size fits two-story house; next candidate 20.5m smaller rejected. Assumptive road identity (628 3rd St), flagged.
Anchor = footprint ring vertex-mean (-104.6811965, 34.93601475), never the
NRHP point (-104.68151916999994, 34.93601546100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   43.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 5.6 m / total 8.0 m from nomination form,
photo proportion and Overture height 4.84696102142334. Footprint problem:
assumptive-nearest. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered to low pitch; entry porch rebuilt with shingled gable on battered piers, deck+steps; triple casements flanking entry; pergola beam grid on piers (no floating posts); hip-roof east extension, wider shed dormer, finials, stone water-table band.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Main roof lowered (6.9->6.5) and broken by intersecting cross-gables at both ends with gable windows, per the multiple-gable evidence, instead of one broad slab; pergola solid dark slab deleted — now an open beam grid (roof-tone beams) on battered piers with a deck; exposed-rafter brackets along the front eave.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 82003324 Casaus House (guadalupe)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/82003324-render2.jpg, sheet
82003324-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 1.5/2.0/1.5/3.0/3.0 = 2.2
Verdict: HELD
Largest discrepancy: Huge steep roof slab swallows the house; west entry porch gable on battered piers missing
footprintProblem: offset

## Critique

Stucco tone and chimneys are plausible and footprint size fits, but low-pitched multiple-gable metal-shingle roofs become one oversized slab, south pergola posts float, triple casements/hip east extension/shed dormer/finials do not read versus Photo 1. Assumptive nearest match (19.7m) = offset. Silhouette detail fails throughout.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/82003324-s5a.jpg, 82003324-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 82003324-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.5/3.5/3.0/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Main roof is still a broad slab and the south pergola reads as a dark side slab
footprintProblem: offset

### Re-judge critique

Entry porch gable on battered piers, deck/steps, triple casements, hip east extension, wider dormer, finials and stucco tone now match Section 7/Photo 1 far better than stage 3. Regression: pergola beam grid is too dark/solid and low-pitched multiple-gable roofs are simplified into one plane; assumptive nearest match remains offset.

## Re-judge (stage 6)
Entry porch gable on battered piers, deck/steps, triple casements and open pergola grid improve on the dark slab; window rhythm stays regular. Cross-gables over-complicate a still-broad roof slab versus the low multiple-gable house in Photo 1, and the assumptive match remains offset.
Re-judge scores: 3/3.5/3/3/3 = 3.1
Verdict: HELD
Largest discrepancy: Broad over-complicated roof slab on an offset assumptive match
footprintProblem: offset
