---
nrhp_ref: '86001148'
name: House at 519 Golconda
state: arizona
county: mohave
city: Kingman
address: 519 Golconda
gers_id: dc0f2199-5689-41c2-92c2-dc300e17b0e1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05112342
lat: 35.18582636
eave_height_m: 3.1
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001148
sculpt: sculpt.py
anchor:
  lon: -114.05112342
  lat: 35.18582636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d0cda38746835cc0a65fc724c897414066378eb344835cc0bebb3a6cc7974140b994a93844835cc0a49b0eaeca97414059cb530c46835cc08c3f9b66cb974140d0cda38746835cc0a65fc724c8974140
  bbox:
  - -114.0511798
  - 35.1857734
  - -114.0510389
  - 35.1858948
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001148 — House at 519 Golconda

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1897 Indigenous Cottage, 1 story 35x30ft, wood board-and-batten, steep gable built-up roof, boxed eaves, original 1/1 discrete windows, central entry under independent shed porch on wood posts; one of two remaining Indigenous board-and-batten cottages (inventory pp.1-2, photo SW). Text not digitized.

## Match decision

Chosen GERS `dc0f2199-5689-41c2-92c2-dc300e17b0e1` v4, score 26.7, dist 13.3 m,
area 118.0 m², sources ['Microsoft ML Buildings']. score26.7 d13.3m area118.0 margin4.6; nearest<=25m assumptive, identity_held; 451m2 neighbour rejected as too large.
Anchor = footprint ring vertex-mean (-114.05112342, 35.18582636), never the NRHP point
(-114.05105202099998, 35.18565422300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.4×11.3 m block on footprint axes (u at 166.4°,
   front at +v), gable_v roof, 1 floor(s), eave 3.1 m / total 5.8 m.
2. Openings/features: front bays [0.25, 0.75], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (shedporch), documented features in sculpt.py Stage 3,
   foundation band; wall texture board, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): board-and-batten verticals on front/side modelled walls, square shed-porch posts and beam, enlarged gable window. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001148 House at 519 Golconda

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001148-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Shed porch and board-and-batten texture weak; openings sparser than photo
footprintProblem: none

## Critique
1897 Indigenous cottage, 35x30ft, steep gable built-up roof, boxed eaves, central entry under independent shed porch on wood posts. Render captures steep gable massing and porch; walls read plain tan rather than dark board-and-batten, 1/1 windows simplified. Footprint 118m2 vs 98m2 plan, assumptive identity noted.

## Regression / detail check
Windows regular; silhouette good; porch posts thin, no chimney/signage in evidence.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001148-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Mean below bar: board-and-batten verticals cover only part of side wall and openings sparse/bowtie; assumptive identity (margin 4.6)
footprintProblem: none

### Critique
Steep gable, independent shed porch on square posts/beam and enlarged gable window now legible; board verticals visible front/side. Walls still plain tan over much of side, 1/1 windows simplified.

### Regression / detail check
Improved vs stage-3 with no added complexity; porch silhouette correct, window regularity ok.
