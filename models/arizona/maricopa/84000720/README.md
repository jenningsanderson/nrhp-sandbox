---
nrhp_ref: '84000720'
name: Hiatt House
state: arizona
county: maricopa
city: Tempe
address: 1104 Ash Ave.
gers_id: ebaff510-dda8-444d-911b-3ef841203993
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94331325
lat: 33.4188195
eave_height_m: 5.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000720
sculpt: sculpt.py
anchor:
  lon: -111.94331325
  lat: 33.4188195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a568e55e60fc5bc0e466b8019fb5404075e4486760fc5bc04182e2c798b540407d09151c5efc5bc070067fbf98b54040944be3175efc5bc014eb54f99eb54040a568e55e60fc5bc0e466b8019fb54040
  bbox:
  - -111.943384
  - 33.418724
  - -111.943243
  - 33.418915
publishable: false
footprint_problem: merged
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

# 84000720 — Hiatt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 two-story wood-frame Georgian/bungalow, horizontal clapboard, medium-pitched front gable with pair of small double-hung windows under three triangular vents, hipped porch nearly full front on four tapering square pillars with low balustrade, central entry/steps, paired/individual double-hung windows, concrete foundation/basement windows. NPS Text+Photos viewed; front west to Ash Ave.

## Match decision

Chosen GERS `ebaff510-dda8-444d-911b-3ef841203993` v2, score 31.6, dist 8.4 m,
area 272.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Nearest 31.6/8.4m/272m2, margin 12.4; assumptive <=25m identity_held. Footprint 13x21m merged/oversize vs house: modelled 12.7x11.2m main+porch centred, documented shrink flagged.
Anchor = footprint ring vertex-mean (-111.94331325, 33.41881950), never the NRHP point [-111.943472784, 33.41887821300003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): steep hipped porch roof with fascia and tapering pillar bases; invented basement rows removed; vents trim.

Palette WALL [0.86, 0.84, 0.78, 1] ROOF [0.36, 0.32, 0.28, 1] ACCENT dark glass, TEXTURE clapboard.
Heights eave 5.2 m / total 7.6 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000720 Hiatt House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged 272 m2 footprint shrunk to a centred house; porch roof reads as a flat slab in render and identity is assumptive-nearest
footprintProblem: merged

## Critique
Two-story clapboard mass, front gable with paired small windows and three triangular vents, near-full hipped porch on four pillars with rails, central door and paired/individual double-hung rhythm all read against the photo. Basement windows are invented on both sides and porch pillars do not taper. Footprint is merged/oversize (13x21 m) with a documented shrink, capping footprint fit.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Openings regular and aligned by floor; silhouette gable+porch correct, vents are triangles not louvres; chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: merged 272 m2 footprint shrunk to a centred house and assumptive-nearest identity cap footprint fit
footprintProblem: merged

### Critique
Steep hipped porch roof with fascia, tapering pillar bases, rails, front gable with paired small windows and three triangular vents, and symmetric double-hung rhythm now read against the photo; invented basement rows are gone. Porch roof is steeper than the low porch roof in the photo and pillar taper is only at the bases; side/rear rows are regular but inferred.

### Regression / detail check
Regression vs stage-3: improved (basement rows removed, porch roof no longer a slab); openings regular by floor, silhouette gable+porch correct, vents triangular not louvred. Merged/identity cap retained.
