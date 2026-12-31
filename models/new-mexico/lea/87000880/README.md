---
nrhp_ref: '87000880'
name: Lea County Courthouse
state: new-mexico
county: lea
city: Lovington
address: 100 blk. Main St.
gers_id: 2d321740-5f44-470b-b195-6b9fd3786858
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
lon: -103.3477698625
lat: 32.9463451125
eave_height_m: 10.8
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000880
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -103.3477698625
  lat: 32.9463451125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006d14a3f842d659c0cc7d721420794040e3cb9fca44d659c01f7ccd17207940406c6a8fcd44d659c0fecbfff51b794040dad9a1ab3ed659c045926ae91b7940403ffed2a23ed659c03f068607287940407fcd830541d659c0bc838e0c28794040d3cbde0841d659c03be52c472379404079358af642d659c08fe3874a237940406d14a3f842d659c0cc7d721420794040
  bbox:
  - -103.3479494
  - 32.9461643
  - -103.347573
  - 32.9465347
publishable: false
---

# 87000880 — Lea County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Art Deco blond brick courthouse (now Lovington City Hall): central three-story section + two-story wing surrounding, stepped symmetrical west facade with five wall planes/roof levels, flat roofs, metal windows in vertical bands with Indian-motif spandrels, third-story bas-relief panels, stylized diagonal piers at entry, thunderbird/Zia ornament, Deco light standards. Photo 1 viewed. Exact-name Lea County Courthouse footprint 294m NE is the later courthouse, rejected.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `2d321740-5f44-470b-b195-6b9fd3786858` v2, score 90.0,
dist 0.0 m, area 962.2 m², Overture name
'Lovington City Hall', evidence ['point-in-footprint', 'dist 0.0m']. Score 90 point-in-footprint, named Lovington City Hall (historic courthouse reuse); L footprint 35.2x40.9m incl. wings. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.3477698625, 32.9463451125), never the
NRHP point (-103.34789755799994, 32.946286196000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 10.8 m / total 12.2 m from nomination form,
photo proportion and Overture height 4.458800315856934. Footprint problem:
complex wings merged. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Floating band deleted; west facade rebuilt in three stepped planes with vertical dark window bands, diagonal-pier entry surround, thunderbird disc, bas-relief panels; parapet coping at each roof level (center/wings).
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: West facade rebuilt in five ascending planes (8.6/10.0/11.4m stepped planes to a 12.6m central pier with trim cap) so the three-story stepped symmetry reads instead of low slabs; vertical window bands widened to 1.85m and run near-full height with Indian-motif spandrel panels between floors; thunderbird disc enlarged with Zia cross bars above the entry; diagonal entry piers enlarged; superseded stage-3 centre block deleted.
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

# Judge — 87000880 Lea County Courthouse (lea)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87000880-render2.jpg, sheet
87000880-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.0/2.0/1.5/3.5/3.0 = 2.4
Verdict: HELD
Largest discrepancy: Stepped symmetrical west facade with five planes/roof levels collapsed into low slabs; some windows float detached
footprintProblem: merged

## Critique

Blond-brick tone is right and central/wings idea is present, but three-story center, diagonal entry piers, thunderbird/Zia ornament, bas-relief panels and vertical window bands do not read versus photos. Floating window panels are a clear regression/detail defect. L footprint merges complex wings.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87000880-s5a.jpg, 87000880-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87000880-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 2.5/2.5/2.5/3.5/3.0 = 2.8
Verdict: HELD
Largest discrepancy: Three-story stepped west facade still collapses into low slabs with sparse vertical slits
footprintProblem: merged

### Re-judge critique

Floating band is removed and stepped planes, entry piers/disc, relief panels and parapet copings are present, with blond-brick tone correct. But versus Section 7/photos the central three-story mass, five-plane symmetry, thunderbird/Zia ornament and dense vertical window bands still do not read. Regression: no floating windows now, yet openings are under-scaled and L footprint merges complex wings.

## Re-judge (stage 6)
Five stepped planes, taller centre, wider vertical bands, spandrels and enlarged thunderbird/Zia disc are present in blond brick. Versus photos the three-story stepped symmetry still collapses into low slabs, window bands look sparse/detached from several azimuths, and L footprint merges complex wings.
Re-judge scores: 2.5/2.5/3/3.5/3 = 2.9
Verdict: HELD
Largest discrepancy: Three-story stepped facade still collapses into low slabs
footprintProblem: merged
