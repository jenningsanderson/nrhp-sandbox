---
nrhp_ref: '84000730'
name: Moeur, W. A., House
state: arizona
county: maricopa
city: Tempe
address: 850 Ash Ave.
gers_id: 3b1b83a6-0e4b-4650-a980-301788f03388
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9427035
lat: 33.42070225
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000730
sculpt: sculpt.py
anchor:
  lon: -111.9427035
  lat: 33.42070225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bc3fdeab56fc5bc04298dbbddcb54040bc3fdeab56fc5bc079758e01d9b5404033a48ae255fc5bc079758e01d9b5404033a48ae255fc5bc0b1524145d5b54040350c1f1153fc5bc0b1524145d5b54040350c1f1153fc5bc0a2d45e44dbb54040fe62b66455fc5bc0a2d45e44dbb54040fe62b66455fc5bc04298dbbddcb54040bc3fdeab56fc5bc04298dbbddcb54040
  bbox:
  - -111.94279
  - 33.420571
  - -111.94257
  - 33.420799
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000730 — Moeur, W. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Two-story brick Western Colonial/Victorian, square plan with projecting north front wing, concrete-brick quoins all corners/window outlines, bellcast copper roof irregular with front gablet, pedimented front-wing gable round ventilator, enclosed south sunroom hipped, boxed eaves, bellcast porch roof on square brick pillars/low brick wall, segmental-arch openings, decorative concrete-brick band at arch height, front-slope chimney. NPS Text+Photos; front west to Ash.

## Match decision

Chosen GERS `3b1b83a6-0e4b-4650-a980-301788f03388` v2, score 30.7, dist 9.3 m,
area 393.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 30.7/9.3m/393m2 margin 15.4 assumptive identity_held; footprint L 20x25m merged porch/sunroom extent, modelled main+wing+porch+sunroom within it, shrink flagged.
Anchor = footprint ring vertex-mean (-111.94270350, 33.42070225), never the NRHP point [-111.94247011299996, 33.42064460700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): compact square main/sunroom; bellcast two-tier flared skirt + steep upper hip (also wing).

Palette WALL [0.5, 0.28, 0.22, 1] ROOF [0.38, 0.5, 0.44, 1] ACCENT dark glass, TEXTURE brick.
Heights eave 6.0 m / total 8.8 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000730 Moeur, W. A., House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3.5/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: square plan stretched into main+wing+sunroom sprawl within a merged 393 m2 footprint; bellcast copper roof modelled as straight hips
footprintProblem: merged

## Critique
Brick palette with green-copper roof, segmental-arch openings, corner quoin boxes, decorative band, round gable vent, front-wing gable, porch and south sunroom are all present. Quoins outline corners only, not window openings; dormers are token and the pedimented wing gable is weak in render. Assumptive nearest plus merged porch/sunroom extent caps footprint fit.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Arched openings regular by floor; silhouette wing/porch/sunroom present, bellcast profile and gablet missing; chimney present.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: assumptive-nearest identity within a merged 393 m2 footprint caps footprint fit; quoins outline corners only, not window openings
footprintProblem: merged

### Critique
Compact square main block with projecting front wing and south sunroom, two-tier bellcast (flared skirt plus steep upper hip) copper-green roof, brick palette, segmental-arch openings, round gable vent, porch and dormers now capture the documented Western Colonial/Victorian mix much better than stage-3 sprawl. Dormers remain small and the pedimented wing gable is simplified.

### Regression / detail check
Regression vs stage-3: improved massing/bellcast, no regression; arched openings regular by floor, wing/porch/sunroom silhouette present, chimney present. Merged/identity cap retained.
