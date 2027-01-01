---
nrhp_ref: '86000441'
name: Wright, Arthur W., House
state: minnesota
county: mower
city: Austin
address: 300 Fourth Ave. NW
gers_id: a51f35b9-88f3-4467-9d81-b77dd5d2a0ca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.97760733333332
lat: 43.67015273333334
eave_height_m: 7.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000441.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000441.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000441
sculpt: sculpt.py
anchor:
  lon: -92.97760733333332
  lat: 43.67015273333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003edd8a0e923e57c016cdb9cac9d5454092f2ee23923e57c0faab110bc6d54540b6b700d9903e57c08333f8fbc5d545406eda8cd3903e57c0b2f913f0c6d545405d2a8073903e57c0357c0bebc6d5454051f28f63903e57c022d797b6c9d545403edd8a0e923e57c016cdb9cac9d54540
  bbox:
  - -92.9776697
  - 43.6701045
  - -92.9775628
  - 43.6702207
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000441 — Wright, Arthur W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story frame Italianate, clapboard, low-pitched narrow gables, large paired scroll brackets, tall narrow rounded/arched 2/2 windows with keystones and heavy corniced moldings, shallow rectangular east bays flat-roofed with paired rounded windows/rosettes/dentils, rusticated limestone foundation, leaded front window, paired front-gable windows; post-1905 Classical Revival enclosed front porch, Tuscan columns, lattice base. Photo viewed.

## Match decision

identity_held assumptive nearest score17.6 dist22.4m area98m2 height8.75m; 578m2 SE and 926m2 NE candidates rejected as oversize neighbouring complexes. Small tall footprint fits house core; porch/bays extend beyond outline.
Chosen GERS `a51f35b9-88f3-4467-9d81-b77dd5d2a0ca` v4, score 17.6, dist 22.4 m, area 98.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.97760733333332, 43.67015273333334), never the NRHP point [-92.97740635799994, 43.669954165000036].
Frame 8.2×12.65 m at 178.14°, front at +v, centre offset (0.75, -1.03).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.6 m / total 9.6 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1], roof [0.25, 0.24, 0.23, 1], accent [0.4, 0.3, 0.22, 1], texture wood.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 86000441 Wright, Arthur W., House

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (score 17.6, 22.4 m) is only the house core; porch and bays extend beyond the outline, identity unverified
footprintProblem: unsure-match

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Photo/text: two-story clapboard Italianate, low-pitched narrow gables, paired scroll brackets, tall arched 2/2 windows, shallow east bays, enclosed Classical Revival front porch with Tuscan columns/lattice. Model has enclosed glazed porch, arched windows, brackets/band, side bay and white clapboard, recognisable against photo. Roof/gable intersection is muddled, bay detail (rosettes/dentils, paired rounded windows) simplified, and footprint fit cannot be verified.

Regression/detail check: Windows regular/tall as documented; porch columns present. Silhouette gables/brackets read, no spurious chimney/dormer.
