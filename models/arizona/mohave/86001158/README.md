---
nrhp_ref: '86001158'
name: Livingston, Dr. David S., House
state: arizona
county: mohave
city: Kingman
address: 222 Topeka
gers_id: 1a845ced-1c45-454e-9113-7933e3670990
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05557844
lat: 35.18765892
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001158
sculpt: sculpt.py
anchor:
  lon: -114.05557844
  lat: 35.18765892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006fc9bb348f835cc0f2a1fabd03984140883fd4c78d835cc0812ed0a403984140e12b15af8d835cc0f04dd36707984140c9b5fc1b8f835cc061c1fd80079841406fc9bb348f835cc0f2a1fabd03984140
  bbox:
  - -114.0556156
  - 35.1876112
  - -114.0555227
  - 35.187729
publishable: false
footprint_problem: too-small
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

# 86001158 — Livingston, Dr. David S., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1889 Dr David S. Livingston House, Neo-Colonial Revival, 1 story 52x40ft, wood double-ogee board-and-batten, truncated pyramidal standing-seam metal roof boxed eaves, 1/1 paired/discrete multi-lite windows, central single door, Neo-Colonial porch with turned wood columns and hip roof, wood/lattice awnings; earliest remaining south-side residence (inventory pp.1-2, photo SE). Text not digitized.

## Match decision

Chosen GERS `1a845ced-1c45-454e-9113-7933e3670990` v4, score 90.0, dist 0.0 m,
area 100.6 m², sources ['Microsoft ML Buildings']. score90 point-in-footprint area100.6; footprint rect 7.9x12.7 smaller than 52x40ft inventory plan (split/too-small), model uses inventory depth, identity_held.
Anchor = footprint ring vertex-mean (-114.05557844, 35.18765892), never the NRHP point
(-114.05553586699995, 35.18765618100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×15.8 m block on footprint axes (u at 87.6°,
   front at +v), pyramid roof, 1 floor(s), eave 3.6 m / total 6.4 m.
2. Openings/features: front bays [0.2, 0.38, 0.62, 0.8], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (hipporch), documented features in sculpt.py Stage 3,
   foundation band; wall texture board, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): proportions un-swapped to 52x40ft (15.8x12.2m), paired windows with awnings, bolder turned columns and hip porch roof. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001158 Livingston, Dr. David S., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001158-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint rect 7.9x12.7m split/too-small vs 52x40ft plan; model proportions swapped/inflated depth
footprintProblem: too-small

## Critique
Neo-Colonial cottage, truncated pyramidal standing-seam metal roof, board-and-batten, central door, hip-roof porch on turned columns, awnings. Render pyramid metal-grey roof and porch credible; openings sparse, turned columns/awnings not legible.

## Regression / detail check
Windows regular; roof silhouette good; porch detail simplified.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001158-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Split/too-small footprint vs 52x40ft plan; porch, turned columns and awnings not legible in render
footprintProblem: too-small

### Critique
Proportions un-swapped to 52x40ft, paired windows/awnings and bolder hip porch claimed; truncated pyramidal metal roof credible. Rendered elevations sparse/blank and porch at far edge.

### Regression / detail check
No major regression; roof silhouette good, window regularity ok but sparse.
