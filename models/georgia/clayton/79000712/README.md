---
nrhp_ref: '79000712'
name: Rex Mill
state: georgia
county: clayton
city: Rex
address: Rex Rd.
gers_id: 20a7b2d2-c67b-40da-b644-08c7b3f122b4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; assumptive identity, 21.8m score 18.2, no name/address evidence
lon: -84.2686169
lat: 33.5932189
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000712
sculpt: sculpt.py
anchor:
  lon: -84.2686169
  lat: 33.5932189
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000011f3f631301155c0e9ee3a1bf2cb4040632d99be321155c0cc37ec08f1cb40408160e9d7311155c094ef6316ebcb40402f26474b2f1155c0b1a6b228eccb404011f3f631301155c0e9ee3a1bf2cb4040
  bbox:
  - -84.2687222
  - 33.5931118
  - -84.2685116
  - 33.593326
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; assumptive identity, 21.8m score 18.2, no name/address evidence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000712 — Rex Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

Rex Mill: 1.5-story frame grist mill on east bank of Cotton Indian Creek, raised on stone piers/cement pillars on slope, oldest middle section with one-story shed additions north and south (south: two rooms+porch; north: storage), pitch roof with boxed cornice on gable ends, weatherboarding traditionally painted red. Photo 1 (southeast/southwest facades) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `20a7b2d2-c67b-40da-b644-08c7b3f122b4` v2, score 18.2, dist 21.8 m,
area 307.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 21.8m, score 18.2, area 307.9m2, 20.8x14.9m incl. shed additions; next 41m rejected by distance. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-84.2686169, 33.5932189), never the NRHP point
(-84.26893538699994, 33.59319627000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.8×14.9 m frame (u at 104.3°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank main mill 12×11→10×8.5 m, ridge 7.6→6.4 m, deepened red weatherboarding to [0.45,0.12,0.09], enlarged stone piers (slope) and north/south shed additions/porch openings; identity still assumptive, footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 3.8 m / total 6.4 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `weatherboard` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 79000712 (independent judge j-ga9, separate from sculptor)

Scores: 3/2.5/2.5/2.5/2.5 = 2.6
Verdict: HELD
Largest discrepancy: identity is assumptive (21.8 m, score 18.2) and the mill reads as a generic steep-gabled barn; documented red weatherboarding, stone-pier slope and north/south shed additions are weak
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photo 1 viewed. Central pitch roof, shed additions, porch/loading shed, piers and boxed cornice are present, but openings are very sparse, gable-end window placement is uncertain, walls render tan not traditional red, and footprint 307.9 m2 likely inflates the 1.5-story mill. Regression/detail: few openings, regularity cannot be verified from photo; no chimneys/dormers/signage documented.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3/2.5/3/2.5/2.5 = 2.7
Verdict: HELD
Largest discrepancy: identity assumptive (21.8 m, score 18.2) and walls still render pale tan, not the documented traditional red weatherboarding; main roof reads hip-like vs the steep pitch roof in Photo 1
footprintProblem: unsure-match
leaveOffMap: "identity unverified — assumptive 21.8 m match (score 18.2, no name/address evidence); do not publish until identity is confirmed"

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 improvement vs stage-3: main mill/ridge shrunk, stone piers on slope and north/south shed additions/porch enlarged, openings added. Regression/detail: openings sparse, gable window present; no chimneys/dormers/signage documented. Footprint 307.9 m2 likely inflates the 1.5-story mill.
