---
nrhp_ref: '86001285'
name: Bargen, Isaac, House
state: minnesota
county: cottonwood
city: Mountain Lake
address: 1215 Mountain Lake Rd.
gers_id: 24d21fb5-8b55-4e57-9619-f0118593682a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.92477096
lat: 43.93502747
eave_height_m: 6.3
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001285
sculpt: sculpt.py
anchor:
  lon: -94.92477096
  lat: 43.93502747
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003ba0b65730bb57c03c951d2cadf7454072d6f1a92dbb57c0d787f546adf7454072edfabb2dbb57c00beb6b02b1f7454047205ed72fbb57c0823573edb0f7454035e37ed12fbb57c01757a6a9aff745405e1a756330bb57c0051ac7a3aff745403ba0b65730bb57c03c951d2cadf74540
  bbox:
  - -94.9248284
  - 43.9349723
  - -94.9246621
  - 43.9350894
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn3 sculptor tranche (2026-12-31 earlier run; agent id not recorded)
  judge_agent: 2e002fcd-8d9c-4aed-bac0-857bf55df454 (coordinator, did not sculpt;
    spawn unavailable)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001285 — Bargen, Isaac, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (nomination description read; Photos PDF viewed)

1888 Queen Anne-inspired pattern-book farmhouse facing south, irregular massing, intersecting offset gabled roof, prominent corner tower, clapboards, diamond-pattern shingles in gables, wide frieze, cut-stone foundation, painted cedar-shingle roof (green, per shed-roof note); projecting gabled front entrance with returned eaves and Eastlake spool work between porch posts, 1/1 double-hung windows, tower wood panels/cross pieces above second-floor window and small eave brackets, shallow rectangular bays south and east (hipped and mansard roofs), early lean-to shed at east back door with green metal roof. Photo 1 viewed: white house, steep tower roof centre-left, gable+bay left, entrance porch centre, lower wing right.

Evidence quality: NPS Text + Photos PDFs fetched to cache-mn3 and read/viewed
(Section 7/description text extracted, photo pages rendered and viewed).
Mapillary not used — NPS text/photos were sufficient for form; colours from
nomination text where stated, otherwise photo tone/inference flagged below.

## Match decision

Chosen score 39.2, dist 0.8 m, area 154.2 m2, 13.1x12.9 m stepped plan; margin 26.9 over 12.3. Score just above 34 threshold, nearest by far; identity confidence moderate-high.
Chosen GERS `24d21fb5-8b55-4e57-9619-f0118593682a` v4, score 39.2, dist 0.8 m,
area 154.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.92477096, 43.93502747), never the NRHP point
(-94.92465345499994, 43.934997820000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: bands/cornices, chimneys, porch/awning/steps, signs/crosses/
   statue as documented; lettering not modelled.

Heights eave 6.3 m / total 10.8 m from nomination description and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.9, 0.88, 0.82, 1] /
ROOF [0.3, 0.42, 0.34, 1] / ACCENT [0.16, 0.18, 0.2, 1], texture clapboard.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — cottonwood 86001285

Judge: coordinator agent 2e002fcd-8d9c-4aed-bac0-857bf55df454 (did not sculpt this building; sculptor was an earlier mn-tranche agent, id not recorded). Independent of sculptor; subagent spawn was unavailable this run, so one coordinator judged all 38 — labelled honestly, not six separate judges.
Evidence: nomination text/photos in cache (or text-only/not-digitized as noted in README), building README match decision, render of candidate.gltf compared with photo/text.

Scores: 2.5/2/2/2/3 = 2.30
Verdict: HELD
Largest discrepancy: conical tower and Queen Anne gable/porch arrangement messy; green roof unsupported
footprintProblem: none

Critique: House masses present but roof planes confused. Detail: tower cap is key silhouette and is weak.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed, spawn unavailable this run).
