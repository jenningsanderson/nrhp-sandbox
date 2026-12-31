---
nrhp_ref: 97000793
name: First National Bank Building
state: colorado
county: moffat
city: Craig
address: 502-506 Yampa Ave.
gers_id: e7fcc716-b371-446b-b525-ae25a712a20e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.5476631
lat: 40.51441516
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000793
sculpt: sculpt.py
anchor:
  lon: -107.5476631
  lat: 40.51441516
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000004df910540de35ac0d2448e63da4144409eebfb7010e35ac0a8c5e061da414440ce6f986810e35ac0b1524145d5414440d84ae82e09e35ac0514a0856d5414440c0081a3309e35ac02543e966da4144404df910540de35ac0d2448e63da414440
  bbox:
  - -107.5478785
  - 40.514321
  - -107.5474355
  - 40.5144776
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000793 — First National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1917 brick two-part commercial block 50x125ft faces east Yampa, tan brick south/east red north/west dark brown trim flat asphalt roof stepped parapet rowlock cap metal cornice stringcourses stone sills, second 1/1 windows, east/south storefronts modified awnings glass-block south five openings, east recessed central entry awning, south side+stair doors transoms, north/west segmental-arch windows. Photo 1 viewed east facade six upper windows stepped parapet storefront awnings.

## Match decision

Chosen GERS `e7fcc716-b371-446b-b525-ae25a712a20e` v2, score 90.0, dist 0.0 m,
area 645 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in dist0; second candidate 1619m2 dist0.6 rejected merged neighboring block. Footprint 37.4x17.2m vs text 38.1x15.2m close.
Anchor = footprint ring vertex-mean (-107.5476631, 40.51441516), never the NRHP point
(-107.54753083999998, 40.514471730000025).

## Model / stages / palette / heights

1 two-story flat-roof brick block; 2 east six upper windows storefronts/door, south storefront/glass block, side arch windows; 3 stepped parapet bands cornice awnings. Palette tan brick dark trim.

Heights eave 7.8 m / total 8.6 m: Eave 7.8/total 8.6m two-story; Overture height 8.12m corroborates.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 97000793 First National Bank Building (moffat, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2/2/3.5/4 = 2.90
Verdict: HELD
Largest discrepancy: Six upper east windows, stepped parapet, storefronts/awnings and recessed entry in photo are garbled dark shapes/sparse; model is a plain flat-roof slab.
footprintProblem: none

Footprint point-in, size close to 50x125ft. Tan brick/dark trim plausible.
