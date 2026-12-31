---
nrhp_ref: '85000052'
name: Main Building, Tempe Normal School
state: arizona
county: maricopa
city: Tempe
address: ASU Campus
gers_id: 5066b6de-e56e-4fb5-be4c-ba9bf999935d
overture_version: 2
status: finished
held_reason: null
lon: -111.93399906
lat: 33.4205366
eave_height_m: 10.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000052.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000052.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000052
sculpt: sculpt.py
anchor:
  lon: -111.93399906
  lat: 33.4205366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000008e7f55e4c6fb5bc0ba13ecbfceb540408422275dc4fb5bc0255415bfceb54040b9c2bb5cc4fb5bc001023164d0b54040eea4cf58c5fb5bc001023164d0b54040eea4cf58c5fb5bc047f07508d2b540403ef262bcc1fb5bc047f07508d2b540403ef262bcc1fb5bc0f818ac38d5b5404079ab538ac2fb5bc0f818ac38d5b54040ae4be889c2fb5bc0cccf0d4dd9b54040e2f615b5c5fb5bc0618fe44dd9b54040b8431e1cc7fb5bc0618fe44dd9b54040bd8a8c0ec8fb5bc0618fe44dd9b54040a514747bc9fb5bc0ea44dd62d9b5404051161978c9fb5bc002a150aad8b54040ce3461fbc9fb5bc079196ab9d8b540409994ccfbc9fb5bc0e51714bcd7b540409994ccfbc9fb5bc010470d5cd4b54040ce3461fbc9fb5bc0e7fba9f1d2b54040d4981073c9fb5bc041fff3ead2b54040ecdade6ec9fb5bc04d237722d2b5404059cb530cc6fb5bc0dcaf4c09d2b5404059cb530cc6fb5bc06c425a63d0b540408e7f55e4c6fb5bc06c425a63d0b540406500a8e2c6fb5bc036d373c1cfb540408e7f55e4c6fb5bc0ba13ecbfceb54040
  bbox:
  - -111.9342031
  - 33.4203719
  - -111.9336997
  - 33.4206966
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000052 — Main Building, Tempe Normal School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Old Main 2.5 stories full basement, massing 30x135ft hipped/projecting gable pressed-metal roof castellated cresting/ridge finials, brick granite base red sandstone copings/entry hoods, north facade two projecting gables separated 1953 fire stair, originally two-story wood porch/stone stair, stone lintels/string courses sill level, north circular-arch upper windows south segmental, chimneys. NPS Text+Photos; front north.

## Match decision

Chosen GERS `5066b6de-e56e-4fb5-be4c-ba9bf999935d` v2, score 90.0, dist 0.0 m,
area 1168.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Point-in-footprint named Old Main 90/0m/1168m2 margin 65; footprint includes south wing/fire stair, modelled main+projecting gables+south wing within footprint.
Anchor = footprint ring vertex-mean (-111.93399906, 33.42053660), never the NRHP point [-111.93386434199999, 33.420529327000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): main resized to documented 30x135ft (9.1m deep), steep hip, taller projecting gables, cresting strip; undocumented dormers removed.

Palette WALL [0.56, 0.32, 0.26, 1] ROOF [0.62, 0.64, 0.66, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 10.0 m / total 15.0 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85000052 Main Building, Tempe Normal School

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: main block modelled 40x19 m versus documented 30x135 ft, so the hipped roof reads as a shallow slab and projecting north gables are dwarfed
footprintProblem: too-big

## Critique
Elongated brick mass, two projecting gables, fire-stair block, south wing, three rows of arched openings, string-course bands, chimneys and ridge finial cones are present. Granite base, red sandstone copings/entry hoods, castellated cresting and the original porch/stair are simplified or absent; north circular vs south segmental arches are not differentiated. Named point-in-footprint identity is strong but modelled depth is too big.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Arched bays regular; silhouette gables/finials present but cresting token-sized; chimneys present, dormers added on north slope are not clearly documented.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: granite base, red sandstone entry hoods/copings and original porch/stair are simplified or absent; north circular vs south segmental arches are not differentiated
footprintProblem: none

### Critique
Main block is now documented 30x135 ft with a steep pressed-metal hip, taller projecting north gables separated by the fire-stair block, cresting strip with ridge finials, string-course bands, chimneys and three rows of arched openings; undocumented dormers were removed. South wing remains large in the opposite render but sits within the named point-in footprint, and opening rows are dense/regular.

### Regression / detail check
Regression vs stage-3: depth/roof/gables improved and dormers removed, no regression; arched bays regular, gable/finial/chimney silhouette present. Footprint problem cured by documented resize.
