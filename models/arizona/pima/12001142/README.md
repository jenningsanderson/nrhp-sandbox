---
nrhp_ref: '12001142'
name: Owen Homesite
state: arizona
county: pima
city: Tucson
address: 1415 E. Prince Rd.
gers_id: 91d14e7c-5d79-4eaf-80fa-00f3edc9c39d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held 4-building homesite cluster
lon: -110.95051063
lat: 32.27563831
eave_height_m: 3.2
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001142
sculpt: sculpt.py
anchor:
  lon: -110.95051063
  lat: 32.27563831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fff5c07dd3bc5bc00f971c774a234040095053cbd6bc5bc04520a8644a23404062539dc4d6bc5bc0f9d687f54623404075aa2116d6bc5bc0e294b9f946234040b66b9d13d6bc5bc071b1fdbf452340409aba8674d3bc5bc0536a40ce45234040fff5c07dd3bc5bc00f971c774a234040
  bbox:
  - -110.95061
  - 32.2755661
  - -110.9504062
  - 32.27571
publishable: false
footprint_problem: complex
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
    iteration continues; identity_held 4-building homesite cluster
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12001142 — Owen Homesite

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

Owen adobe house c.1937 single-story four-room stucco adobe square plan, low-pitched roof low parapet rounded corners, west fired-brick shed addition, wood/metal casements concrete sills. Other homesite buildings not modelled. Section 7 read.

## Match decision

Chosen GERS `91d14e7c-5d79-4eaf-80fa-00f3edc9c39d` v2, score 27.2, dist 12.8 m,
area 282.1 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 12.8m'].
identity_held: nearest 12.8m score27.2 area282m2 among 4-building homesite; modelled as adobe house, identity of footprint among cluster unconfirmed.
Anchor = footprint ring vertex-mean (-110.95051063, 32.27563831), never the NRHP point
(-110.95053857199997, 32.275824389000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×11 m modelled mass on footprint axes
   (u at 25.1°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.2 m / total 4.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: west shed now fired brick (roof mat + coursing lines) not pale trim; main roof low-pitched pale hip behind parapet, rounded corner cylinders, concrete sills. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.84, 0.74, 0.6, 1] roof [0.55, 0.3, 0.22, 1] accent(dark glass) [0.12, 0.15, 0.18, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 12001142 Owen Homesite

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 3/3/2/2/2 = 2.4
Verdict: HELD
Largest discrepancy: identity_held among 4-building homesite cluster; west fired-brick shed addition renders pale trim, not brick, and low-pitched parapet roof is flat slab
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Square-plan stucco adobe mass, low parapet band and regular casements plausible; rounded corners, concrete sills and brick shed material absent. Other homesite buildings not modelled, as README states, so complex cap applies.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: identity_held among 4-building homesite cluster (282 m2, score 27.2, 12.8 m); main plan elongated 14x10 m vs documented square plan
footprintProblem: complex

### Critique
West shed now fired brick (red [0.55,0.3,0.22] with coursing lines) distinct from stucco adobe main [0.84,0.74,0.6], low-pitched pale hip behind low parapet, rounded corner cylinders and concrete sills per Section 7. Other homesite buildings not modelled and footprint identity among cluster unconfirmed, footprint capped at 2. Openings regular but generic.

### Regression / detail check
Vs stage-3: brick shed and parapet roof fixed - improvement, no window regression. Rounded corners/sills present; no unevidenced dormers/signage/chimney.
