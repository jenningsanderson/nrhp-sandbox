---
nrhp_ref: '86001159'
name: Lovin and Withers Cottages
state: arizona
county: mohave
city: Kingman
address: Eighth and Topeka
gers_id: 15ebd069-0bcd-42a2-8de0-a560f2f367be
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.04629458
lat: 35.18613768
eave_height_m: 3.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001159.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001159.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001159
sculpt: sculpt.py
anchor:
  lon: -114.04629458
  lat: 35.18613768
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000949cb8c1f5825cc0b1b49d00d497414093686e2af7825cc0871b4bb3d497414028b27b97f7825cc03b42bc64d29741405e865a2ef6825cc0fa9ae5b2d1974140949cb8c1f5825cc0b1b49d00d4974140
  bbox:
  - -114.0463618
  - 35.186087
  - -114.0462498
  - 35.1861786
publishable: false
footprint_problem: complex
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

# 86001159 — Lovin and Withers Cottages

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1916 Lovin and Withers Cottages, group of five identical adobe cottages (complex c.125x75ft), stucco, concrete foundation, low-pitch gable rolled roof, open lattice gable with wood clapboard, 1/1 double-hung wood windows, offset single original doors, concrete porch floors/columns with paired wood pillars, brick chimneys; best remaining workers cottages (inventory pp.1-2, representative photo). Text not digitized. Model is the matched single cottage only.

## Match decision

Chosen GERS `15ebd069-0bcd-42a2-8de0-a560f2f367be` v4, score 38.3, dist 1.7 m,
area 66.4 m², sources ['Microsoft ML Buildings']. score38.3 d1.7m area66.4, one of five identical cottages; other four not modelled, identity_held complex.
Anchor = footprint ring vertex-mean (-114.04629458, 35.18613768), never the NRHP point
(-114.04626095099997, 35.186078113000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.2×8.1 m block on footprint axes (u at 163.3°,
   front at +v), gable_u roof, 1 floor(s), eave 3.0 m / total 4.6 m.
2. Openings/features: front bays [0.25], door at t=0.68, 2
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): all five identical cottages modelled in a row (matched cottage centre), each with porch, offset door, window and chimney; complex placement inferred along u. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001159 Lovin and Withers Cottages

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001159-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Only one of five identical cottages modelled; complex identity unresolved
footprintProblem: complex

## Critique
Five adobe/stucco cottages, low gable rolled roof, lattice gable, offset doors, concrete porch/paired pillars, brick chimneys. Single-cottage render captures gable+full porch+offset door; lattice/chimney weak, windows show bowtie triangulation artefacts.

## Regression / detail check
Opening shapes bowtie/X in render — regression detail; silhouette otherwise simple and regular.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001159-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Complex placement inferred: five cottages in a row on a single-cottage footprint, row reads as one long merged building
footprintProblem: complex

### Critique
All five identical cottages now modelled with porches, offset doors, windows and chimneys, addressing count. Roofs merge into continuous planes, lattice/chimneys not legible, spacing/placement along u is inference.

### Regression / detail check
Count fix is evidence-based but continuous roof is a silhouette regression; bays regular, bowtie openings reduced by scale.
