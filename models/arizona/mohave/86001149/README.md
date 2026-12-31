---
nrhp_ref: '86001149'
name: Householder, Ross E., House
state: arizona
county: mohave
city: Kingman
address: 431 Spring St.
gers_id: 5e2aafb2-c06d-482d-a764-bea52fdd011a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05129198
lat: 35.19184256
eave_height_m: 3.3
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001149
sculpt: sculpt.py
anchor:
  lon: -114.05129198
  lat: 35.19184256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e662c21e49835cc06f0b3b3190984140ecdade6e49835cc053324ae18b9841402fd3403d47835cc0bfe83c748b984140295b24ed46835cc0dac12dc48f984140e662c21e49835cc06f0b3b3190984140
  bbox:
  - -114.051357
  - 35.1917558
  - -114.051204
  - 35.1919004
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001149 — Householder, Ross E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1916-23 Ross E. Householder Bungalow, concrete (only concrete bungalow of period), stucco pebbledash walls, clapboard under gables, medium gable asphalt roof, open lattice vent under gable, 1/1 windows with sidelights, offset single entry, full-length concrete porch, 3 steps, tapered wood columns (inventory pp.1-2, photo N). Text not digitized.

## Match decision

Chosen GERS `5e2aafb2-c06d-482d-a764-bea52fdd011a` v1, score 23.1, dist 16.9 m,
area 179.7 m², sources ['OpenStreetMap']. chosen candidate idx1 score23.1 d16.9m area179.7 west of NRHP point fitting 431 Spring address order; top candidate b2a55b (264m2, east) rejected as wrong/larger neighbour. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-114.05129198, 35.19184256), never the NRHP point
(-114.05105316199996, 35.19169296700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.3×14.7 m block on footprint axes (u at -6.8°,
   front at +v), gable_u roof, 1 floor(s), eave 3.3 m / total 5.3 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.62, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): model cut to 30x28ft plan, full porch rescaled with tapered columns, entry sidelights, enlarged lattice vent. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001149 Householder, Ross E., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001149-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model 12.3x14.7m (181m2) vs form 30x28ft (78m2); chosen candidate is assumptive idx1 and far larger than historic plan
footprintProblem: too-big

## Critique
Concrete/stucco-pebbledash bungalow, medium gable, lattice gable vent, sidelights, offset entry, full-length concrete porch on tapered columns. Render shows full porch and gable but front orientation/openings sparse, vent/sidelights not legible, scale inflated.

## Regression / detail check
Bays regular; porch silhouette ok; gable vent detail missing, no regression beyond scale.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001149-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Assumptive footprint 179.7m2 vs 30x28ft plan; full porch/sidelights/lattice vent not legible in render
footprintProblem: too-big

### Critique
Model cut to 30x28ft and porch rescaled with tapered columns, sidelights and enlarged vent claimed, but render shows porch only at far edge, roof planes confused, entry rhythm lost.

### Regression / detail check
Detached column and black triangular foundation band are regressions vs stage-3; openings regular but sparse.
