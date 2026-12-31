---
nrhp_ref: '15000606'
name: Lordsburg High School
state: new-mexico
county: hidalgo
city: Lordsburg
address: 209 Penn St.
gers_id: 65a2fb11-1b8f-41f2-8b58-1daaba07987e
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; reassigned by exact name, NRHP point 278m offset; footprint
  includes wings beyond T core
footprint_problem: too-big
lon: -108.714901278125
lat: 32.349844465625
eave_height_m: 8.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000606
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; reassigned by exact name, NRHP point 278m offset; footprint
    includes wings beyond T core
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.714901278125
  lat: 32.349844465625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002100000096067e54c32d5bc0a1f9f774d02c40401e9f35e4c42d5bc0d696f03ad12c40405aceef45c52d5bc04f2fe708cf2c4040006f8104c52d5bc0a2ff2fe8ce2c4040adb54137c52d5bc04f9143c4cd2c40400615b078c52d5bc0fcc0fae4cd2c404035c4c25ac62d5bc0400ae8cfc82c4040dc645419c62d5bc093da30afc82c40401e6beb4cc62d5bc09a6f8e84c72c4040412ac58ec62d5bc0479f45a5c72c40408e965ef6c62d5bc012088552c52c40407155d977c52d5bc0ade6ef94c42c4040d762015dc52d5bc0a799492fc52c4040dfd5bcf4c02d5bc073309b00c32c4040bbb72231c12d5bc02c9e7aa4c12c40401a3625b4c02d5bc0263d6766c12c40405c25b3d5c02d5bc0449ec9a3c02c4040989fc0e0bf2d5bc0f71a272ac02c404056b032bfbf2d5bc0d9b9c4ecc02c404028c23c1abd2d5bc04b61399dbf2c404040bfefdfbc2d5bc0d9b9c4ecc02c4040ed1f555ebc2d5bc0141a2dacc02c4040ed5003bcbb2d5bc09648fd50c42c4040fab9a129bb2d5bc096ecd808c42c40407d845094ba2d5bc058800063c72c4040711bb226bb2d5bc0ed9bfbabc72c4040e2a8818bba2d5bc0f11eb127cb2c40408e4b6606bb2d5bc062c0ed64cb2c4040ee3c96e3ba2d5bc0801b182fcc2c4040a5e0849dbd2d5bc09d2e8b89cd2c4040513e4ee2bd2d5bc00975ecfbcb2c404060c20d9dc32d5bc0848a60d2ce2c404096067e54c32d5bc0a1f9f774d02c4040
  bbox:
  - -108.7152687
  - 32.3495976
  - -108.7145108
  - 32.3501352
publishable: false
---

# 15000606 — Lordsburg High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Two-story (ground-over-basement) red brick T-plan high school, flat roofs/parapets cast-stone coping, east main facade with 4 banks of 4 windows flanking central entrance, rounded Mission Revival parapet over entry, dentil cornice, quoins, attic louvers/oculi, taller rear (west) auditorium stem with pilastered tall windows, side entries north/south. Text PDF figures; Photos PDF placeholder not digitized.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `65a2fb11-1b8f-41f2-8b58-1daaba07987e` v5, score 25.0,
dist 278.0 m, area 2421.7 m², Overture name
'Lordsburg High School', evidence ["name-sim 1.00 'Lordsburg High School'"]. Reassigned by exact name 'Lordsburg High School' + T-plan/area 2,422m2; NRHP point 278m east is a locator offset, score 25 from name only; nearest unnamed candidates rejected. Anchor vertex-mean, flagged unverified.
Anchor = footprint ring vertex-mean (-108.714901278125, 32.349844465625), never the
NRHP point (-108.71173299999998, 32.349838000000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -16.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 8.2 m / total 11.5 m from nomination form,
photo proportion and Overture height 6.586207866668701. Footprint problem:
point-offset 278m; footprint includes wings/additions beyond T core. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Floating disc deleted; projecting entry bay with stepped/rounded Mission parapet, arched entry, oculus, quoin piers; east facade now 8 dark windows/floor in two banks of four; dentil brackets, parapet coping, taller auditorium parapet, side arched entries.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Mission parapet rebuilt as a rounded arch profile (12 segmented boxes following a semicircle, trim cap and oculus) replacing the stepped blocks; rear auditorium tied to the east block with a linking volume, pilaster buttresses along both auditorium walls and a continuous coping band so the T-plan reads as one building; north wing/side elevations fenestrated; attic oculi added on the east facade.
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

# Judge — 15000606 Lordsburg High School (hidalgo)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/15000606-render2.jpg, sheet
15000606-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.0/1.5/3.0/2.5 = 2.3
Verdict: HELD
Largest discrepancy: Rounded Mission parapet over entry rendered as a floating mushroom disc
footprintProblem: merged

## Critique

Text/figures only, photos not digitized; exact-name match but NRHP point offset 278m and footprint includes wings/additions beyond T core. Red-brick texture is correct, yet massing is disjoint flat slabs, rear auditorium is not taller, east facade lacks 4 banks of 4 windows, quoins/dentils/oculi absent and windows are pale/sparse. Silhouette detail failure at entry parapet.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/15000606-s5a.jpg, 15000606-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 15000606-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Rear auditorium/wings remain disjoint flat slabs and the Mission parapet is stepped, not rounded
footprintProblem: merged

### Re-judge critique

Text/figures only. Floating disc is gone; projecting entry bay, arched entry/oculus, quoins and two banks of four dark windows per floor now match Section 7 much better than stage 3. Regression: window rhythm regularized, but side/rear elevations are blank, auditorium height is weak and footprint merges wings/additions beyond the T core.

## Re-judge (stage 6)
Text/figures only: rounded Mission parapet with oculus, projecting entry, quoins and two banks of four windows per floor match Section 7; auditorium is tied in with buttresses/coping. Rear wings remain disjoint slabs and footprint merges additions beyond the T core.
Re-judge scores: 3/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Rear auditorium/wings remain disjoint slabs beyond T core
footprintProblem: merged
