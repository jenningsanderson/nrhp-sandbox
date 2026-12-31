---
nrhp_ref: 03000798
name: Fort Sumner Community House
state: new-mexico
county: de_baca
city: Fort Sumner
address: Jct. of US 84 and Baker Ave.
gers_id: b1a0cc5e-ddd5-4184-90a7-5878ffa74fac
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -104.2449322
lat: 34.47857435
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000798.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000798.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000798
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.2449322
  lat: 34.47857435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c653eaedaa0f5ac08bff3ba2423d4140baea4b80ab0f5ac0ccc0b79f423d414002c8bf85ab0f5ac041272955473d4140ee9815e5ad0f5ac0056b9c4d473d414006dbe3e0ad0f5ac09679abae433d4140483d9f5cae0f5ac06cfafdac433d4140e81d5d5bae0f5ac09c0e0984423d4140367689eaad0f5ac0c68db685423d41404eb857e6ad0f5ac0bcd7ffef3e3d4140724cbb3dad0f5ac07b1684f23e3d41401e4e603aad0f5ac04c56a0713c3d41408b975de6aa0f5ac088122d793c3d4140c653eaedaa0f5ac08bff3ba2423d4140
  bbox:
  - -104.2450172
  - 34.4784071
  - -104.2448059
  - 34.4787394
publishable: false
---

# 03000798 — Fort Sumner Community House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1940 one-story adobe/stucco Community House facing US 84 north; moderate side-gable roof, exposed rafters/brackets, steeper front-entry gable, heavy porch supports with side arches, 1942 pitched-roof south addition (Woman's Club) + rear storage. Photos 1 viewed (facing southeast).

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `b1a0cc5e-ddd5-4184-90a7-5878ffa74fac` v4, score 27.7,
dist 12.3 m, area 541.7 m², Overture name
None, evidence ['dist 12.3m']. Nearest 12.3m, score 27.7, no other candidate within 280m; footprint plan (north hall + wider south addition) matches nomination additions; assumptive road/junction identity (US 84/Baker Ave), flagged.
Anchor = footprint ring vertex-mean (-104.2449322, 34.47857435), never the
NRHP point (-104.24511245199994, 34.47848427200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 3.8 m / total 6.2 m from nomination form,
photo proportion and Overture height 3.9707229137420654. Footprint problem:
assumptive-nearest; footprint depth includes south addition/storage. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Entry gable (5.3m wide, ridge 5.0m) on heavy piers with front+side arches replaces canopy; both roof ridges lowered (6.2->5.1, 5.6->4.7); exposed-rafter brackets on three eaves; wider dark windows.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridges lowered again (5.1->4.8, 4.7->4.4) with tighter overhangs and eave trim so planes no longer dominate; central entry gable widened to 7.1m/ridge 5.5m on heavier piers with 4.0m front arch, side arches, trim gable face and rafter brackets; superseded stage-3 canopy/pyramid deleted (it was still overlapping the entry).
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

# Judge — 03000798 Fort Sumner Community House (de_baca)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/03000798-render2.jpg, sheet
03000798-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/2.5/2.0/3.5/3.0 = 2.8
Verdict: HELD
Largest discrepancy: Central front-entry gable with heavy arched porch supports replaced by a tiny corner canopy
footprintProblem: too-big

## Critique

Two gabled volumes and adobe/stucco tone are broadly right and the plan plausibly includes the 1942 south addition/storage, hence too-big rather than wrong identity (assumptive 12.3m match). Roofs read as steep hips, exposed rafters/brackets are absent, windows are small and sparse versus Photos 1-2. Detail check: entry silhouette is wrong; window rhythm is regular but under-scaled.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/03000798-s5a.jpg, 03000798-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 03000798-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.0/3.5/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Roof planes still dominate as steep slabs and the central entry gable reads only as a small porch notch
footprintProblem: too-big

### Re-judge critique

Adobe/stucco tone, two gabled volumes, wider dark windows and arched entry supports improve on stage 3, but the moderate-pitch side gables/exposed rafters of Section 7 and Photos 1-2 are still overwhelmed by roof mass; brackets do not read. Regression: windows regular, no floating detail, yet entry silhouette remains under-scaled and footprint remains too-big/assumptive.

## Re-judge (stage 6)
Entry gable/arch on heavier piers now reads and ridges are lower, matching Photos 1-2 better; no floating detail. Roof planes still overwhelm the moderate side gables and windows stay sparse/small in the too-big volume.
Re-judge scores: 3/3/3.5/3.5/3 = 3.2
Verdict: HELD
Largest discrepancy: Roof mass still dominates and footprint includes south addition/storage
footprintProblem: too-big
