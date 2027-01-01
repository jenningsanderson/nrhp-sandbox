---
nrhp_ref: '72000382'
name: Stately Oaks
state: georgia
county: clayton
city: Jonesboro
address: Jodeco Rd.
gers_id: 5458e6d0-e793-4146-9aff-9bf5a161468d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; reassigned assumptive identity, 22.4m score 17.6, nearest named
  McDonald's rejected, no name/address convergence
lon: -84.37121245
lat: 33.57265615
eave_height_m: 6.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000382
sculpt: sculpt.py
anchor:
  lon: -84.37121245
  lat: 33.57265615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000316f1f03c31755c0725e526b50c94040ba241818c31755c0c9320e3f49c94040ebdf9ae0c01755c0febb992c49c94040622aa2cbc01755c0a7e7dd5850c94040316f1f03c31755c0725e526b50c94040
  bbox:
  - -84.3712826
  - 33.5725456
  - -84.3711423
  - 33.5727667
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; reassigned assumptive identity, 22.4m score 17.6, nearest
    named McDonald's rejected, no name/address convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000382 — Stately Oaks

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

Stately Oaks (Orr House): two-story frame Greek Revival, double galleries on front (house faces east) supported by four square pillars on each level, granite-slab foundations, hipped roof, mortar-covered end chimneys, central hall 10ft wide with two rooms each side, two-story rear wing over field-granite cellar. Moved 1972 to Jodeco Rd site. Photo 1 (front facade) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `5458e6d0-e793-4146-9aff-9bf5a161468d` v4, score 17.6, dist 22.4 m,
area 303.8 m², sources Microsoft ML Buildings.
Nearest candidate is named McDonald's (14.3m, 392m2) and is explicitly rejected as wrong building. Chosen unnamed candidate 22.4m, score 17.6, area 303.8m2, 24.2x12.6m (front width x gallery-to-rear-wing depth), east-facing long facade consistent with caption. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-84.37121245, 33.57265615), never the NRHP point
(-84.37147793099996, 33.572428771000034).

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×12.6 m frame (u at 268.9°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank block 22→16 m wide, enlarged double galleries (17.2×2.6 m decks, four 0.38 m square pillars/level — fixing box-argument order that made slabs), reduced rear wing/chimneys; match still assumptive, footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 6.4 m / total 8.9 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `clapboard` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 72000382 (independent judge j-ga9, separate from sculptor)

Scores: 2.5/2.5/2.5/3/2 = 2.5
Verdict: HELD
Largest discrepancy: 22 m-wide block and 24.2x12.6 m footprint are too big for the house in Photo 1; double galleries with four square pillars per level do not read as the dominant front
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photo 1 viewed. Hipped roof, end chimneys, gallery decks/pillars/rails are coded, but render galleries are thin/side-on, rear wing is a boxy protrusion, and scale inflates a two-story Greek Revival house. Nearest candidate was a named McDonald's rejected as wrong; chosen candidate 22.4 m/score 17.6 is assumptive. Regression/detail: front windows regular in code; pillar rhythm/silhouette and chimney scale need fixing, no dormers/signage documented.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3.5/2.5/3.5/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: reassigned assumptive identity (22.4 m, score 17.6, nearest named McDonald's rejected) and gallery-front wall reads blank behind the pillars
footprintProblem: unsure-match
leaveOffMap: "identity unverified — reassigned 22.4 m candidate (score 17.6, no name/address convergence); do not publish until identity is confirmed"

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 fix verified vs stage-3: block shrunk 22 to 16 m, double galleries enlarged with four square pillars per level and rails, rear wing/chimneys reduced; hipped roof and end chimneys match Photo 1/Section 7. Regression/detail: pillar rhythm regular, no dormers/signage; front openings behind galleries under-modelled. Footprint 303.8 m2/24.2x12.6 m still likely too big.
