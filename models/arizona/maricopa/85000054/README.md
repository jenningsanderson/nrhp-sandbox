---
nrhp_ref: '85000054'
name: President's House
state: arizona
county: maricopa
city: Tempe
address: ASU campus
gers_id: d48e2afa-9b57-4335-82be-19d42d49bea4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9330521
lat: 33.42053029
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000054.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000054.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000054
sculpt: sculpt.py
anchor:
  lon: -111.9330521
  lat: 33.42053029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000005b029596b6fb5bc0fa10af46d1b540408b5bbba3b5fb5bc0778eb74bd1b54040eb7afda4b5fb5bc0c46d7e0dd2b540405c7bfa63b5fb5bc029a9b816d2b540403e343d72b5fb5bc0f8d0f4c8d5b5404025be24dfb6fb5bc0e08e26cdd5b540404f99f628b7fb5bc04bcf4fccd5b5404055b5ee30b7fb5bc00936ae7fd7b540408a97022db8fb5bc0dfb6007ed7b54040d7796528b8fb5bc0c21957b7d5b540406690717bb8fb5bc02d5a80b6d5b54040bf93bb74b8fb5bc0c96c3590d3b54040bad683eeb7fb5bc023707f89d3b540405ab741edb7fb5bc0d6aa5d13d2b540408ab1a778b7fb5bc0dcaf4c09d2b54040ead0e979b7fb5bc07d93a641d1b540405b029596b6fb5bc0fa10af46d1b54040
  bbox:
  - -111.9331349
  - 33.4204485
  - -111.9329462
  - 33.420639
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000054 — President's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

President's House symmetrical two-story Western Colonial brick copper-shingle roof faces south, central projecting hipped porch enclosed 1937 four-light casements 12-light door/8-pane sidelights, main 35ft square two-story west bay east bay/fireplace, hipped roof projecting gables boxed eaves central hipped dormer, segmental-arch double-hung, 1931 NW addition. NPS Text+Photos.

## Match decision

Chosen GERS `d48e2afa-9b57-4335-82be-19d42d49bea4` v1, score 34.7, dist 19.2 m,
area 261.8 m², sources ['OpenStreetMap', 'USGS Lidar']. Piper Writers House candidate 34.7/19.2m/262m2 score>=34 margin 9.7, name is current use of President's House; identity held for name change. Modelled main+bays+porch+NW addition within footprint.
Anchor = footprint ring vertex-mean (-111.93305210, 33.42053029), never the NRHP point [-111.93278693199994, 33.420357049000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): main to documented 35ft square, deeper side bays with taller hips.

Palette WALL [0.56, 0.32, 0.26, 1] ROOF [0.42, 0.5, 0.44, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 6.4 m / total 9.2 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85000054 President's House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: identity rests on current-name Piper Writers House convergence, capping footprint fit; main block is oversize versus documented 35 ft square and side bays are shallow
footprintProblem: none

## Critique
Symmetrical two-story brick house, copper-green hipped roof, central hipped dormer, enclosed south porch with casements/door, east/west bays, NW addition, segmental-arch windows and chimney read well against the photo. Classical porch detailing and fireplace bay expression are simplified. Score/name convergence is defensible but identity-held.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Arched windows regular by floor; silhouette hip+dormer+porch correct; chimney present, no signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: identity rests on current-name Piper Writers House convergence, capping footprint fit; central hipped dormer is token-sized versus the wide low dormer in the photo
footprintProblem: none

### Critique
Main block is now documented 35 ft square with deeper two-story side bays, copper-green hipped roof, enclosed south porch, segmental-arch windows and chimney. Front opening rows are denser/more regular than the photo pair/triplet rhythm, the NW addition reads oversize in the opposite render, and classical porch/fireplace-bay detail is simplified.

### Regression / detail check
Regression vs stage-3: main/bays improved, no unevidenced complexity; arched windows regular, hip+dormer+porch silhouette present but dormer underscaled, chimney present. Identity cap retained as before.
