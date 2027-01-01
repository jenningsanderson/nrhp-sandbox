---
nrhp_ref: 79000613
name: Newman Block
state: colorado
county: la-plata
city: Durango
address: 801--813 Main Ave.
gers_id: 7100f97f-cd42-4f3f-bba2-83bc85a5c90e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.8815231
lat: 37.2726192
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000613
sculpt: sculpt.py
anchor:
  lon: -107.8815231
  lat: 37.2726192
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000e805df264f85ac0222b099ae0a24240af7ac03c64f85ac038d1f8cfe4a24240c89a91416ef85ac0c465cba8e8a242409d8b75606ff85ac0d027f224e9a242402cfea5fb6ff85ac09d685721e5a242406aa164726af85ac06ed685c4e2a242400e805df264f85ac0222b099ae0a24240
  bbox:
  - -107.8818349
  - 37.2724793
  - -107.881118
  - 37.27274
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000613 — Newman Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; lettering not modelled. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Richardsonian Romanesque 3-story brick/sandstone block, east facade 6 bays commercial front, south 5 bays street/12 above, rubble courses + stringcourses, double-hung windows, radiating voussoirs, cornice + decorative parapet, NEWMAN BLOCK lettering (not modelled). Photo 1 viewed: rusticated stone corner block.

## Match decision

Chosen GERS `7100f97f-cd42-4f3f-bba2-83bc85a5c90e` v2, score 90.0, dist 0.0 m,
area 894.4 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-107.8815231, 37.2726192), never the NRHP point [-107.88119884999998, 37.27251322200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 62.0×14.7 m block on footprint axes (u at 166.2°,
   front at +v), flat roof, eave 11.5 m / total 12.4 m.
2. Openings/features: 6 front bays, 3 floor(s), features: parapet canopy arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.45, 0.22, 0.18, 1] roof [0.72, 0.66, 0.58, 1],
   texture brick/sandstone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 79000613 Newman Block

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3/2.5/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Richardsonian Romanesque identity absent: rusticated arched east/south facades, storefront arcade, stringcourses, cornice/decorative parapet not legible; long tan block with sparse windows and an odd small canopy.
footprintProblem: footprint 62x14.7m long block
