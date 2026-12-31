---
nrhp_ref: 96000200
name: Rochester Hotel
state: colorado
county: la-plata
city: Durango
address: 726 E. Second Ave.
gers_id: 0169f6a1-d1bf-404f-aae5-690086c12a7a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.879672975
lat: 37.271284775
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000200
sculpt: sculpt.py
anchor:
  lon: -107.879672975
  lat: 37.271284775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e3eebd094ff85ac02fcac749bca242404ee72f994ff85ac0f5eb9804b9a242409fc7cd154af85ac0205d11a1b6a24240fe2ec78649f85ac0eefa16e7b9a24240e3eebd094ff85ac02fcac749bca24240
  bbox:
  - -107.8798583
  - 37.2711984
  - -107.8794877
  - 37.2713711
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000200 — Rochester Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1890-92 two-story red brick hotel 37x87ft +10ft facade addition, segmentally arched windows stone sills, symmetrical facade central door pairs of windows, porch/balcony Tuscan columns, pressed-tin cornice/sign, stepped parapet south. Photo 1 viewed: 2-story brick hotel, central balcony.

## Match decision

Chosen GERS `0169f6a1-d1bf-404f-aae5-690086c12a7a` v2, score 58.2, dist 6.8 m,
area 355.5 m², name Rochester Hotel, sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECT point-in 228m2 strip; named Rochester 355m2 dist6.8m score58.2, dims match text.
Anchor = footprint ring vertex-mean (-107.879672975, 37.271284775), never the NRHP point [-107.87957711899998, 37.271381286000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.4×30.9 m block on footprint axes (u at 74.9°,
   front at +v), flat roof, eave 7.4 m / total 8.2 m.
2. Openings/features: 5 front bays, 2 floor(s), features: parapet porch balcony.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.25, 0.24, 0.26, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 96000200 Rochester Hotel

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/2.5/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Central porch/balcony with Tuscan columns, pressed-tin cornice/sign and stepped parapet not legible; symmetrical segmental-arch facade reads as generic 2-story brick block.
footprintProblem: none; dims 30.9x11.4m match 97x37ft
