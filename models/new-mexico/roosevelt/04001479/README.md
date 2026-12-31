---
nrhp_ref: 04001479
name: Midway Service Station
state: new-mexico
county: roosevelt
city: Kenna
address: 38797 US 70
gers_id: a543cd25-51b9-4859-9319-d66af4ea17c5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -103.772254475
lat: 33.841997625000005
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001479
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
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
  lon: -103.772254475
  lat: 33.841997625000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000046dfeef66af159c01c5cdf2ccaeb404027d1dc546ef159c093a6e617caeb40401b99ec446ef159c0f6b292fbc2eb404005076ae76af159c0eaa8b40fc3eb404046dfeef66af159c01c5cdf2ccaeb4040
  bbox:
  - -103.7723591
  - 33.8418879
  - -103.7721499
  - 33.8421074
publishable: false
---

# 04001479 — Midway Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

1938-54 Mission/Spanish Colonial Revival service station, buff brick with red-brick accent bands, stepped parapets on three elevations with concrete capstones/shield panels, red metal tile pent roofs, 33ft canopy on riveted girders/posts over pump islands, display windows + sales entry behind canopy, east drugstore entry with glass-block surround/transom, west restroom volume; separate freestanding garage west (alt footprint, not modelled). Photos 2-3 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `a543cd25-51b9-4859-9319-d66af4ea17c5` v2, score 31.2,
dist 8.8 m, area 455.5 m², Overture name
None, evidence ['dist 8.8m']. Nearest 8.8m score 31.2; 19.3x24.3m footprint includes main building + canopy; 61m2 west alt is separate garage, rejected for main ref. Assumptive US 70 road identity, flagged.
Anchor = footprint ring vertex-mean (-103.772254475, 33.841997625000005), never the
NRHP point (-103.77244621699998, 33.842118206000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 4.4 m / total 5.6 m from nomination form,
photo proportion and Overture height 2.8130860328674316. Footprint problem:
includes canopy; garage separate. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Canopy shrunk to ~10.4m (33ft) wide x 7m deep on two posts with fascia/girders; stepped parapet with capstones and shield discs on building front; red pent roof strip; display windows enlarged dark; east glass-block entry panel with grid rails.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Red pent roof cut back to a narrow strip below the front parapet plus matching side pent strips (duplicate building-wide red slabs deleted); canopy top changed from red roof material to pale trim with red fascia/girders so it no longer reads as a red slab; front/side parapets thickened with concrete capstones and stepped side parapets; shield discs given red centres; red-brick accent band re-asserted over buff brick.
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

# Judge — 04001479 Midway Service Station (roosevelt)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/04001479-render2.jpg, sheet
04001479-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.0/2.0/2.0/3.0/3.0 = 2.4
Verdict: HELD
Largest discrepancy: 33ft canopy and red pent roofs expanded into huge red flat slabs burying the building
footprintProblem: too-big

## Critique

Buff-brick tone, stepped parapet idea and canopy posts are present, but parapets read as thin fins, display windows/sales entry behind canopy and east glass-block drugstore entry are missing, shield panels absent. Footprint includes canopy (too-big); separate garage correctly excluded. Silhouette is canopy-slab, not Mission/Spanish Revival station.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/04001479-s5a.jpg, 04001479-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 04001479-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.5/3.0/3.0 = 3.1
Verdict: HELD
Largest discrepancy: Red pent roofs expand into a building-wide flat red slab burying the buff/red brick station
footprintProblem: too-big

### Re-judge critique

Canopy is now near 33ft scale on two posts, stepped parapet/capstones/shield discs, display glass and east glass-block panel read versus stage 3's huge canopy slabs. Regression: parapets still read as fins and the main roof plane is the wrong silhouette for Mission/Spanish Revival pent roofs; footprint includes canopy (too-big).

## Re-judge (stage 6)
Canopy at near 33ft scale on two posts, stepped parapets/capstones, shield discs, display glass and glass-block panel read; red pent strips no longer bury the facade. Square block still swallows the station/canopy relationship in Photos 2-3 and parapets remain fin-like from the sides.
Re-judge scores: 3/3/3.5/3/3 = 3.1
Verdict: HELD
Largest discrepancy: Footprint includes canopy, making a square block of the station
footprintProblem: too-big
