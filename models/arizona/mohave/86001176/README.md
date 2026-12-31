---
nrhp_ref: '86001176'
name: White, Dr. Toler R., House
state: arizona
county: mohave
city: Kingman
address: 509 Spring St.
gers_id: 945c58a2-2e2f-4bfe-9644-f108f9ffb51a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05052803
lat: 35.19172205
eave_height_m: 3.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001176
sculpt: sculpt.py
anchor:
  lon: -114.05052803
  lat: 35.19172205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d0f8742b3a835cc0462234828d984140c918c4ac3c835cc0281df68c8e984140fe9eb3603d835cc06c1e2c088a98414010525cfa3c835cc0c5f363dd899841406a83b8173d835cc0f591a5208998414058eab4c93c835cc04962eeff8898414052fccee53c835cc0b4bcbc4a889841405f7f129f3b835cc08580d7c2879841409a0d8d823b835cc0192609788898414017467a513b835cc09170106388984140ac7b1ae63a835cc077989b148b984140be45cc913a835cc00c2a60f18a984140d0f8742b3a835cc0462234828d984140
  bbox:
  - -114.0506212
  - 35.1916431
  - -114.0504254
  - 35.1918503
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001176 — White, Dr. Toler R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1916 Dr Toler R. White House, Bungalow, 1 story 55x40ft, adobe with stucco sheathing, low-pitch gable asphalt roof open eaves, 2/2 and 1/1 double-hung plus plate-glass concrete triplet windows, single central door offset to west of porch, partial porch on tapered columns, concrete steps/floor; only adobe bungalow in Kingman (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `945c58a2-2e2f-4bfe-9644-f108f9ffb51a` v2, score 34.1, dist 5.9 m,
area 257.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score34.1 d5.9m area257.1 margin15.4; footprint deeper than plan (addition), model main block.
Anchor = footprint ring vertex-mean (-114.05052803, 35.19172205), never the NRHP point
(-114.05050792999998, 35.19158954300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.3×12.2 m block on footprint axes (u at -14.4°,
   front at +v), gable_u roof, 1 floor(s), eave 3.3 m / total 5.2 m.
2. Openings/features: front bays [0.2, 0.8], door at t=0.42, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (partial), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): width toward 55ft plan, plate-glass triplet windows, tapered columns on pedestals on partial porch. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001176 White, Dr. Toler R., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001176-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Plate-glass concrete triplet windows and partial-porch tapered columns not distinguished; footprint deeper than 55x40ft plan
footprintProblem: none

## Critique
Adobe/stucco bungalow, low gable open eaves, 2/2+1/1 and triplet windows, central door offset to porch, partial porch. Render gable+partial porch+stucco credible; opening types homogenised.

## Regression / detail check
Bays regular; triplet-window detail missing; no invented ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001176-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Plate-glass triplet windows and partial-porch tapered columns at far edge not legible; footprint deeper than 55x40ft plan
footprintProblem: none

### Critique
Width toward 55ft plan, triplet windows and tapered columns on pedestals added; adobe/stucco palette and low gable/partial porch credible. Opening types homogenised in render.

### Regression / detail check
No invented ornament; bays regular, triplet detail lost at render angle.
