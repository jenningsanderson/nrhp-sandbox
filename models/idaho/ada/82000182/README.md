---
nrhp_ref: '82000182'
name: Brunzell House
state: idaho
county: ada
city: Boise
address: 916 Franklin St.
gers_id: 67f5e83e-91e6-4b1e-ae22-5a4051ce701e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.2010062
lat: 43.62149036666667
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000182
sculpt: sculpt.py
anchor:
  lon: -116.2010062
  lat: 43.62149036666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ca784abddd0c5dc0c32973f38dcf4540643a747ade0c5dc0284b08b18ecf45408192020be00c5dc0487023658bcf4540dc5ca1b4dc0c5dc01497e31588cf4540962cdd13da0c5dc01dd198a48dcf4540772167abdc0c5dc0ec88433690cf4540ca784abddd0c5dc0c32973f38dcf4540
  bbox:
  - -116.2011745
  - 43.6213405
  - -116.2008104
  - 43.6215885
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

# 82000182 — Brunzell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"brick bungaloid house, front-facing gabled roof, roof tented over outset beveled dining-room bay on east side, deeply flared eaves, porch on squared Tuscan columns with double frieze, low porch walls clapboarded panels, rock-faced foundation with stepped parapets by front steps, attic dormer, interior chimney at right front, brick painted (photo from south)"

## Match decision

Nearest outline is a merged 411 m2 L-shaped footprint (20x23 m) conflating the house with its close neighbour seen in the photo; documented bungalow inset at documented scale on the front (southeast) edge with quiet demoted plinth for the remainder. Smaller rectangle a5de7180 rejected: across the street row, 17x10 m with no porch/bay read.
Chosen GERS 67f5e83e-91e6-4b1e-ae22-5a4051ce701e v2 score 14.6 dist 25.4 m
area 410.8 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.2010062, 43.62149036666667), never the NRHP point
(-116.20104815599996, 43.62111778600007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 3.6 m / total 7.4 m from documented dimensions
where given and photo proportion. Wall [0.78, 0.72, 0.64, 1], roof [0.4, 0.35, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Inset position within merged outline from front edge and photo; bay and dormer positions from text/photo.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: merged 411 m2 L footprint leaves a large demoted plinth slab around the inset bungalow
footprintProblem: too-big
Front gable, porch on columns, beveled bay, dormer and chimney are present, but the chosen outline conflates the neighbour; the model sits on an oversized flat plinth extending well beyond the house in plan and iso renders, capping the verdict.
Fix round (stage-5): demoted plinth quieted further -- 0.12 m tall (was 0.35), inset 0.25 m toward ring centroid, cap cells strictly inside the merged outline (never overshoots). House unchanged at documented scale. Scores/verdict unchanged; awaiting re-judge.

## Re-judge (stage-5)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged 411 m2 L footprint still leaves a large plinth slab around the inset bungalow in plan/iso
footprintProblem: too-big
Plinth is quieter (0.12 m, inset, strictly inside the outline, no overshoot in plan) but it still covers the merged house-plus-neighbour outline, so footprint fit remains capped at 2. Front gable, columned porch, beveled bay, dormer and chimney read against the photo; roof is lower/hip-like versus the steep front gable, dormer is token, and painted-brick walls are pale. House itself unchanged, no regression.
