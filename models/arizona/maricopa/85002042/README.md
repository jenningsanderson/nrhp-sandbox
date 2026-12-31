---
nrhp_ref: '85002042'
name: Anchor Manufacturing Co.
state: arizona
county: maricopa
city: Phoenix
address: 551 S. Central
gers_id: 8309e48e-3fb0-49cb-8921-584950315ab4
overture_version: 1
status: finished
held_reason: null
lon: -112.07343493
lat: 33.44250106
eave_height_m: 5.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002042
sculpt: sculpt.py
anchor:
  lon: -112.07343493
  lat: 33.44250106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000af8dc23fb6045cc0272e6c729db84040cfcf1e79b1045cc0386b4b789db840402eef607ab1045cc02bf9d85da0b84040a5f44c2fb1045cc0c0b8af5ea0b840403ab42330b1045cc00c361a65a2b840408d0ea37bb1045cc00c361a65a2b84040b78d507db1045cc04b13002da7b84040ece52d0db2045cc0b653292ca7b84040ece52d0db2045cc039a80e03a7b8404039c5f4ceb2045cc039a80e03a7b8404039c5f4ceb2045cc0a5ee6f75a5b84040d912a8b4b4045cc0a5ee6f75a5b84040d912a8b4b4045cc05ce84a04aab840404921dad8b6045cc05ce84a04aab840407fc16ed8b6045cc0327ac95a9eb84040af8dc23fb6045cc0272e6c729db84040
  bbox:
  - -112.0736601
  - 33.4423049
  - -112.0733145
  - 33.4426885
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002042 — Anchor Manufacturing Co.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge of stage-6. No new judge scores claimed.

## Evidence

1928 Anchor Manufacturing, 20th-century commercial 1 story 100x150ft brick/wood concrete bond beam, gabled V-groove metal roof, parapet S/W, corrugated metal E/N wire-cut brick S/W, wood storefront transom display remodelled concrete, two Central entrances corner-modified, 1-light wood awning windows, stepped parapets/band beams, wood/steel space enclosures behind. NPS Text not digitized; survey form+photos substitute cited. Front west Central/south.

## Match decision

Chosen GERS `8309e48e-3fb0-49cb-8921-584950315ab4` v1, score 90.0, dist 0.0 m,
area 1054.9 m², sources ['OpenStreetMap', 'USGS Lidar']. Point-in-footprint 90/0m/1055m2 margin 89.8; 32x42m fits 100x150ft. Modelled main+north enclosure within footprint, gabled V-groove roof inset behind parapets.
Anchor = footprint ring vertex-mean (-112.07343493, 33.44250106), never the NRHP point [-112.07336463599995, 33.44239931200008].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): single storefront row W/S, sparse high awning windows E/N (one-story reading), stepped parapets, concrete storefront base.
6. Fix round 2 (stage-6, addressing re-judge roof/materials): documented gabled V-groove metal roof added, ridge E-W parallel to south facade, inset behind S/W stepped parapets, eaves 5.55 m / ridge cap 6.4 m (within total height). Corrugated-metal E/N walls (and east gable, north enclosure E/N) now pale trim metal with grey corrugation ribs, distinct from wire-cut brick S/W; sparse fenestration and stepped parapets kept.

Palette WALL [0.62, 0.4, 0.32, 1] wire-cut brick S/W, ROOF [0.58, 0.60, 0.59, 1] weathered galvanized V-groove roof/corrugation ribs, trim [0.88, 0.83, 0.72] pale corrugated metal E/N + concrete base/bands, ACCENT dark glass, TEXTURE brick.
Heights eave 5.5 m / total 6.4 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85002042 Anchor Manufacturing Co.

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/2/2.5/3/4 = 2.90
Verdict: HELD
Largest discrepancy: fenestration is far denser than the supplemental photo - two full window rows on every elevation make the one-story plant read as two stories
footprintProblem: none

## Critique
Large flat-roof brick block with parapet/band, north enclosure, entrances and pilaster strips fits the point-in footprint and 100x150 ft scale. But storefront/transom openings are repeated uniformly around corrugated-metal east/north walls that should differ, stepped parapets are absent, and the remodelled concrete storefront is not distinguished. Survey-form substitute evidence (Text not digitized) limits detail.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Openings regular but excessive and overlapping the one-story reading; silhouette flat parapet correct, stepped parapet missing; no chimney/dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: documented gabled V-groove metal roof is modelled flat, and corrugated-metal east/north walls use the same brick palette as the wire-cut brick south/west facades
footprintProblem: none

### Critique
Single storefront row on west/south and sparse high awning windows on east/north restore the one-story reading, with stepped parapets, concrete storefront base, pilaster strips, parapet/band and north enclosure at near 100x150 ft scale within the point-in footprint. Storefront transoms and the corner-modified entrances are simplified, and survey-form substitute evidence limits detail.

### Regression / detail check
Regression vs stage-3: fenestration/parapets/base improved, complexity reduced; openings regular and no longer two-story, flat parapet silhouette correct, no chimney/dormers/signage expected.

## Re-judge round 2 (stage-6, separate from all prior sculptors/judges/fixers)

Evidence: cache-az8-7 survey-form substitute (NPS Text not digitized) and photos, stage-6 candidate.gltf (= rounds/stage-6.gltf, hash-verified) render vs stage-5 render, README palette, sculpt.py roof/wall materials. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity cap retained as before.

Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: gable pitch is so shallow (5.55 m eaves to 6.35 m ridge) it reads near-flat, and corrugated E/N walls are cream-pale with only token grey ribs
footprintProblem: none

### Critique
Both stage-5 gaps are addressed: the documented gabled V-groove metal roof is now modelled in weathered galvanized grey with an E-W ridge inset behind the S/W stepped parapets (brick west gable, corrugated east gable, ridge cap within the 6.4 m total), and corrugated-metal east/north walls (plus north enclosure E/N) are pale metal with grey ribs, clearly distinct from the wire-cut brick south/west facades in the render. Single storefront row W/S, sparse high awning windows E/N, concrete storefront base, pilaster strips, bond bands and stepped parapets keep the one-story reading at near 100x150 ft scale within the point-in footprint. Storefront transoms and corner-modified Central entrances remain simplified, and survey-form evidence limits detail.

### Regression / detail check
Regression vs stage-5: roof form and wall-material distinction improved, fenestration unchanged and regular, no return to the two-story reading; stepped-parapet silhouette correct, no chimney/dormers/signage expected. No complexity added without evidence (ribs are the documented corrugation).
