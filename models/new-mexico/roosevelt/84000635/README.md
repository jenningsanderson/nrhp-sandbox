---
nrhp_ref: '84000635'
name: Bank of Portales
state: new-mexico
county: roosevelt
city: Portales
address: 123 Main
gers_id: a63d045e-58ca-4f0c-8e9a-70c534c679c8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: offset
lon: -103.337351275
lat: 34.18701075
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000635
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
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
  lon: -103.337351275
  lat: 34.18701075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d613a7a498d559c08016a64aef174140b88a6ab697d559c07be9dca3ed174140968cadb195d559c0b56be7a0f01741406c38769a96d559c08a141450f2174140d613a7a498d559c08016a64aef174140
  bbox:
  - -103.3374416
  - 34.1869397
  - -103.3372616
  - 34.1870823
publishable: false
---

# 84000635 — Bank of Portales

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1902-03 two-story flat-roofed brick commercial bank 30x60ft, common-bond brick, brick-veneer front, projecting/corbeled brick cornice + string course with short piers/sandstone coping, 1/1 second-floor windows with rusticated sandstone sills/lintels front+east, large fixed ground window + double doors with transoms/sandstone lintels, 12ft pressed-metal ceiling inside. Photos 2-3 viewed (Citizens National Bank facade, parapet).

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `a63d045e-58ca-4f0c-8e9a-70c534c679c8` v2, score 17.4,
dist 94.6 m, area 117.0 m², Overture name
'Bank of Portales Historic Site', evidence ["name-sim 0.70 'Bank of Portales Historic Site'"]. Nearest 42.9x12.7m merged commercial strip (score 30.9) rejected by size; reassigned to named 'Bank of Portales Historic Site' footprint 15.4x7.7m (ratio 2.0 = 30x60ft) 94.6m south, NRHP point offset flagged. Anchor vertex-mean of chosen footprint.
Anchor = footprint ring vertex-mean (-103.337351275, 34.18701075), never the
NRHP point (-103.33720365299996, 34.18802100200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -48.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 7.6 m / total 8.6 m from nomination form,
photo proportion and Overture height None. Footprint problem:
reassigned named footprint; point offset 94.6m; footprint ~0.84x nomination dims. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Corbel bracket rows front+east, projected cornice and string-course bands, intermediate piers with sandstone coping, rusticated lintels/sills over front windows, rear/west windows added, awning posts; dark sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Ground-floor street facade rebuilt as a storefront: 3.1m large fixed window with mullions and bulkhead, double doors, transom lights over both, rusticated sandstone lintels; awning changed from black slab to pale metal with dark fascia edge on its posts; west lower windows and the missing east lower window added so side elevations are complete.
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

# Judge — 84000635 Bank of Portales (roosevelt)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/84000635-render2.jpg, sheet
84000635-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/3.0/2.5/3.0/3.0 = 3.0
Verdict: HELD
Largest discrepancy: Corbeled brick cornice/string course with piers and sandstone coping barely read
footprintProblem: offset

## Critique

Two-story flat-roof 30x60ft ratio, three second-floor windows, awning, ground window/doors and red-brick texture match historic Photo 2. Side elevation blank (east windows missing), rusticated sills/lintels weak. Reassigned named footprint 94.6m from NRHP point and ~0.84x nomination dims = offset.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/84000635-s5a.jpg, 84000635-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 84000635-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.0/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Ground-floor street facade reads as windows, not large fixed window/double doors with transoms
footprintProblem: offset

### Re-judge critique

Two-story flat-roof ratio, three upper windows, corbel brackets, projected cornice/string course, piers/coping, rusticated lintels/sills and dark sash improve on stage 3 versus historic photo. Regression: awning is a black floating slab, side lower wall is blank and east windows are incomplete; reassigned footprint remains offset.

## Re-judge (stage 6)
Storefront with large fixed window, double doors and transoms, paler awning, corbels/cornice/string course and completed side windows match the historic photo better. Stepped parapet/sign band still reads weakly, awning remains slab-like, and reassigned footprint remains offset.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: Stepped parapet reads weakly on an offset reassigned footprint
footprintProblem: offset
