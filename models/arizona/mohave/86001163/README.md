---
nrhp_ref: '86001163'
name: Mahoney, W. P., House
state: arizona
county: mohave
city: Kingman
address: 155 E. Walnut
gers_id: 5dd8a9ac-d457-492c-a47e-bb4c7d06d5ca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05569386
lat: 35.19447839
eave_height_m: 3.3
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001163
sculpt: sculpt.py
anchor:
  lon: -114.05569386
  lat: 35.19447839
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000080a1a24591835cc04fcb0f5ce5984140d3fb219191835cc015ede016e2984140e053ef5f8f835cc07b70d28fe19841408dcb5df08e835cc01f89f260e6984140818d356d90835cc07e1b62bce6984140b65bdc9090835cc014e17030e598414080a1a24591835cc04fcb0f5ce5984140
  bbox:
  - -114.0557597
  - 35.1943836
  - -114.0555993
  - 35.1945415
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

# 86001163 — Mahoney, W. P., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1919-23 W.P. Mahoney House, Bungalow, 1 story 45x35ft, wood clapboard, concrete foundation, steep-pitch gable asphalt roof, 1/1 discrete windows, 1-lite/2-panel original door, original wood porch posts/tapered wood column, vent in gable, chimney on east roof slope (inventory pp.1-2, photo N). Text not digitized.

## Match decision

Chosen GERS `5dd8a9ac-d457-492c-a47e-bb4c7d06d5ca` v4, score 90.0, dist 0.0 m,
area 181.2 m², sources ['Microsoft ML Buildings']. score90 point-in-footprint area181.2 rect16.5x12.3 close to 45x35ft plan.
Anchor = footprint ring vertex-mean (-114.05569386, 35.19447839), never the NRHP point
(-114.05567585899996, 35.194419355000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×10.7 m block on footprint axes (u at -8.4°,
   front at +v), gable_v roof, 1 floor(s), eave 3.3 m / total 6.2 m.
2. Openings/features: front bays [0.22, 0.78], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (full), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): bolder east-slope chimney with cap, enlarged gable vent, tapered porch columns on pedestals across wide front. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001163 Mahoney, W. P., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001163-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: East-slope chimney and gable vent missing; porch/front orientation reads as narrow end
footprintProblem: none

## Critique
Bungalow 45x35ft, steep gable asphalt, clapboard, 1/1 windows, wood porch posts/tapered column. Render dimensions match plan, steep gable+full porch credible; openings simplified, chimney absent.

## Regression / detail check
Windows regular; silhouette good except chimney/vent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001163-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: East-slope chimney reads as dark slash on roof plane; gable vent and porch front not legible
footprintProblem: none

### Critique
Steep gable bungalow dimensions/footprint fit 45x35ft plan, tapered porch columns on pedestals across wide front added. Openings simplified/bowtie, chimney/vent detail poor.

### Regression / detail check
Chimney placement/scale is a detail regression vs stage-3 absence; windows regular, silhouette otherwise good.
