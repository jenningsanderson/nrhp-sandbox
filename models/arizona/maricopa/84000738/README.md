---
nrhp_ref: '84000738'
name: Redden, Byron, House
state: arizona
county: maricopa
city: Tempe
address: 948 Ash Ave.
gers_id: d1c75789-1da7-4c1d-9633-e844e9f1dabb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9426355
lat: 33.419277
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000738
sculpt: sculpt.py
anchor:
  lon: -111.9426355
  lat: 33.419277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008718af7955fc5bc0fd135caca8b54040b22d03ce52fc5bc0fd135caca8b54040b22d03ce52fc5bc00de36e10adb540408718af7955fc5bc00de36e10adb540408718af7955fc5bc0fd135caca8b54040
  bbox:
  - -111.942717
  - 33.41921
  - -111.942554
  - 33.419344
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000738 — Redden, Byron, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1918 single-story frame stucco bungalow concrete foundation/water table, low intersecting gabled roof square triplet lattice vents front gable open eaves broad overhangs, south bay shed roof, offset enclosed front porch six-light/double-hung windows, front triplet small-large-small, wood windows, stepped concrete entry walls. Text in NPS Photos PDF (Text not digitized) + photo; front west to Ash.

## Match decision

Chosen GERS `d1c75789-1da7-4c1d-9633-e844e9f1dabb` v2, score 19.0, dist 21.0 m,
area 224.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT nearest 74m2 tiny footprint 19.1m (garage-scale); reassignment to 224m2 15x15m house 21.0m <=25 assumptive, size convergence identity_held.
Anchor = footprint ring vertex-mean (-111.94263550, 33.41927700), never the NRHP point [-111.94266765399999, 33.41901962600008].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): front gable terminates at main wall for clean valleys, broad eaves, triplet lattice vents.

Palette WALL [0.88, 0.84, 0.76, 1] ROOF [0.42, 0.34, 0.26, 1] ACCENT dark glass, TEXTURE stucco.
Heights eave 3.3 m / total 5.4 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000738 Redden, Byron, House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: intersecting gabled roofs overlap incoherently in both renders and identity rests on size-only reassignment at 21 m
footprintProblem: wrong-building

## Critique
Stucco bungalow mass, offset enclosed porch with windows/door, front small-large-small triplet, south bay with shed roof, water-table band and steps are present. Lattice triplet vents collapse to one gable window, broad open eaves are not legible, and roof planes intersect as stacked slabs. Rejecting the garage-scale nearest for a 224 m2 house is plausible but unverified.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Windows regular including front triplet; silhouette intersecting gables present but junctions messy; chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity rests on size-only reassignment at 21 m, capping footprint fit
footprintProblem: wrong-building

### Critique
Front gable now terminates at the main wall for clean valleys, broad eaves and square triplet lattice vents are present, with offset enclosed porch, front small-large-small triplet, south bay shed roof, water-table band and stucco palette matching the survey-form substitute evidence (Text not digitized). Side/rear window rows are inferred-regular and intersecting roof planes remain heavy.

### Regression / detail check
Regression vs stage-3: roof junctions improved, no new unevidenced complexity; windows regular including front triplet, intersecting-gable silhouette present, chimney present. Identity cap retained.
