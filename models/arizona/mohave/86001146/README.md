---
nrhp_ref: '86001146'
name: House at 536 Park
state: arizona
county: mohave
city: Kingman
address: 536 Park
gers_id: 8a5caef8-5aed-4548-afcb-b9cba52d8571
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05017009
lat: 35.18612851
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001146
sculpt: sculpt.py
anchor:
  lon: -114.05017009
  lat: 35.18612851
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000086144db134835cc087bf266bd49741403843bb5436835cc04083f2e3d4974140d868948936835cc0e1f6bafbd2974140bad91f2837835cc047600729d3974140795dbf6037835cc000e88b18d19741401a5e5a1e35835cc0e3ba7372d097414086144db134835cc087bf266bd4974140
  bbox:
  - -114.050255
  - 35.1860488
  - -114.0500911
  - 35.1861844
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

# 86001146 — House at 536 Park

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

c.1906 Craftsman Bungalow, 1 story, wood clapboard, medium-pitch bracketed gable, open cut rafters, 1/1 double-hung discrete windows, central entry under gable porch on tapered columns/pedestals (not full porch), brick chimney; only wood-frame Craftsman bungalow of period with integrity (inventory pp.1-2, photo SW). Text not digitized.

## Match decision

Chosen GERS `8a5caef8-5aed-4548-afcb-b9cba52d8571` v4, score 33.6, dist 6.4 m,
area 150.5 m², sources ['Microsoft ML Buildings']. score33.6 d6.4m area150.5, margin2.2 over 73.6m2 neighbour; nearest<=25m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-114.05017009, 35.18612851), never the NRHP point
(-114.05010662499996, 35.18599169300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×12.7 m block on footprint axes (u at -10.0°,
   front at +v), gable_v roof, 1 floor(s), eave 3.2 m / total 5.4 m.
2. Openings/features: front bays [0.22, 0.78], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (gableporch), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): model cut to 25x30ft cottage plan (footprint still ~2x, identity assumptive), tapered columns on pedestals, cut rafters, bolder brick chimney. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001146 House at 536 Park

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001146-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model 10.5x12.7m vs form 25x30ft cottage; footprint 150.5m2 is about double the historic plan and identity is assumptive (margin 2.2)
footprintProblem: too-big

## Critique
Craftsman bungalow, medium gable, cut rafters, central entry under gable porch on tapered columns/pedestals, clapboard, brick chimney. Render has gable+porch+chimney but front reads as narrow end, side openings sparse, tapered pedestals/rafters not legible.

## Regression / detail check
Bays regular but sparse; porch silhouette present, chimney ok; scale regression vs inventory dims.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001146-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint 150.5m2 about double 25x30ft cottage plan, identity assumptive (margin 2.2)
footprintProblem: too-big

### Critique
Model cut to cottage plan with tapered columns/pedestals, cut rafters and bolder chimney; gable massing credible. Front porch reads at far edge, side openings sparse/bowtie, chimney oversized black block.

### Regression / detail check
Chimney scale is a detail regression vs stage-3; bays regular but sparse, no invented ornament.
