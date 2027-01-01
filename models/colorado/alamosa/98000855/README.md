---
nrhp_ref: 98000855
name: Sacred Heart Catholic Church
state: colorado
county: alamosa
city: Alamosa
address: 727 4th St.
gers_id: d60b7900-a0bb-4a6f-8004-10b3f9837983
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86819585789473
lat: 37.46963814210526
eave_height_m: 9.0
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000855.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000855.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000855
sculpt: sculpt.py
anchor:
  lon: -105.86819585789473
  lat: 37.46963814210526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000007c4cffed8d775ac080aa1b391cbc4240348694fa8d775ac0379089ef1fbc424046c373008e775ac0eff1f8ac21bc4240f37c618d8e775ac07274f0a721bc42407c1b51908e775ac01885138722bc4240cdc5843d92775ac095d4096822bc4240a346d73b92775ac0b39190ed21bc424061ad35ef93775ac03c1977de21bc42408510ebe893775ac049cd68f51fbc42403edaeed492775ac0ae08a3fe1fbc42405000c5c892775ac07ad33e671cbc4240c7c0954792775ac0f750476c1cbc4240a346d73b92775ac0050b71f618bc4240a94bc63192775ac0ddc545ff15bc4240e07e654a90775ac07ebd0c1016bc42403ab995148e775ac0ddf3572316bc4240ab15b71b8e775ac0531e824f18bc424010374cd98e775ac041e1a24918bc42405e30b8e68e775ac0b02eb8301cbc42407c4cffed8d775ac080aa1b391cbc4240
  bbox:
  - -105.8684042
  - 37.4694213
  - -105.8680377
  - 37.4698037
publishable: false
footprint_problem: cruciform
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000855 — Sacred Heart Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; rectory/arcade excluded, towers modelled to parapet height. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1928 Mission/Spanish Colonial Revival tan stuccoed-brick church 78x138ft two-story basement modified cruciform intersecting gables polygonal apse roof shed/hip extensions, unfinished twin towers, rectory+arcade excluded. Photo 1 viewed: twin-tower Mission front 3 arched doors.

## Match decision

Chosen GERS `d60b7900-a0bb-4a6f-8004-10b3f9837983` v3, score 63.7, dist 1.3 m,
area 985.5 m², name Sacred Heart Catholic Church, sources ['OpenStreetMap', 'Microsoft ML Buildings']. dist1.3m named score63.7.
Anchor = footprint ring vertex-mean (-105.86819585789473, 37.46963814210526), never the NRHP point [-105.86839355099994, 37.46971402500003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.0×41.9 m block on footprint axes (u at 1.2°,
   front at +v), gable_v roof, eave 9.0 m / total 12.5 m.
2. Openings/features: 5 front bays, 2 floor(s), features: tower cross arch buttress.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture stucco/brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 98000855 Sacred Heart Catholic Church

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed; rectory/arcade excluded.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Twin Mission towers are barely legible fragments at the far end; cruciform intersecting gables, polygonal apse and 3-arched-door front flattened into a huge red pyramid-roof slab including rectory area.
footprintProblem: cruciform/complex rectangle; footprint may include rectory area
