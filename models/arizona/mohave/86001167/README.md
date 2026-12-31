---
nrhp_ref: '86001167'
name: Sargent, Mrs. M. P., House
state: arizona
county: mohave
city: Kingman
address: 426 Topeka
gers_id: f3d1ce8e-d597-40d5-a025-34f3c8084f89
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05191109
lat: 35.18739911
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001167.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001167.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001167
sculpt: sculpt.py
anchor:
  lon: -114.05191109
  lat: 35.18739911
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000089867b1b51835cc0a950dd5cfc974140add2270351835cc036470cf1fe974140f9bf232a54835cc0715fbd40ff9741407654354154835cc0795677d1fc9741404760072953835cc049a4c8b5fc974140db36e73b53835cc07aa466b4fa974140474c9a5052835cc0c76fc09dfa9741401195fc3e52835cc00282397afc97414089867b1b51835cc0a950dd5cfc974140
  bbox:
  - -114.0520175
  - 35.1873357
  - -114.0518196
  - 35.1874772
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

# 86001167 — Sargent, Mrs. M. P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1897 Mrs M.P. Sargent House, Queen Anne Cottage, 1 story 40x48ft, wood wide clapboard, wood-post foundation, steep-pitch gable asphalt roof boxed eaves, 2/2 double-hung paired windows, two single original doors on porch, concrete porches with wood posts (2 porches), shingles under gable (inventory pp.1-2, photo NW). Text not digitized.

## Match decision

Chosen GERS `f3d1ce8e-d597-40d5-a025-34f3c8084f89` v4, score 39.5, dist 0.5 m,
area 182.0 m², sources ['Microsoft ML Buildings']. score39.5 d0.5m area182.0 rect17.5x15 close to 40x48ft plan, margin25.2.
Anchor = footprint ring vertex-mean (-114.05191109, 35.18739911), never the NRHP point
(-114.05186767199996, 35.18738657700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×12.2 m block on footprint axes (u at -93.4°,
   front at +v), gable_u roof, 1 floor(s), eave 3.6 m / total 6.4 m.
2. Openings/features: front bays [0.18, 0.82], door at t=0.38, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): two distinct porches (partition, separate roofs/steps) with two doors, paired 2/2 windows, shingled gable band. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001167 Sargent, Mrs. M. P., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001167-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two porches and two single doors collapsed into one full porch/one door; paired 2/2 windows simplified
footprintProblem: none

## Critique
Queen Anne cottage 40x48ft, steep gable, wide clapboard, shingles under gable, two concrete porches with wood posts. Render size matches plan, gable+porch credible; dual-porch/dual-door identity lost.

## Regression / detail check
Windows regular but unpaired; gable shingle detail weak.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001167-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Two porches/doors and paired 2/2 windows still not legible; shingled gable band reads as black stripe
footprintProblem: none

### Critique
Two distinct porches with partition/separate roofs/steps, two doors, paired windows and shingle band added; size/footprint fit 40x48ft plan, steep gable credible. Front detail hidden under porch roof in render.

### Regression / detail check
Black band is a material/detail regression; windows regular, dual-porch silhouette only weakly separated.
