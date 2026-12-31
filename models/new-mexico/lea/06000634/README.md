---
nrhp_ref: '06000634'
name: Sewalt, Mathew Elmore, House
state: new-mexico
county: lea
city: Lovington
address: 121 E. Jefferson Ave.
gers_id: 2c8c51b5-979e-4ec9-aeb3-8800dca609bd
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
lon: -103.34839506666667
lat: 32.953142416666665
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000634
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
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
  lon: -103.34839506666667
  lat: 32.953142416666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bba992124cd659c0a538fd8f027a4040736ac2514dd659c06a7c7088027a4040859098454dd659c031ec3026fd794040091c64ed4ad659c0a8644a35fd79404098d64bf84ad659c0a680b4ff017a40405c8a50114cd659c0ff83fef8017a4040bba992124cd659c0a538fd8f027a4040
  bbox:
  - -103.3484692
  - 32.953038
  - -103.3483232
  - 32.9532032
publishable: false
---

# 06000634 — Sewalt, Mathew Elmore, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1916-18 one-and-half-story adobe Craftsman house, concrete stucco olive-gray, rock foundation, steep side-gable composite-shingle roof, full-width front porch on battered square posts with false beams/knee brackets, shingle gable ends with multi-light windows, shed dormers, exposed rafters, three-window east bay, brick chimney, modern attached garage. Photos 2-3 viewed (front porch, side gable/dormer).

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `2c8c51b5-979e-4ec9-aeb3-8800dca609bd` v4, score 17.6,
dist 22.4 m, area 227.7 m², Overture name
None, evidence ['dist 22.4m']. Nearest 22.4m score 17.6 at 121 E Jefferson/Love corner; 13.6x18.3m footprint incl. garage; next candidate 35.5m smaller fragment rejected. Assumptive, flagged.
Anchor = footprint ring vertex-mean (-103.34839506666667, 32.953142416666665), never the
NRHP point (-103.34840678499995, 32.95342706900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 3.6 m / total 7.2 m from nomination form,
photo proportion and Overture height 3.181837558746338. Footprint problem:
assumptive-nearest; includes modern garage south. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Garage volume shrunk to east portion so the full-width porch reads: deck, shed porch roof, four battered (stepped) posts with knee-bracket blocks and false beam; main ridge lowered 7.2->6.4, shingle gable ends (trim), east bay three windows, rock foundation band, dark sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Main ridge lowered 6.4->6.0 with tighter overhang; merged modern garage subordinated (narrower, lower 2.5m walls, lower shed roof, panelled door) so the 1.5-story house reads first; duplicate stage-3 porch slab/columns deleted; knee brackets rebuilt as paired corbels at each battered post; exposed-rafter brackets on both eaves; wide low shed dormer; shingle courses on gable ends.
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

# Judge — 06000634 Sewalt House (lea)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/06000634-render2.jpg, sheet
06000634-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.5/1.5/3.5/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Full-width front porch on battered posts with false beams/knee brackets is missing
footprintProblem: merged

## Critique

Steep side-gable, chimney, dormer and olive-gray stucco texture are plausible, but roof mass overwhelms the 1.5-story house, modern garage is merged as a low slab, east three-window bay and shingle gable ends do not read, windows pale. Assumptive nearest match. Detail: porch silhouette—the identity feature—is absent.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/06000634-s5a.jpg, 06000634-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 06000634-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Steep roof and merged garage slab still overwhelm the 1.5-story Craftsman house
footprintProblem: merged

### Re-judge critique

Full-width porch on battered posts with false beam, east three-window bay, dormer, chimney, shingle gable ends and olive-gray stucco now appear versus stage 3's missing porch. Regression: porch/bay rhythm is regular, but roof mass remains too dominant, knee brackets are token blocks and footprint merges the modern garage.

## Re-judge (stage 6)
Full-width porch on battered posts, corbel brackets, dormer, chimney, bay and olive stucco match the Craftsman evidence; garage is subordinated. Steep roof mass still dominates the 1.5-story house and the merged modern garage remains in the footprint.
Re-judge scores: 3/3/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Steep roof and merged garage still overwhelm the house
footprintProblem: merged
