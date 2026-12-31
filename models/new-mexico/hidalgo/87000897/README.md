---
nrhp_ref: '87000897'
name: Hidalgo County Courthouse
state: new-mexico
county: hidalgo
city: Lordsburg
address: 300 S. Shakespeare St.
gers_id: 875d6250-fbff-4c7c-9b3e-01a5624ea4bd
overture_version: 3
status: finished
held_reason: null
footprint_problem: merged
lon: -108.70795518461539
lat: 32.348112376923076
eave_height_m: 7.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000897
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.70795518461539
  lat: 32.348112376923076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000de1d19ab4d2d5bc0268117c7922c404060c8ea564f2d5bc0b44f6caa932c4040668522dd4f2d5bc08c3853d7902c40408a8cb38e4f2d5bc07acd61ad902c4040a8469eda4f2d5bc081d888168f2c4040e9bf6268502d5bc0d43208628f2c4040ad8a7093512d5bc0bad51819892c4040c074fffd4e2d5bc020459db9872c4040314a86d24d2d5bc0a5e2b5018e2c4040845c4eae4e2d5bc00aa826778e2c4040a891f1834e2d5bc099767b5a8f2c404025cade524e2d5bc093437a408f2c40404f1b7a304e2d5bc0e62730f88f2c4040de1d19ab4d2d5bc0268117c7922c4040
  bbox:
  - -108.708104
  - 32.347892
  - -108.7078655
  - 32.3482564
publishable: true
---

# 87000897 — Hidalgo County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1926 two-story red brick Neo-Classical courthouse with basement, flat roof, protruding metal cornice + pressed-metal cresting, concrete bands/spandrels, metal windows in vertical two-story bands, pedimented entrance with pilasters/floral medallions/dentil cornice, 1978 non-contributing north addition, jail east (not modelled). Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `875d6250-fbff-4c7c-9b3e-01a5624ea4bd` v3, score 109.5,
dist 0.0 m, area 479.9 m², Overture name
'Hidalgo County Courthouse Historic Site', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.78 'Hidalgo County Courthouse Historic Site'"]. Score 109.5 point-in-footprint, name-sim 0.78; footprint main block south + narrower north addition matches text. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-108.70795518461539, 32.348112376923076), never the
NRHP point (-108.70796806999999, 32.347978832000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -17.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 7.8 m / total 8.4 m from nomination form,
photo proportion and Overture height 6.8232269287109375. Footprint problem:
includes 1978 north addition. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Pedimented portico (8m entablature+gable pediment on columns/pilasters, floral medallion discs) replaces pyramid canopy; cornice band projected with dentils and pressed-metal cresting posts along south/east; concrete spandrel pilasters between vertical window bands; dark sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 87000897 Hidalgo County Courthouse (hidalgo)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87000897-render2.jpg, sheet
87000897-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.0/2.0/3.0/3.5 = 3.0
Verdict: HELD
Largest discrepancy: Pedimented entrance replaced by a pyramid canopy; protruding cornice and pressed-metal cresting missing
footprintProblem: merged

## Critique

Two-story flat-roof block plus lower 1978 north addition and red-brick texture match photo/text; vertical window bands have the right rhythm though pale. Concrete spandrels/bands, floral medallions, dentils and cresting do not read. Footprint includes the non-contributing addition (merged). Window regularity ok; entry/cornice silhouette fails.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87000897-s5a.jpg, 87000897-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87000897-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Pressed-metal cresting reads as a row of spikes and floral medallions do not read
footprintProblem: merged

### Re-judge critique

Two-story flat-roof red-brick block, lower north addition, vertical dark window bands, concrete spandrel pilasters, protruding cornice/dentils and pedimented entrance on columns/pilasters now match Section 7/photo, replacing the stage-3 pyramid canopy. Regression: cresting is over-regular/spiky and addition is blank, but no window irregularity; footprint includes the non-contributing addition (merged).
