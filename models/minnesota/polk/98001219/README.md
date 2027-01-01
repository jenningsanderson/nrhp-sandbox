---
nrhp_ref: '98001219'
name: Cathedral of the Immaculate Conception
state: minnesota
county: polk
city: Crookston
address: N. Ash St. at 2nd Ave.
gers_id: cd4caf44-6002-4354-85ce-61cfb849ded4
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.60422091
lat: 47.77425772
eave_height_m: 11.0
total_height_m: 37.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001219
sculpt: sculpt.py
anchor:
  lon: -96.60422091
  lat: 47.77425772
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d037b3a7ae2658c0e38bf67821e3474011ab3fc2b02658c0c299a95a1ce34740dd2d24bbad2658c0ed38341b1ae3474000d6f4eaad2658c08873c3a519e34740deee40f8ab2658c08eacfc3218e34740d8481284ab2658c0e71fd84c19e34740ba1bfaddaa2658c0701d88d118e347400ea72787aa2658c0f3b3eca419e34740eb32a1eea82658c07ccb417518e347404be251cfa72658c05deedd301be3474086538b2da92658c098ece9341ce34740aa4313cda82658c06277cb1f1de34740d037b3a7ae2658c0e38bf67821e34740
  bbox:
  - -96.6045385
  - 47.774176
  - -96.6039923
  - 47.774459
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.0
  - 2.5
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26c8012e-e4eb-497a-8d5a-a3e614d3facf
  judge_agent: efd0872e-b2c2-45c7-b1a2-73b29234e4f9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001219 — Cathedral of the Immaculate Conception

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 Late Gothic Revival cathedral, approx 122x79ft cruciform plan E-W, five-sided conical-capped apse east, vestries N/S of chancel flat-roofed, transepts extend ~9ft, triple spires central 123ft flanking 98ft, towers square to bell opening then octagonal, four louvered belfry openings each, gold-leaf cross each spire, galvanized ornament, reddish-brown pressed brick, concrete foundation, steeply pitched asphalt shingle roof, west main facade three entrances one at base of each spire with double doors, stone steps, tall gabled pediments with crosses, N/S facades five bays broken by buttresses, gothic-arch windows quatrefoil tracery (trefoil transepts), granite sills.

## Match decision

Chosen GERS `cd4caf44-6002-4354-85ce-61cfb849ded4` v2, score 39.1, dist 0.9 m,
area 686.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 39.1, dist 0.9m, area 686.3m2, margin 5.2 over 334.8m2 neighbour (rectory/related building); footprint extent 37.7x21.5m matches nominated 122x79ft (37.2x24.1m) cruciform. Identity confident.
Anchor = footprint ring vertex-mean (-96.60422091, 47.77425772), never the NRHP point
(-96.60433061199996, 47.77443826200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit sub-masses on footprint axes
   (u at 61.2°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 11.0 m / total 37.5 m from nomination form,
documented dimensions where given, and photo proportion (see sculpt.py SPEC note).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — polk 98001219 Cathedral of the Immaculate Conception

Judge: independent judge agent efd0872e-b2c2-45c7-b1a2-73b29234e4f9 (did not sculpt this building; sculptor agent id not recorded in README/agents_by_ref.json).
Evidence: nomination Section 7 text and Photos PDF sheet in cache-mn9, building README match decision, render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each).

Scores: 3.5/2/2.5/2/4 = 2.80
Verdict: HELD
Largest discrepancy: triple spires are too squat for documented 123 ft central / 98 ft flanking towers and five-bay buttressed nave fenestration is absent
footprintProblem: none

Critique: Massing/roof: cruciform-ish nave with three towers/spires is the strongest massing in this tranche, but transepts, five-sided apse and vestries are weak and spire height/proportion is understated. Openings/bays: tower lancets distort to gold triangles; five-bay N/S gothic windows with quatrefoil/trefoil tracery do not read. Features: finial crosses present; louvered belfry openings, three entrances with gabled pediments/steps and buttress rhythm are missing or triangular artifacts. Materials/color: reddish-brown pressed brick renders beige; gold accent belongs on crosses, not window panes. Footprint: 37.7x21.5 m extent matches nominated 122x79 ft cruciform plan, dist 0.9 m, identity confident.
Regression/detail: window regularity poor; spires correctly spires (not statues) but too short; crosses present, signage none, chimneys/dormers not documented features.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar model remains held and a fix round addressing the largest discrepancy plus separate re-judge is owed. No sculpt.py edits made by judge.
