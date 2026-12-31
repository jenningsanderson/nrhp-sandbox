---
nrhp_ref: '85001475'
name: Stoughton, Ralph H., Estate
state: arizona
county: maricopa
city: Phoenix
address: 805 W. South Mountain Ave.
gers_id: abb86c04-09ff-49fd-9043-6a93142ef8b4
overture_version: 3
status: finished
held_reason: null
lon: -112.0865775
lat: 33.3699595
eave_height_m: 3.8
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001475
sculpt: sculpt.py
anchor:
  lon: -112.0865775
  lat: 33.3699595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000082ca53b18c055cc02acf728f5baf4040a01111a38c055cc045b357c455af4040f07be58b87055cc0b02193e755af40402c38729387055cc03ea2f8e758af4040efbac84e89055cc01a283adc58af40401335875a89055cc0d04f278f5daf4040124658f98a055cc0acd568835daf40403cc505fb8a055cc0826a285a5eaf4040c48e6be88b055cc0dc6d72535eaf40401e92b5e18b055cc0a74c7b945baf404082ca53b18c055cc02acf728f5baf4040
  bbox:
  - -112.0867122
  - 33.3698049
  - -112.0863981
  - 33.3700669
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 85001475 — Stoughton, Ralph H., Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, fix round 2).
Status held: awaiting independent re-judge of stage-6. No new judge scores claimed.

## Evidence

1930-31 one-story Spanish Colonial Revival stuccoed adobe, asymmetrical archways varied mission-tile roofs, main flat rolled roof parapet mission-tile coping steps down rear, NW one-room low hipped mission-tile wing, shed porch roofs, L north facade large living window verandah massive beam/fan brackets adobe piers exposed rafters, S-stair roof garden, east battered chimney, rear half-circular observatory casement band/door, SW garage/maid + wood porte cochere. NPS Text+Photos; flat roof pale, terracotta only documented mission tile.

## Match decision

Chosen GERS `abb86c04-09ff-49fd-9043-6a93142ef8b4` v3, score 136.7, dist 0.0 m,
area 579.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named Ralph H. Stoughton Estate 136.7 point-in/polygon overlap/580m2; footprint includes garage/porte/observatory, modelled all within footprint.
Anchor = footprint ring vertex-mean (-112.08657750, 33.36995950), never the NRHP point [-112.08666367895222, 33.37003955319057].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): stepped flat roof levels with tile coping, tile garage hip, observatory cone, S-shaped roof-garden stair, massive verandah piers, battered chimney.
6. Fix round 2 (stage-6, addressing re-judge materials regression): flat main/rear roof surfaces restored to pale rolled roofing (trim material); terracotta ROOF retained only on documented mission tile — parapet coping bands, verandah/porch shed roofs, NW hipped wing, garage hip. Observatory cone, galvanized porte-cochere and fabric awnings also pale trim, not tile.

Palette WALL [0.9, 0.86, 0.78, 1] stucco, ROOF [0.64, 0.34, 0.22, 1] terracotta mission tile (coping/porch/NW wing/garage hip only), trim [0.88, 0.83, 0.72] pale rolled flat roofing/observatory cap/galvanized porte-cochere/awnings, ACCENT dark glass, TEXTURE stucco.
Heights eave 3.8 m / total 5.2 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85001475 Stoughton, Ralph H., Estate

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: varied mission-tile roof levels collapse to a flat main roof plus porch/wing tile, and the integral roof-garden staircase is missing
footprintProblem: complex

## Critique
Stuccoed adobe sprawl, flat main block with tile coping band, NW hipped-tile wing, north verandah with arched panels, large living window, half-circular observatory with casement band, garage/porte-cochere, awnings and chimney capture much of the estate. Massive verandah piers/beam brackets, exposed rafters and battered chimney form are simplified; observatory roof is a square hip over a cylinder. Named polygon identity is strong but the complex plan proportions are inferred.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Openings regular, observatory band continuous; silhouette flat+tile roofs present, roof-garden stair absent; chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/4/2.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: stage-5 flat main/rear roofs are painted full mission-tile terracotta instead of pale rolled roofing with mission-tile coping only, a materials regression from stage-3
footprintProblem: complex

### Critique
Stepped roof levels, tile garage hip, observatory cone (not square hip), integral S-shaped roof-garden staircase, massive verandah piers, battered east chimney, arched verandah panels and large living window address the prior feature gaps and capture the stuccoed-adobe estate. But the flat roof surfaces themselves are terracotta in both renders, contradicting the README palette/Section 7, and plan proportions remain inferred.

### Regression / detail check
Regression vs stage-3: features improved but materials regressed (pale flat roof lost); openings regular, observatory band continuous, stair/observatory/chimney silhouette present. Materials below bar keeps it held.

## Re-judge round 2 (stage-6, separate from all prior sculptors/judges/fixers)

Evidence: cache-az8-7 nomination text/photos, stage-6 candidate.gltf (= rounds/stage-6.gltf, hash-verified) render vs stage-5 render, README palette, sculpt.py materials. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; complex identity cap retained as before.

Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: complex plan proportions remain inferred and the half-circular observatory reads as a full circular turret under its pale cone
footprintProblem: complex

### Critique
The stage-5 materials regression is fixed: main and stepped-down rear flat roofs are now pale rolled roofing in the render, with terracotta retained only on mission-tile elements — parapet coping, verandah shed, NW hipped wing and garage hip — matching Section 7 ("flat roof covered with rolled composition... parapet wall with a mission-tile coping"). Observatory cone, galvanized porte-cochere and awnings are pale trim, not tile. Stepped roof levels, S-shaped roof-garden stair, massive verandah piers, battered east chimney, arched panels and large living window remain. Awnings are unstriped and stucco texture is flat, so materials recover to, not above, the stage-3 level.

### Regression / detail check
Regression vs stage-5: materials corrected with no geometry/opening change (identical bbox); openings regular, observatory casement band continuous, stair/chimney/verandah silhouette present, no dormers/signage expected. No new complexity without evidence.
