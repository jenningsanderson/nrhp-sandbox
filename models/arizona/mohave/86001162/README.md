---
nrhp_ref: '86001162'
name: Lefever House
state: arizona
county: mohave
city: Kingman
address: 525 E. Oak St.
gers_id: 00889dbd-b60e-4db8-a95c-870d4d92790f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04997418
lat: 35.19064153
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001162
sculpt: sculpt.py
anchor:
  lon: -114.04997418
  lat: 35.19064153
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cd7e935c34835cc04afd063763984140db070f8931835cc033a7cb6262984140ff6d60bc30835cc00b85beaa69984140db6333d131835cc0dc5c46fb699841409fd5b8ed31835cc0a15e3af7689841403f3d111f33835cc0d671fc5069984140e667d94933835cc0bf3566c86798414027e19dd733835cc0d1a057f267984140cd7e935c34835cc04afd063763984140
  bbox:
  - -114.0500709
  - 35.1905025
  - -114.0498496
  - 35.1907343
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001162 — Lefever House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

ca.1900 Lefever House, Craftsman Bungalow, wood wide clapboard, concrete foundation, low-pitch gable asphalt roof, bracketed open gable front, plate-glass fixed front windows, central entry, L-shaped porch with columns sheathed in clapboard, concrete steps/wood floor, chimney on west end; oldest wood-frame bungalow remaining (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `00889dbd-b60e-4db8-a95c-870d4d92790f` v4, score 38.4, dist 1.6 m,
area 347.1 m², sources ['Microsoft ML Buildings']. score38.4 d1.6m area347.1; footprint rect 15.9x25 merged with rear addition/garage, model main block, identity_held too-big.
Anchor = footprint ring vertex-mean (-114.04997418, 35.19064153), never the NRHP point
(-114.04994369999997, 35.19049422300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×16.0 m block on footprint axes (u at -10.2°,
   front at +v), gable_u roof, 1 floor(s), eave 3.4 m / total 5.6 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): depth cut (merged rear addition excluded), L-porch side leg with sheathed columns, wide plate-glass front windows, full-height west chimney. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001162 Lefever House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001162-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: L-shaped porch, plate-glass front windows and west chimney not legible; footprint merged with rear addition/garage (347.1m2)
footprintProblem: merged

## Critique
Craftsman bungalow 50x40ft, low gable, bracketed open gable front, plate-glass fixed front windows, central entry, L-porch with clapboard-sheathed columns. Render long gable block, porch only at far end, openings sparse.

## Regression / detail check
Bays regular but front rhythm lost; chimney/gable-bracket silhouette missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001162-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged footprint 347.1m2 with rear addition/garage; plate-glass front windows not legible
footprintProblem: merged

### Critique
Depth cut excluding rear addition, L-porch side leg with sheathed columns, wide plate-glass windows and full-height west chimney added. Render front rhythm still weak, chimney small at rear, openings sparse.

### Regression / detail check
L-porch silhouette improved, no invented detail; bays regular but front plate glass lost.
