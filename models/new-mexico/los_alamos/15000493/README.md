---
nrhp_ref: '15000493'
name: United States Post Office-Los Alamos, New Mexico
state: new-mexico
county: los_alamos
city: Los Alamos
address: 199 Central Park Sq.
gers_id: 5d4ebeb6-9b1d-4733-8c89-5b02ee9a58cc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
lon: -106.3010549
lat: 35.88172912307692
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000493
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3010549
  lat: 35.88172912307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000007a104c7f40935ac0959636c1dcf04140c7f2ae7a40935ac052b5dd04dff041400c90680245935ac01d2c5217dff04140a1bfd02346935ac052e3ef28dff0414000df122546935ac01dfe3ff3def04140a6a77e9447935ac0cf32e609dff041408e65b09847935ac047270120ddf04140e8c7ba1347935ac089e87c1dddf041404d03f51c47935ac062a98999d8f04140cbff9a6244935ac0eb30708ad8f041406ce0586144935ac0f01bba34d9f04140dfd5bcf440935ac026a54522d9f04140a31930ed40935ac054d5bac3dcf041407a104c7f40935ac0959636c1dcf04140
  bbox:
  - -106.3012449
  - 35.8816083
  - -106.3008105
  - 35.8818103
publishable: false
---

# 15000493 — United States Post Office-Los Alamos, New Mexico

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1948 one-story+basement Moderne/Territorial Revival post office facing south Central Ave, irregular plan concrete/stone, central cut-limestone core seven bays with incised UNITED STATES POST OFFICE, entries in second-to-last bays, west windowless red-orange stucco volume with brick coping + raised letters, east taller rectangular clock tower (clock removed) with limestone planter, flat roofline, brick cornice, west loading dock/truck bays, north clerestory volume. Text PDF description/figures; Photos PDF placeholder.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `5d4ebeb6-9b1d-4733-8c89-5b02ee9a58cc` v4, score 90.0,
dist 0.0 m, area 757.6 m², Overture name
'Los Alamos Post Office', evidence ['point-in-footprint', 'dist 0.0m']. Score 90 point-in-footprint named Los Alamos Post Office; footprint 39.2x22.3m irregular. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-106.3010549, 35.88172912307692), never the
NRHP point (-106.30102399999998, 35.88169300000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 4.8 m / total 8.6 m from nomination form,
photo proportion and Overture height 4.712676048278809. Footprint problem:
irregular plan incl. loading areas; photos not digitized. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: East volume split: tall square clock tower (9.8m) at SE with large clock discs south+east, limestone plaque and brick coping; seven-bay limestone core pilasters/letter band; planter, rear loading dock with truck-bay doors; windows dark gray (accent kept red-orange for west volume).
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Clock discs rebuilt as dark red-orange rings with pale faces and hands on south and east tower faces (were pale/invisible); incised-letter band given dark letter bars across the seven-bay limestone core; thunderbird grille panels with discs added over each bay window; west red-orange volume given panel joints and raised-letter bars while staying windowless per Section 7.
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

# Judge — 15000493 US Post Office-Los Alamos (los_alamos)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/15000493-render2.jpg, sheet
15000493-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/3.0/2.5/3.5/3.5 = 3.1
Verdict: HELD
Largest discrepancy: East taller clock tower rendered as a long low slab; clock circle token
footprintProblem: merged

## Critique

Text-only, photos not digitized. Irregular flat-roof plan, limestone core tone, west red-orange volume, entries and bay rhythm are broadly documented. Seven-bay incised core, raised letters, brick coping/cornice, planter and loading dock/truck bays weak; west volume solid. Footprint merges loading areas.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/15000493-s5a.jpg, 15000493-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 15000493-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.0/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Clock discs are pale/invisible and seven-bay limestone core/thunderbird grilles barely read
footprintProblem: merged

### Re-judge critique

Text-only, photos not digitized. East volume is now a taller square clock tower rather than stage 3's long low slab, with west red-orange volume, planter, loading dock/truck bays and bay pilasters. Regression: core windows/letters are weak, west volume is solid and footprint merges loading areas.

## Re-judge (stage 6)
Text-only evidence: square clock tower with readable clock discs/hands, seven-bay core with letter/grille bars, west red-orange volume and dock bays now read. Core windows remain weak, west volume is solid, and footprint merges loading areas.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Seven-bay core windows/grilles remain weak in merged footprint
footprintProblem: merged
