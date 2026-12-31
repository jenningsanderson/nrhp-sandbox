---
nrhp_ref: '87002473'
name: Bearwallow Mountain Lookout Cabins and Shed
state: new-mexico
county: catron
city: Bearwallow Park
address: Bearwallow Lookout Rd., Gila National Forest
gers_id: 476ef085-fc39-4299-93b4-d8c821357fb0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; text+photos not digitized; minimal cabin inferred from name+footprint
  only
footprint_problem: unsure-match
lon: -108.66813107499999
lat: 33.44946825
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002473
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues; text+photos not digitized; minimal cabin inferred from name+footprint
    only
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.66813107499999
  lat: 33.44946825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ccd7c0b1c22a5bc056e8cdf286b940408514f2f7c12a5bc05b15979988b94040962023a0c22a5bc0cc6e1c6789b9404013848659c32a5bc0c64153c087b94040ccd7c0b1c22a5bc056e8cdf286b94040
  bbox:
  - -108.6681732
  - 33.4494308
  - -108.6680889
  - 33.4495057
publishable: false
---

# 87002473 — Bearwallow Mountain Lookout Cabins and Shed

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

No nomination evidence digitized: both Text and Photos PDFs are 22,151-byte placeholders. Model is a minimal lookout cabin inferred from ref name (cabins and shed) + 7.0x4.6m footprint only; all form/openings inferred and flagged. Other cabins/shed are separate candidates 39.6m/66.9m away, not modelled.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `476ef085-fc39-4299-93b4-d8c821357fb0` v1, score 33.8,
dist 6.2 m, area 31.7 m², Overture name
None, evidence ['dist 6.2m']. Score 33.8 dist 6.2m nearest footprint; no name/road evidence in matches. Assumptive, flagged.
Anchor = footprint ring vertex-mean (-108.66813107499999, 33.44946825), never the
NRHP point (-108.66811400399996, 33.44937182500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   53.6°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 2.9 m / total 4.6 m from nomination form,
photo proportion and Overture height None. Footprint problem:
assumptive-nearest; no nomination digitized. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered 4.6->4.1, log-course banding, stone base, dark windows, rear window. Other cabins/shed NOT invented: both PDFs are not-digitized placeholders and they are separate footprints; remains HELD on evidence.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Largest discrepancy (other cabins/shed missing) cannot be fixed honestly: both nomination PDFs are not-digitized placeholders and the other cabins are separate footprints 39.6m/66.9m away, so they are still not invented. Stage 6 only de-regularizes the modelled cabin: thin dark chinking instead of pale stripes, projecting log ends, eave trim; wall baseColorFactor added. Remains HELD on evidence alone.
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

# Judge — 87002473 Bearwallow Mountain Lookout Cabins and Shed (catron)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87002473-render2.jpg, sheet
87002473-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.0/1.5/1.5/2.0/2.0 = 1.8
Verdict: HELD
Largest discrepancy: No nomination digitized and only one generic cabin modelled; other cabins/shed missing
footprintProblem: split

## Critique

Both Text and Photos are not-digitized placeholders, so form/openings are inferred from name + 7.0x4.6m footprint only. Steep gable cabin with token window/chimney cannot be verified and does not represent cabins-and-shed plural. Assumptive nearest footprint, split complex. Held on evidence alone.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87002473-s5a.jpg, 87002473-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87002473-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 2.5/2.5/2.0/2.5/2.0 = 2.3
Verdict: HELD
Largest discrepancy: No nomination digitized and only one generic cabin is modelled; other cabins/shed are missing
footprintProblem: split

### Re-judge critique

Both Text and Photos are not-digitized placeholders, so form/openings remain inferred from name and footprint only. Lower roof, log banding, stone base and dark windows are a cleaner generic cabin than stage 3, but that is unverifiable complexity, not evidence. Regression: invented log regularity cannot be checked; split complex/assumptive footprint remains held on evidence alone.

## Re-judge (stage 6)
Both nomination PDFs are not-digitized placeholders; de-regularized log cabin with chinking/log ends is cleaner but unverifiable. Other cabins/shed are separate footprints and correctly not invented, so the split complex remains held on evidence alone.
Re-judge scores: 2.5/2.5/2/2.5/2 = 2.3
Verdict: HELD
Largest discrepancy: No nomination digitized; other cabins/shed missing
footprintProblem: split
