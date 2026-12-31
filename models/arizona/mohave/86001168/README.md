---
nrhp_ref: '86001168'
name: Sullivan, G. H., Lodging House
state: arizona
county: mohave
city: Kingman
address: 218 E. Oak
gers_id: f4eb3623-2d67-4ec2-b87c-8a39276159b5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0552652
lat: 35.19061572
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001168
sculpt: sculpt.py
anchor:
  lon: -114.0552652
  lat: 35.19061572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000030bec3488a835cc0c1e5b16664984140c0f4ac5a88835cc05677764364984140d2037a3c88835cc07d8857a36898414042cd902a8a835cc0e8f692c66898414030bec3488a835cc0c1e5b16664984140
  bbox:
  - -114.0553152
  - 35.1905598
  - -114.0551902
  - 35.1906975
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001168 — Sullivan, G. H., Lodging House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1911 G.H. Sullivan Lodging House, Neo-Colonial Revival, 2.5 stories 50x30ft, native tufa stone, low-pitch hip asphalt roof boxed broad overhangs, stone lintels/sills, 1/1 double-hung discrete windows, 2-story original porch with 2nd-story enclosed balustrade full width, hip-roof dormer on front slope, main facade random ashlar stone (inventory pp.1-2, photo SW). Text not digitized.

## Match decision

Chosen GERS `f4eb3623-2d67-4ec2-b87c-8a39276159b5` v4, score 90.0, dist 0.0 m,
area 158.5 m², sources ['Microsoft ML Buildings']. score90 point-in-footprint area158.5 rect14.8x10.7.
Anchor = footprint ring vertex-mean (-114.05526520, 35.19061572), never the NRHP point
(-114.05521076499997, 35.19057749900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×10.7 m block on footprint axes (u at 87.5°,
   front at +v), hip roof, 2 floor(s), eave 6.6 m / total 9.0 m.
2. Openings/features: front bays [0.18, 0.38, 0.62, 0.82], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (balcony2), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): full-width 2-story porch deepened with square posts and solid enclosed balustrade; front hip dormer rebuilt with window. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001168 Sullivan, G. H., Lodging House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001168-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: 2-story full-width porch with enclosed 2nd-story balustrade reduced to a sliver; front hip dormer mangled
footprintProblem: none

## Critique
2.5-story tufa-stone Neo-Colonial, low hip roof broad overhangs, stone lintels/sills, 2-story porch, hip dormer. Render hip+stone palette and footprint fit good; defining balcony porch and dormer not readable.

## Regression / detail check
Openings regular; dormer silhouette broken; balustrade absent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001168-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Full-width 2-story porch/balustrade at far edge not legible; front hip dormer still mangled cluster
footprintProblem: none

### Critique
Porch deepened with square posts and solid enclosed balustrade, dormer rebuilt with window; low hip, tufa-stone palette and footprint fit good. Side openings sparse, stone lintels/sills weak.

### Regression / detail check
Dormer silhouette remains broken (regression not fixed); openings regular, balustrade absent in render.
