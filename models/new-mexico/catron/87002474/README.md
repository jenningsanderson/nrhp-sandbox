---
nrhp_ref: '87002474'
name: Black Mountain Lookout Cabin
state: new-mexico
county: catron
city: Black Mountain
address: Gila National Forest
gers_id: 066579bf-fe85-458a-a175-2451427517b5
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive isolated-summit identity, only candidate 37.3m score
  2.7, text not digitized
footprint_problem: unsure-match
lon: -108.22695525
lat: 33.378031675
eave_height_m: 2.8
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002474
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive isolated-summit identity, only candidate 37.3m
    score 2.7, text not digitized
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.22695525
  lat: 33.378031675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f958d18870e5bc08b76cbc463b0404044c2f7fe860e5bc07ac95a9e62b04040689e12c6850e5bc0cd23dae962b04040a471a8df850e5bc07490211164b040407f958d18870e5bc08b76cbc463b04040
  bbox:
  - -108.2269956
  - 33.3780096
  - -108.2269149
  - 33.3780538
publishable: false
---

# 87002474 — Black Mountain Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Log lookout cabin in trees: horizontal log walls, low-pitched metal gable/shed roof with overhang, door in end wall, small side window, stone foundation, stovepipe. Text PDF not digitized (placeholder); Photos PDF viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `066579bf-fe85-458a-a175-2451427517b5` v1, score 2.7,
dist 37.3 m, area 27.3 m², Overture name
None, evidence []. Only candidate within matches search, 37.3m from NRHP point, score 2.7; isolated summit cabin 7.0x3.9m size/form convergence, no competing footprint. Assumptive identity, flagged; fails score/distance gate on point offset alone.
Anchor = footprint ring vertex-mean (-108.22695525, 33.378031675), never the
NRHP point (-108.22736613099994, 33.37808693900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   8.3°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 2.8 m / total 4.2 m from nomination form,
photo proportion and Overture height None. Footprint problem:
assumptive only-candidate; point offset 37.3m; text not digitized. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered 4.2->3.55 (low pitch per photo), dark log walls with horizontal course banding, stone foundation, small dark side windows, stovepipe retained; invented porch canopy deleted.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Log walls now read as horizontal logs: thin dark chinking lines between dark log walls (baseColorFactor carries the log colour) instead of regular light stripes on brown siding; projecting log ends at all corners, ridge cap, pale trim frames around side windows and end door.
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

# Judge — 87002474 Black Mountain Lookout Cabin (catron)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87002474-render2.jpg, sheet
87002474-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.5/2.0/3.0/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Low-pitched metal gable/shed roof rendered steep; log walls plain tan
footprintProblem: offset

## Critique

Photo-only (text not digitized). Cabin size, stovepipe, end door idea and dark-brown texture are plausible, but horizontal logs, stone foundation and small side window are absent, windows large/pale, porch canopy appears invented. Only candidate 37.3m from NRHP point = offset, identity assumptive.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87002474-s5a.jpg, 87002474-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87002474-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.0/3.0/3.0/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Horizontal log walls read as regular light stripes on plain brown siding
footprintProblem: offset

### Re-judge critique

Photo-only (text not digitized). Low-pitched metal roof, dark log walls/banding, stone foundation, small dark side windows, end door and stovepipe now match the photo better, and the invented porch canopy is removed versus stage 3. Regression: stripe regularity is a simplification defect; only candidate 37.3m from NRHP point remains offset/assumptive.

## Re-judge (stage 6)
Photo-only: low metal roof, dark horizontal logs with thin chinking/projecting ends, stone foundation, end door and stovepipe now match the photo. Pale window trim is overstated and the only candidate 37.3m from the NRHP point remains offset/assumptive.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Offset assumptive candidate footprint
footprintProblem: offset
