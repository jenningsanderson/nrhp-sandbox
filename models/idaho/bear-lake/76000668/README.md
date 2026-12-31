---
nrhp_ref: '76000668'
name: Nelson, Wilhelmina, House and Cabins
state: idaho
county: bear-lake
city: St. Charles
address: U.S. 89
gers_id: 7bf2b234-13bf-436e-a713-5c6dead16b8f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.388305
lat: 42.1102365
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000668.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000668.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000668
sculpt: sculpt.py
anchor:
  lon: -111.388305
  lat: 42.1102365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000135f926fdbd85bc06748707e1e0e4540546529a3dbd85bc07b212e4a1a0e4540b590db8ad8d85bc0ed0a22f7190e4540748a4457d8d85bc0d931642b1e0e4540135f926fdbd85bc06748707e1e0e4540
  bbox:
  - -111.3884056
  - 42.1101674
  - -111.3882044
  - 42.1103056
publishable: false
footprint_problem: unsure-match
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

# 76000668 — Nelson, Wilhelmina, House and Cabins

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nelson homestead grouping: two-story wooden L-shaped farm house c.1896 facade dominated by ell gable and two dormer gables cut through eave line half window in dormer half in wall, other dormers, double-hung sash singly/pairs, cement foundation, clapboard to eaves shingles in gables; three log cabins saddle-notched steep/low gable roofs; clapboard sheds, barns, corrals. Photos: house from southwest, granary cabin looking west. Modelled building is the house only.

## Match decision

Nearest outline 125m2/20.4x6.2m diagonal shed-like rejected for the house; chosen 222m2/15.8x14.3m at 37.0m is house-sized within the homestead complex, so one-of-several; documented L massing inset, remainder demoted to low plinth. Chosen 7bf2b234-13bf-436e-a713-5c6dead16b8f v1 score 3.0, dist 37.0 m,
area 222.4 m2. Anchor = footprint ring vertex-mean (-111.3883050, 42.1102365),
never the NRHP point (-111.38829265599998, 42.109835829000076).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 5.6 m / total 8.8 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.55, 0.48, 0.4, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 76000668

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: The two prominent eave-cut dormer gables dominating the facade are reduced to tiny dormers, and the chosen outline 37 m away is not proven to be the house.
footprintProblem: unsure-match

Nomination/photos: two-story L-shaped clapboard farmhouse, ell gable plus two dormers cut through the eave (half window in dormer, half in wall), paired/single double-hung sash, shingled gables, plus three log cabins and outbuildings. Model: house only on a dominating cream plinth, L massing weak, dormers token, openings sparse, cabins absent; nearest outline was rejected for a house-sized outline 37 m away, so identity is unproven.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): two eave-cut dormer gables rebuilt at dominating scale (2.7 m wide, window half in wall/half in dormer); paired sash added; plinth muted/demoted. Identity cap remains identity-based (outline 37 m away unproven); cabins not fabricated outside the outline. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Chosen outline 37 m away is unproven as the house, and the log cabins/outbuildings are absent.
footprintProblem: unsure-match

Re-judge: eave-cut dormer gables and paired sash are now visible and the plinth is demoted, but identity remains unproven at 37 m and cabins are not modelled; unsure-match cap applies regardless of improved openings.
