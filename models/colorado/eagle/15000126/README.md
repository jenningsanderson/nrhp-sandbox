---
nrhp_ref: 15000126
name: Upper Brush Creek School
state: colorado
county: eagle
city: Eagle
address: Between Coulter Meadow & W. Brush Cr. Rds.
gers_id: 36e14e5b-e0ec-4604-a61a-cf48be6102ad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.7536632
lat: 39.539114850000004
eave_height_m: 3.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000126
sculpt: sculpt.py
anchor:
  lon: -106.7536632
  lat: 39.539114850000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dc16c0ef3ab05ac04602b27c02c543406450b7fd3cb05ac070dd83c602c54340930266193db05ac0718797f100c543400bc96e0b3bb05ac047acc5a700c54340dc16c0ef3ab05ac04602b27c02c54340
  bbox:
  - -106.7537292
  - 39.5390825
  - -106.7535972
  - 39.5391472
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000126 — Upper Brush Creek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text-only (Photos PDF not digitized).

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1915 one-story wood-frame school rectangular front-gabled overhanging eaves, 15x30ft, native red sandstone foundation, horizontal siding white with green trim, wood shake roof, projecting front-gable full-width porch ~8ft deep 2ft lower than main gable on four square columns, centered east door 3'4x6'10, north/south long sides three evenly spaced 2'4x5'4 one-over-one windows each, west side no fenestration, chimney/stovepipe at west ridge. Photos PDF not digitized.

## Match decision

Chosen GERS `36e14e5b-e0ec-4604-a61a-cf48be6102ad` v2, score 37.5, dist 2.5 m,
area 67 m², sources OpenStreetMap, Microsoft ML Buildings. score37.5 dist2.5m margin29.3; footprint 10.8x6.2m vs text 9.1x4.6m+porch, oversize flagged.
Anchor = footprint ring vertex-mean (-106.7536632, 39.539114850000004), never the NRHP point
(-106.75370487799995, 39.53906734200007).

## Model / stages / palette / heights

1 white front-gable block ridge along u (east-west); 2 three windows each long side, east door; 3 east porch columns/gable, west chimney, corner boards implied trim band. Palette white/green, shake brown.

Heights eave 3.1 m / total 4.9 m: Eave 3.1/total 4.9m inferred one-story school; Overture height 3.36m is eave-ish not ridge.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 15000126 Upper Brush Creek School (eagle, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 4/3/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Text-only: front-gable school with full-width porch on columns is convincing, but long sides show two windows instead of three and green trim appears as an odd base band.
footprintProblem: too-big

Footprint oversize vs 15x30ft text, porch included assumed. White/green/shake palette plausible. Close but below bar.
