---
nrhp_ref: '88001558'
name: Administration Building
state: new-mexico
county: roosevelt
city: Portales
address: S side of University Pl. and campus green., ENMU
gers_id: db9653bc-3817-48d9-8237-321e478b46df
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
lon: -103.34797260416667
lat: 34.17897997083333
eave_height_m: 10.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001558
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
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
  lon: -103.34797260416667
  lat: 34.17897997083333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000001d4eaac747d659c09a982ec4ea1641406ee1d4624bd659c0bd12edcfea164140ce0017644bd659c0ade17db0e7164140df3df6694bd659c0208f2ad4e41641409f82b2df49d659c0a31122cfe41641403f6370de49d659c01399b9c0e51641405927785446d659c0f01efbb4e5164140596f2fc445d659c0c69f4db3e516414054c9005045d659c0616413aae5164140213eb0e33fd659c04f5546c8e51641408c7ed9e23fd659c0140f8354e516414087c43d963ed659c04fcb0f5ce5164140a4390dac3ed659c0522ee818eb164140b0f897ee3fd659c0a52c431ceb16414044b86eef3fd659c052a4b1acea16414025aa5c4d43d659c0e15e99b7ea16414090ea854c43d659c0934b885eeb164140bf23cf9a44d659c07c09ba62eb16414054e3a59b44d659c04c9fc2b6ea1641403cb5447845d659c00bde46b9ea164140f4a6221546d659c05edca1bcea16414083024a9e46d659c0b2dafcbfea16414059839c9c46d659c0c3b57f0aec164140be2e68c647d659c016b4da0dec1641401d4eaac747d659c09a982ec4ea164140
  bbox:
  - -103.3483529
  - 34.1788577
  - -103.34757
  - 34.1790788
publishable: false
---

# 88001558 — Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1931 three-story brick Collegiate Gothic Revival Administration Building (ENMU), steeply pitched slate roof, pointed pedimented gable ends, 6/6 windows grouped with concrete lintels/sills, cast-concrete pointed-arch entries, relief shields between floors, 1936 addition, rectangular plan 200x100ft boundary. Photo 1 viewed (front, central gabled block, long wing).

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `db9653bc-3817-48d9-8237-321e478b46df` v2, score 50.0,
dist 15.0 m, area 1307.5 m², Overture name
'Administration Building', evidence ['dist 15.0m', "name-sim 1.00 'Administration Building'"]. Score 50.0 dist 15.0m exact name; footprint 72.1x24.4m includes addition/wings. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.34797260416667, 34.17897997083333), never the
NRHP point (-103.34850131399998, 34.179021085000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 10.5 m / total 14.5 m from nomination form,
photo proportion and Overture height 12.242395401000977. Footprint problem:
includes 1936 addition/wings. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Central gable block enlarged (13m wide, 12.2m eave, 16m pointed pediment) with tall gothic window, pointed-arch entry, buttress piers and relief-shield discs; grouped dark windows added between bays, concrete lintel band, eaves brackets, larger dormers.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Central pointed pedimented gable block enlarged to 17m wide, 13m eave, 17.6m ridge with finial, taller gothic window/entry and buttresses, so it dominates the long roof; intersecting cross-gables with gothic windows at both wing ends break the barn-like roof plane; dormers enlarged; rear elevation completed with grouped three-story windows, dormers, pointed-arch entry and lintel bands (was nearly blank).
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

# Judge — 88001558 Administration Building (ENMU) (roosevelt)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/88001558-render2.jpg, sheet
88001558-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.0/2.0/3.0/3.0 = 2.5
Verdict: HELD
Largest discrepancy: Central pointed pedimented gable block shrunk to a small side projection on a long barn
footprintProblem: merged

## Critique

Steep slate roof and red-brick texture are right, footprint exact-name but includes 1936 addition/wings. Three-story Collegiate Gothic grouping, 6/6 windows with concrete lintels, pointed-arch entries and relief shields do not read; windows pale/sparse, dormers token holes. Photo 1 identity is lost.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/88001558-s5a.jpg, 88001558-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 88001558-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.0/3.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Central pointed pedimented gable block is still small against a long barn-like roof
footprintProblem: merged

### Re-judge critique

Steep slate roof, red-brick texture, grouped dark windows, lintel band, shield discs, larger dormers and taller central gable with gothic window/entry improve on stage 3. Regression: rear elevation is nearly blank, dormers token and three-story Collegiate Gothic grouping/pointed-arch rhythm remains weak; footprint merges addition/wings.

## Re-judge (stage 6)
Steep slate roof, red brick, grouped windows, lintel bands, larger dormers/cross-gables and completed rear elevation improve recognition. Central pointed gable block still reads small/offset against the long barn-like roof versus the northern facade photo, and footprint merges addition/wings.
Re-judge scores: 3/3/3/3.5/3 = 3.1
Verdict: HELD
Largest discrepancy: Central gable still small against long merged roof
footprintProblem: merged
