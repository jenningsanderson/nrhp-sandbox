---
nrhp_ref: 80003988
name: Main Building of Dixie College
state: utah
county: washington
city: St. George
address: 86 S. Main St.
gers_id: 8ffa3e27-9176-47f2-a3d8-3d1ef28fc9d7
overture_version: 2
status: finished
identity_held: false
lon: -113.58381150000001
lat: 37.10683665714286
eave_height_m: 11.4
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003988
anchor:
  lon: -113.58381150000001
  lat: 37.10683665714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000002306cb225e655cc0db526232b08d4240225cb7f75f655cc02f51bd35b08d4240827bf9f85f655cc0caeda87bae8d4240750c231862655cc0b3abda7fae8d4240334ba71a62655cc00283a44fab8d42407055230560655cc019c5724bab8d424099d4d00660655cc026a77686a98d4240b2c0b22d5e655cc0d3a81b83a98d42407c201e2e5e655cc0b5a91501a98d42408fd9fe3a5c655cc0cdebe3fca88d4240c579933a5c655cc06e6de179a98d4240de6575615a655cc086afaf75a98d4240b4e6c75f5a655cc0c01d4d9aab8d4240c02154a959655cc0969e9f98ab8d4240610212a859655cc013ba4be2ac8d4240cc423ba759655cc0e97c1dddad8d4240c63ab0775a655cc012fccadead8d4240d25b97755a655cc05ed5592db08d4240fa30314c5c655cc0b2d3b430b08d424030d1c54b5c655cc08ee32c91b08d424059a65f225e655cc076a15e95b08d42402306cb225e655cc0db526232b08d4240
  bbox:
  - -113.5841128
  - 37.1067196
  - -113.583597
  - 37.1069514
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 80003988 — Main Building of Dixie College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1911 Richardsonian Romanesque school, rough-faced red sandstone on grey volcanic foundation, raised basement + two full stories, hipped central mass, projecting gabled bays on each elevation with pent ends/patterned shingle, wide eaves, coupled brackets, round-arched entrance pavilion, tripartite window above, tall chimney; photo p.1 viewed from southeast. Now St. George Children's Museum.

## Match decision

Candidate 8ffa3e27 named 'St. George Childrens Museum' (current use of this building), 16.1 m, score 23.9, 868 m2; name identity strong, accepted without held flag.
Anchor = footprint ring vertex-mean (-113.58381150000001, 37.10683665714286), never the NRHP point
[-113.58345263599995, 37.10688479000004]. Footprint 867.6 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name St. George Childrens Museum. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 15.6 m. Eave 11.4/hip ridge 15.6 m: basement+2 stories from photo vs ~42 m length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Wide eaves/coupled brackets and grey volcanic foundation are simplified and entrance pavilion arch is small, but hipped central mass, projecting gabled bays, tall chimney and grouped windows match photo p.1.
footprintProblem: none
Regression check: Windows in regular groups on all elevations, pent gable ends present, no floating features; X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named current-use footprint 868 m2; rough red sandstone wall plausible. All categories meet the bar.
