---
nrhp_ref: '86001172'
name: Tyrell House
state: arizona
county: mohave
city: Kingman
address: 133 Beale St.
gers_id: 0cb8d6ea-7294-47a0-8f0c-a241707ea67c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05630902
lat: 35.1901772
eave_height_m: 3.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001172
sculpt: sculpt.py
anchor:
  lon: -114.05630902
  lat: 35.1901772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b11a4b589b835cc039a979d85598414029266f8099835cc09fb6a1bd5598414023f36d6699835cc084903d8c5a984140abe7493e9b835cc01f8315a75a984140b11a4b589b835cc039a979d855984140
  bbox:
  - -114.0563565
  - 35.1901166
  - -114.0562378
  - 35.1902665
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001172 — Tyrell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1897 Tyrell House, Indigenous Cottage, 1 story, wood board-and-batten with vertical board trim, steep-pitch gable asphalt roof, boxed eaves, louvered vent in gable end, 1/1 double-hung discrete windows, central entry in porch, side porch with shed roof and turned wood columns (late, independent); complex included windmill pumphouse/stable/corral, main house modelled only (inventory pp.1-2, photo NW). Text not digitized.

## Match decision

Chosen GERS `0cb8d6ea-7294-47a0-8f0c-a241707ea67c` v4, score 38.9, dist 1.1 m,
area 166.2 m², sources ['Microsoft ML Buildings']. score38.9 d1.1m area166.2 rect16.2x10.2 margin16.0.
Anchor = footprint ring vertex-mean (-114.05630902, 35.19017720), never the NRHP point
(-114.05632561999994, 35.19010891900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.2×16.2 m block on footprint axes (u at -2.0°,
   front at +v), gable_v roof, 1 floor(s), eave 3.2 m / total 6.0 m.
2. Openings/features: front bays [0.25, 0.75], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (shedporch), documented features in sculpt.py Stage 3,
   foundation band; wall texture board, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): side shed porch with turned columns, board-and-batten verticals, enlarged gable vent. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001172 Tyrell House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001172-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Side shed-roof porch with turned columns essentially absent; board-and-batten reads plain tan
footprintProblem: none

## Critique
Indigenous cottage 50x30ft, steep gable, board-and-batten, louvered gable vent, central entry in porch, side shed porch. Render steep gable long block credible; porch/vent detail weak, model larger than plan.

## Regression / detail check
Windows regular; silhouette gable correct; vent/porch posts missing.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001172-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Side shed porch roof planes overlap/broken; board-and-batten verticals and gable vent not legible
footprintProblem: none

### Critique
Side shed porch with turned columns, board verticals and enlarged vent added; steep gable long cottage credible, model larger than 50x30ft plan. Walls plain tan, openings sparse.

### Regression / detail check
Porch roof geometry is a regression vs clean stage-3 gable; windows regular, vent/porch posts weak.
