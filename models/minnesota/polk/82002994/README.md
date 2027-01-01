---
nrhp_ref: '82002994'
name: Church of St. Peter--Catholic
state: minnesota
county: polk
city: Crookston
address: Off US 2
gers_id: bd7cb0f6-f8db-4f6f-92a3-40ec55bf0ed1
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest, merged church+rectory'
lon: -96.4483396
lat: 47.79247682
eave_height_m: 7.5
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002994
sculpt: sculpt.py
anchor:
  lon: -96.4483396
  lat: 47.79247682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c8ef6dfab31c58c0bb59cd8470e5474069ead044b31c58c02067f56970e547404b5b5ce3b31c58c0cadde7f868e54740461dc29db01c58c02a5cea7b68e5474029f0a9f7af1c58c02039e34570e547407d08aa46af1c58c01a06e22b70e547405f4ebffaae1c58c07dbfe2ba73e547408e6d63fdb01c58c0fa980f0874e54740f3d6af2ab11c58c0a8e8a3e771e54740d4e242d4b31c58c09635fb4d72e54740c8ef6dfab31c58c0bb59cd8470e54740
  bbox:
  - -96.448485
  - 47.7922511
  - -96.4481799
  - 47.7926035
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest, merged church+rectory'
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002994 — Church of St. Peter--Catholic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1914-15 brick Neo-Gothic church, rectangular central-aisle plan, apsidal rear, simple gable roof, symmetrical front with central entry in prominent tower flanked by lancet windows with quatrefoil tracery, tower double-tier tripartite stained glass with quatrefoil, engaged buttresses at tower/corner tourelles defining four longitudinal side bays, octagonal belfry and spire, corbelled gable/eave detail; adjacent 1902 two-story frame rectory, cubiform, low truncated hip, full-front porch with paired Doric columns. Photo 1 (looking northwest) viewed: tall spire, white-capped tourelles, four side lancets, rear chimney/annex.

## Match decision

Chosen GERS `bd7cb0f6-f8db-4f6f-92a3-40ec55bf0ed1` v2, score 33.6, dist 6.4 m,
area 577.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 33.6, dist 6.4m, area 577.3m2, margin 28.7 over next; nearest <=25m assumptive (identity_held). Footprint merges church nave (15x26.4m south) with rectory block NE (NumCBldg=2), matching nomination complex; church modelled as principal, rectory as documented secondary mass.
Anchor = footprint ring vertex-mean (-96.44833960, 47.79247682), never the NRHP point
(-96.44811863699994, 47.792465467000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at -6.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.5 m / total 26.0 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — polk 82002994 Church of St. Peter--Catholic

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 3/2/2.5/2/2.5 = 2.40
Verdict: HELD
Largest discrepancy: merged church+rectory footprint and blank rectory mass: no porch, paired Doric columns or windows; church side lancets sparse/distorted
footprintProblem: too-big

Critique: Massing/roof: gabled nave, prominent central tower, octagonal belfry/spire and secondary rectory mass read, but apsidal rear is not legible and rectory is a blank hip-roofed block. Openings/bays: four-bay buttress rhythm hinted, yet lancets are sparse, irregular triangles and rectory fenestration is absent. Features: tourelles/buttresses/chimney present; quatrefoil tracery, double-tier tower glass and rectory porch missing. Materials/color: brick church and frame rectory both render beige, losing the documented contrast. Footprint: assumptive nearest match (6.4 m) whose single polygon merges church and rectory, so anchor/fit cannot be verified for either building alone.
Regression/detail: stage-3 detail is not over-complicated, but window regularity is poor and several openings collapse to triangles; spire is correctly a spire with finial, not a statue; no signage expected; chimney present, dormers not documented.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
