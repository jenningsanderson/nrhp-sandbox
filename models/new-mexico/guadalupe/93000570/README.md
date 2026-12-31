---
nrhp_ref: '93000570'
name: Grzelachowski, Alexander, House and Store
state: new-mexico
county: guadalupe
city: Puerto de Luna
address: SW of jct. of NM 91 and NM 203
gers_id: d4287fc9-975d-4337-a5fa-785bea0baf66
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
lon: -104.62403955
lat: 34.8301616
eave_height_m: 3.4
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000570
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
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
  lon: -104.62403955
  lat: 34.8301616
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000490e7d1cf2275ac037e73b53436a4140213f1bb9ee275ac008556af6406a41404546ac6aee275ac0ea7d3e25426a41406c150ecef1275ac018101082446a4140490e7d1cf2275ac037e73b53436a4140
  bbox:
  - -104.6241523
  - 34.8301075
  - -104.6239268
  - 34.8302157
publishable: false
---

# 93000570 — Grzelachowski, Alexander, House and Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Territorial one-story long rectangular sandstone house/store, plastered white main (east) facade, low-pitched metal side-gable roof, long portal across entire facade on eight squared posts on sandstone blocks, three doors + four large double-hung windows with pedimented Territorial trim, light-green painted trim, two rooms deep, auxiliary adobe rooms. Photos 1-3 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `d4287fc9-975d-4337-a5fa-785bea0baf66` v4, score 18.0,
dist 22.0 m, area 90.0 m², Overture name
None, evidence ['dist 22.0m']. Nearest 22.0m score 18.0; long thin 20.5x4.4m footprint matches long facade/portal but is too shallow for two-rooms-deep plan (fragment/roof edge, Overture height 0.59m suggests ruin/low walls); larger 375m2 candidate 28.5m rejected as auxiliary/complex. Assumptive, flagged.
Anchor = footprint ring vertex-mean (-104.62403955, 34.8301616), never the
NRHP point (-104.62412963299994, 34.830435188000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -22.9°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 3.4 m / total 4.9 m from nomination form,
photo proportion and Overture height 0.5906354784965515. Footprint problem:
assumptive-nearest; shallow fragment, low Overture height. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Portal posts squared on sandstone blocks with deck; pedimented lintels over all three doors/four windows; roof lowered to low pitch; accent darkened to deep green so sash reads dark, not solid pale green. Shallow footprint unchanged.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Two-rooms-deep plan modelled behind the shallow footprint fragment: rear room volume with shed roof, rear windows/door, plus auxiliary adobe rooms at the east end, so the building no longer reads as a 4.4m-deep sliver; portal posts slimmed and changed from thick green to pale squared posts with green capitals on sandstone blocks (duplicate stage-3 columns deleted); pedimented lintels projected so trim reads under the tighter roof overhang.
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

# Judge — 93000570 Grzelachowski House and Store (guadalupe)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/93000570-render2.jpg, sheet
93000570-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.0/3.5/3.0/2.0 = 3.0
Verdict: HELD
Largest discrepancy: 20.5x4.4m shallow fragment cannot hold the two-rooms-deep plan
footprintProblem: too-small

## Critique

Long portal on eight posts, three doors/four windows rhythm, white plaster texture and low side-gable idea match Photos 1-3 best in this tranche. Green trim is over-applied as solid green doors/windows, pedimented Territorial trim weak, roof thick/steep. Assumptive shallow footprint = too-small, capping verdict despite good facade.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/93000570-s5a.jpg, 93000570-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 93000570-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.0/2.0 = 3.1
Verdict: HELD
Largest discrepancy: 20.5x4.4m shallow fragment still cannot hold the two-rooms-deep plan
footprintProblem: too-small

### Re-judge critique

Long portal on squared posts/sandstone blocks, three-door/four-window rhythm, pedimented lintels, white plaster and lower roof match Photos 1-3; dark-green sash is less solid than stage 3. Regression: portal posts are thick/green and trim hides under the roof, but facade rhythm is regular; too-small footprint caps the verdict.

## Re-judge (stage 6)
Long portal on slim pale posts/sandstone blocks, three-door/four-window rhythm, pedimented lintels and white plaster match Photos 1-3; rear rooms now give two-rooms-deep mass. Roof/auxiliary volumes are over-complex and the 20.5x4.4m shallow fragment still caps footprint fit.
Re-judge scores: 3.5/3.5/3.5/3/2 = 3.1
Verdict: HELD
Largest discrepancy: Shallow too-small footprint fragment caps fit
footprintProblem: too-small
