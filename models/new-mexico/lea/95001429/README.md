---
nrhp_ref: '95001429'
name: Pyburn House
state: new-mexico
county: lea
city: Lovington
address: 203 Fourth St.
gers_id: 27fc1667-fde7-42da-93e1-0617306bde98
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
lon: -103.35393224166667
lat: 32.94939605
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001429
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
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
  lon: -103.35393224166667
  lat: 32.94939605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000017dbff5ba4d659c03e303663877940407bc84a82a6d659c014df9a8587794040289cdd5aa6d659c08d2a1e728e7940402db29defa7d659c0ff9d488b8e7940408c16fb26a8d659c039c1edbf84794040b5c01e13a9d659c0b03907cf847940407a1b9b1da9d659c0f3a496f7827940403f654689a7d659c082316cde82794040c803368ca7d659c0a5f3e15982794040f3d0d270a5d659c064045438827940400b13a16ca5d659c0346612f58279404053ae9575a4d659c0282e22e58279404017dbff5ba4d659c03e30366387794040
  bbox:
  - -103.354072
  - 32.9492865
  - -103.3537817
  - 32.9496626
publishable: false
---

# 95001429 — Pyburn House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Folk-architecture masonry house ~7,000sf two stories, uncut rock/dressed stone/brick patterned walls with manos/metates/fossils, slate roof with numerous projections/multiple gables, 9'2in ceilings, 18in walls, two shaded porches, main door east off 8ft porch, metal casements with bi-color brick surrounds, irregular multi-stage plan, large boulder at north wall chimney. Photos 1-3 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `27fc1667-fde7-42da-93e1-0617306bde98` v4, score 30.9,
dist 9.1 m, area 592.1 m², Overture name
None, evidence ['dist 9.1m']. Two candidates tie 30.9 at 9.1m: 95m2 west fragment rejected as too small for 7,000sf house; chosen 592m2 east/main fragment, still split/merged with wings/garage and north arm; identity assumptive, flagged. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-103.35393224166667, 32.94939605), never the
NRHP point (-103.35409343199996, 32.949615032000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 6.4 m / total 9.0 m from nomination form,
photo proportion and Overture height 3.521045207977295. Footprint problem:
split/merged complex; north arm may include neighbour/garage. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Stone wall darkened with coursed banding on all wings (patterned rock/brick read), boulder chimney cylinder at north wall, east porch enlarged (deck/shed roof/heavy posts) plus second south porch, bigger dormers, corner stones; windows dark (was red rectangles).
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Regular stripe banding deleted; walls now carry patterned stonework: irregular uncut-rock/dressed-stone/brick blocks in pale, slate and dark tones scattered in uneven courses on south, north and east facades, mano/metate discs, bi-color brick window surrounds (dark lintels, pale sills), and stone courses on the steep gable ends; wall colour lightened so the pattern reads against it.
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

# Judge — 95001429 Pyburn House (lea)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/95001429-render2.jpg, sheet
95001429-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/2.5/2.0/2.5/2.5 = 2.4
Verdict: HELD
Largest discrepancy: Patterned uncut-rock/dressed-stone/brick walls with manos/metates/fossils absent—plain tan barn-like wings
footprintProblem: merged

## Critique

Multiple gables, porch and chimney gesture at the irregular folk house, but steep stone gable ends in photos are not reproduced, dormers are token, windows are invented regular red rectangles, boulder chimney and bi-color surrounds missing. Footprint is split/merged with possible neighbour/garage in north arm; identity assumptive.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/95001429-s5a.jpg, 95001429-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 95001429-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/2.5/2.5/2.5 = 2.7
Verdict: HELD
Largest discrepancy: Patterned uncut-rock/dressed-stone/brick walls remain plain brown with regular stripe banding
footprintProblem: merged

### Re-judge critique

Multiple gables, porches, dormers, dark casements and boulder chimney gesture better than stage 3's red-window barn wings. Regression: coursed bands read as log stripes—complexity without the manos/metates/fossil stone pattern in photos—and steep stone gable ends are plain. Footprint remains merged/assumptive with possible neighbour/garage.

## Re-judge (stage 6)
Multiple gables, porches, dormers, boulder chimney and scattered irregular stone/brick blocks with mano/metate discs replace the regular stripes. Pattern remains sparse patches on plain brown walls versus the manos/metates/fossil stonework in photos, and footprint remains merged/assumptive.
Re-judge scores: 3/3/3/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Patterned stone walls remain sparse patches; merged footprint
footprintProblem: merged
