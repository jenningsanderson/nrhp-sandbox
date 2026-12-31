---
nrhp_ref: '87001602'
name: Washington County Courthouse
state: idaho
county: washington
city: Weiser
address: E. Court St.
gers_id: cdd8d088-3d13-4859-80de-00367bc69eb0
overture_version: 2
status: finished
held_reason: null
lon: -116.9663026
lat: 44.24745222
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001602
sculpt: sculpt.py
anchor:
  lon: -116.9663026
  lat: 44.24745222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000004a0e338fd73d5dc0cce5ab89aa1f4640bd76c47cd43d5dc0556d927aaa1f46402ebcdc71d43d5dc0bef73768af1f464096f8927cdb3d5dc06b27ef88af1f4640ef12e687db3d5dc02c1cf79caa1f46404a0e338fd73d5dc0cce5ab89aa1f4640
  bbox:
  - -116.9665241
  - 44.2473901
  - -116.9660916
  - 44.2475444
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 87001602 — Washington County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Detached two-story Moderne courthouse, concrete with mixed paint-and-sand veneer, long rectangular plan horizontal massing, flat roof; front north elevation nine bays (centered entrance, four window bays each side, concrete steps with lamps, small vertical windows flanking entry, band of three vertical second-story windows above entry), east elevation centered entrance 3 bays north/2 south, west centered entrance 2 bays each side, rear twelve window bays. Photo view from northwest.

## Match decision

Chosen candidate 0 score 51.6 (>=34) dist 7.3m area 569.6m2 name 'Washington County', margin 11.6; rejected larger Sheriff's Office merged block candidate 1. No duplicate GERS.
Anchor = footprint ring vertex-mean (-116.966302600, 44.247452220), never the NRHP point
(-116.96618066299999, 44.24732484100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 180°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.79, 0.72, 1], roof [0.45, 0.43, 0.4, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture concrete.
Gaps: Moderne streamlined detail simplified to bands/vertical entry windows; lamps not modelled. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Long flat-roofed Moderne block and bay rhythm read on all elevations; largest gap is streamlined entry detail (lamps, vertical entry windows, steps) simplified to bands and a plain door, with some lower front bays inset.
footprintProblem: none
