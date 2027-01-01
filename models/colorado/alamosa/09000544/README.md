---
nrhp_ref: 09000544
name: Alamosa Post Office
state: colorado
county: alamosa
city: Alamosa
address: 703 4th St.
gers_id: 728d7805-8d94-44af-8580-283246f93bd0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.86743096250001
lat: 37.4695983125
eave_height_m: 5.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000544
sculpt: sculpt.py
anchor:
  lon: -105.86743096250001
  lat: 37.4695983125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000070815f7e82775ac008ca6dfb1ebc424086f93c9086775ac061fbc9181fbc42408c15359886775ac05759805b1cbc424057a9ea2f85775ac0c89e98501cbc42408c60884185775ac030f2b22616bc424029a787b281775ac02abfb10c16bc424041d24c9c81775ac0b52d6fb31dbc42408edf258282775ac05c2a25ba1dbc424070815f7e82775ac008ca6dfb1ebc4240
  bbox:
  - -105.86759
  - 37.4694229
  - -105.8672858
  - 37.469699
publishable: false
footprint_problem: footprint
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

# 09000544 — Alamosa Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1935 single-story mezzanine post office central 60x87ft flat low-slope roof, smooth stucco clay tile/brick, terracotta coping door surround scuppers, multi-lite wood windows, curvilinear Mission parapet over entry, broad concrete stair. Photo 1 viewed: stucco post office central entry.

## Match decision

Chosen GERS `728d7805-8d94-44af-8580-283246f93bd0` v3, score 90.0, dist 0.0 m,
area 629.5 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. point-in score90; REJECT named modern Alamosa Post Office 261m away.
Anchor = footprint ring vertex-mean (-105.86743096250001, 37.4695983125), never the NRHP point [-105.86745252099996, 37.46950461600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.1×26.8 m block on footprint axes (u at 89.0°,
   front at +v), flat roof, eave 5.5 m / total 6.4 m.
2. Openings/features: 5 front bays, 1 floor(s), features: parapet steps arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.78, 0.68, 0.55, 1] roof [0.62, 0.36, 0.28, 1],
   texture stucco/terracotta. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 09000544 Alamosa Post Office

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Flat low-slope roof renders as a red pyramid over a near-square slab; curvilinear Mission parapet over entry, terracotta door surround and broad stair absent, wings inflate plan.
footprintProblem: footprint 630m2 vs central plan 486m2, wings included
