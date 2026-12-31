---
nrhp_ref: '85002041'
name: 6th Avenue Hotel-Windsor Hotel
state: arizona
county: maricopa
city: Phoenix
address: 546 W. Adams
gers_id: 0c89139c-ac32-474e-8322-f505a47435f3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08124275
lat: 33.44959744
eave_height_m: 13.0
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002041
sculpt: sculpt.py
anchor:
  lon: -112.08124275
  lat: 33.44959744
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000034677dca31055cc069be94cb90b940409fa7a6c931055cc0207c28d192b940405c50847934055cc0737a83d492b94040bb6fc67a34055cc07ba587fc8eb940405caf44fb33055cc07ba587fc8eb94040518e5dfd33055cc06d8088c388b94040fd30427834055cc06d8088c388b940405c50847934055cc0cd7a8c4d86b940407528f9c731055cc00f3c084b86b94040e16822c731055cc07ebd67c988b94040e0ad3dfd31055cc07ebd67c988b94040580f4efa31055cc069be94cb90b9404034677dca31055cc069be94cb90b94040
  bbox:
  - -112.0813281
  - 33.4494108
  - -112.0811632
  - 33.4497934
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 85002041 — 6th Avenue Hotel-Windsor Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Built 1893 6th Avenue Hotel, Windsor Hotel 1925, 1935 Modern facade: stucco facade, clay-tile eaves/parapet, casement steel windows clerestory segmental-arch entry, storefront original glass wood toplights, modern pilasters/niches parapet above windows, vertical HOTEL sign in photo, dimensions form 50x150ft. NPS Text not digitized; substitute survey form+photos in Photos PDF cited, inference flagged. Front south to Adams.

## Match decision

Chosen GERS `0c89139c-ac32-474e-8322-f505a47435f3` v1, score 21.1, dist 34.9 m,
area 555.8 m², sources ['OpenStreetMap', 'USGS Lidar']. REJECT nearest unnamed 855m2/0.5m (7.6m high, wrong massing); reassignment to New Windsor Hotel 556m2 15.3x42.3m/12.4m high at 34.9m: name+50x150ft dimensions+4-story photo convergence identity_held.
Anchor = footprint ring vertex-mean (-112.08124275, 33.44959744), never the NRHP point [-112.08113985799997, 33.449096127000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): side/rear fenestration reduced to sparse evidenced rhythm; clay-tile terracotta parapet; sign within footprint/non-accent.

Palette WALL [0.86, 0.8, 0.7, 1] ROOF [0.62, 0.32, 0.2, 1] ACCENT dark glass, TEXTURE stucco.
Heights eave 13.0 m / total 13.9 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 85002041 6th Avenue Hotel-Windsor Hotel

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: side and rear elevations invented as uniform 12-bay by 4-floor grids and clay-tile eaves/parapet rendered as a pale band
footprintProblem: none

## Critique
Four-story stucco slab at documented 50x150 ft scale, south storefront/clerestory row, segmental-arch entry, pilasters, parapet band and abstract vertical HOTEL sign box match the supplemental photo in outline. Steel casement subdivision, niches and storefront toplights are simplified, and lettering is ticks, not text. Name/dimension reassignment convergence caps footprint fit at 3.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Front bays regular, side/rear grids regular but invented; silhouette slab+parapet+sign correct, sign lettering abstract; no chimney/dormers expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: identity is name/dimension reassignment convergence, capping footprint fit; pilaster fins above the parapet and HOTEL sign lettering remain weak
footprintProblem: none

### Critique
Four-story stucco slab at near documented 50x150 ft scale, south storefront/clerestory row, segmental-arch entry, pilasters, clay-tile terracotta parapet band and vertical sign within the footprint match the survey-form substitute/photo in outline; side/rear fenestration is sparser than stage-3 invented grids. Steel casement subdivision, niches and storefront toplights are simplified and side rows remain inferred.

### Regression / detail check
Regression vs stage-3: fenestration/parapet/sign improved, complexity reduced; front bays regular, slab+parapet+sign silhouette present, no chimney/dormers expected. Identity cap retained as before.
