---
nrhp_ref: '86001177'
name: Williams, E. B., House
state: arizona
county: mohave
city: Kingman
address: 531 E. Oak St.
gers_id: 42002ba5-a3ec-4346-9206-3d9e1c995e03
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05048675
lat: 35.19065841
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001177
sculpt: sculpt.py
anchor:
  lon: -114.05048675
  lat: 35.19065841
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000ac30c73c3c835cc025a5ea6866984140a0b657303b835cc07214200a669841402f88484d3b835cc0f682aa2c659841401247c3ce39835cc05b069ca5649841404e34fe3339835cc065fed137699841402f151bf33a835cc0b2af86d56998414006ad76033b835cc0d06c0d5b6998414017e7b9cf3b835cc0d0c831a3699841403b8f8aff3b835cc0a77dce3868984140ac30c73c3c835cc025a5ea6866984140
  bbox:
  - -114.0505516
  - 35.1905715
  - -114.0503664
  - 35.1907298
publishable: false
footprint_problem: too-big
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

# 86001177 — Williams, E. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1887 E.B. Williams House, Queen Anne Cottage, 1 story 35x35ft, wood wide clapboard, tongue-and-groove enclosed porch corner, cut shingles in gable ends, steep-pitch gable corrugated-metal roof, enclosed multi-lite window in gable, fixed plate/paired/discrete 1/1 windows, offset porch single door flanked by large window, enclosed 3/4 east side porch, open west porch square columns; address corrected 513 to 531 E Oak (inventory pp.1-2 photo NE; Text PDF is address amendment only).

## Match decision

Chosen GERS `42002ba5-a3ec-4346-9206-3d9e1c995e03` v4, score 36.3, dist 3.7 m,
area 202.7 m², sources ['Microsoft ML Buildings']. score36.3 d3.7m area202.7 margin19.2; duplicate claim by 86001179 rejected there in favour of western footprint.
Anchor = footprint ring vertex-mean (-114.05048675, 35.19065841), never the NRHP point
(-114.05049055199999, 35.19055262400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×10.7 m block on footprint axes (u at -12.3°,
   front at +v), gable_v roof, 1 floor(s), eave 3.6 m / total 6.6 m.
2. Openings/features: front bays [0.25], door at t=0.62, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (wrap), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): enclosed east porch (solid, windowed) distinguished from open west porch on square columns; cut-shingle gable band/window. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001177 Williams, E. B., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001177-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Footprint 202.7m2 vs 35x35ft plan; enclosed 3/4 east porch + open west porch and cut-shingle gables homogenised into wrap porch
footprintProblem: too-big

## Critique
Queen Anne cottage, steep gable corrugated-metal roof, wide clapboard, enclosed multi-lite gable window, plate/paired windows, two porches. Render steep gable+wrap porch credible; porch enclosure distinction and gable shingles weak.

## Regression / detail check
Windows regular; gable silhouette good; enclosed-porch detail missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001177-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint 202.7m2 vs 35x35ft plan; enclosed/open porch distinction only partial
footprintProblem: too-big

### Critique
Enclosed east porch solid/windowed vs open west porch on square columns and cut-shingle gable band/window added; steep corrugated-metal gable credible. Dark band under roof, gable shingles weak.

### Regression / detail check
Dark eave band is a detail regression; windows regular, enclosed-porch silhouette improved.
