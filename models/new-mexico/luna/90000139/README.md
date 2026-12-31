---
nrhp_ref: '90000139'
name: US Post Office--Deming Main
state: new-mexico
county: luna
city: Deming
address: 201 W. Spruce St.
gers_id: b013778d-a45b-4aec-9bf8-aa6604143def
overture_version: 2
status: finished
held_reason: null
footprint_problem: none
lon: -107.76022218235295
lat: 32.2676327
eave_height_m: 6.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000139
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
  lon: -107.76022218235295
  lat: 32.2676327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000006d7eb218abf05ac0a9609edf41224040731074b4aaf05ac05ec1919b3c224040e516a9e6a8f05ac0cf90e0fc3c224040c7e6f406a9f05ac0637891ae3e2240406f0388cca6f05ac0b0fb33283f224040ab0a687da5f05ac086d8aa6e3f224040db8e0475a5f05ac009d16bfd3e224040b85f9912a4f05ac05d2beb483f2240400be82a82a4f05ac0363d2828452240409985d107a6f05ac03ce6f2d5442240400acbe9fca5f05ac066ad5747442240404b89c9c0a6f05ac05442661d4422404057d8c2e2a6f05ac0b9a57ad745224040153f2196a8f05ac01e577e74452240403f90bc73a8f05ac05aeb30cb43224040afe94141a9f05ac01f01929f432240403e761728a9f05ac0eaab5049422240406d7eb218abf05ac0a9609edf41224040
  bbox:
  - -107.7604429
  - 32.2674746
  - -107.7600142
  - 32.2677564
publishable: true
---

# 90000139 — US Post Office--Deming Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Single-story red brick Classical Revival post office on raised basement, original five flat-arched bays south facade, centered entry double doors/three-light transom, limestone surrounds + airplane relief panel, entry stairs square brick buttresses cast-stone caps, 1967 wings east (26ft, projects 2ft) and west (37ft, projects 18ft, two-story) plain brick with cast-stone water/belt/coping, flat built-up roof. Photo 1 viewed.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `b013778d-a45b-4aec-9bf8-aa6604143def` v2, score 103.6,
dist 0.0 m, area 728.7 m², Overture name
'Deming Post Office', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.55 'Deming Post Office'"]. Score 103.6 point-in-footprint name Deming Post Office; footprint shape matches original + projecting wings. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-107.76022218235295, 32.2676327), never the
NRHP point (-107.76009710599999, 32.26766310900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   7.5°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 6.2 m / total 7.4 m from nomination form,
photo proportion and Overture height 4.230957984924316. Footprint problem:
includes 1967 wings (documented). Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Floating whole-complex bands and stray pole deleted; parapet coping/water-table per volume (original+1967 wings); five flat-arched bays framed in limestone with relief panel, buttress caps, wide steps; wing windows added; dark sash.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 90000139 US Post Office-Deming Main (luna)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/90000139-render2.jpg, sheet
90000139-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.0/2.5/2.0/3.0/3.5 = 2.8
Verdict: HELD
Largest discrepancy: Floating band wireframes surround the building; five flat-arched bays pale and weak
footprintProblem: none

## Critique

Original block plus documented 1967 east/west wings massing and red-brick texture match footprint/photo, so footprint problem none. Limestone surrounds, airplane relief, entry buttresses/caps, cast-stone water/belt/coping do not read; stray band outlines are a regression artifact. Windows regular but under-detailed.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/90000139-s5a.jpg, 90000139-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 90000139-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Airplane/locomotive/steamer relief panels are token and rear elevations are blank
footprintProblem: none

### Re-judge critique

Original block plus 1967 east/west wings, flat roof, red-brick texture, five flat-arched bays framed in limestone, relief panel, buttress caps, per-volume coping/water-table and steps now match Section 7/photo. Regression vs stage 3: floating wireframe bands/stray pole are gone and window rhythm is regular; limestone detail remains simplified.
