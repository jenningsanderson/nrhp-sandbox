---
nrhp_ref: 93000577
name: Delta County Bank Building
state: colorado
county: delta
city: Delta
address: 301 and 305 Main St.
gers_id: 9407ead1-9e94-4a4f-b1b4-e11a7d88891a
overture_version: 1
status: finished
held_reason: null
lon: -108.07108703333334
lat: 38.74284148333333
eave_height_m: 8.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000577
sculpt: sculpt.py
anchor:
  lon: -108.07108703333334
  lat: 38.74284148333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000047cc47ad8b045bc0ca260a3e175f4340c83f33888f045bc0ee72b625175f434004fcbf8f8f045bc056eeaaac125f4340e37ca0cb8a045bc044dfddca125f4340a7ee25e88a045bc02416e75e165f4340898dc3aa8b045bc0a798de59165f434047cc47ad8b045bc0ca260a3e175f4340
  bbox:
  - -108.0712623
  - 38.7427574
  - -108.0709714
  - 38.7428968
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 93000577 — Delta County Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed (corner + east facade))

Late Victorian/Romanesque Revival, red brick with sandstone accents, stone foundation. Prominent square northeast-corner tower, three stories, pyramid roof with wood shingles, supported by polished pink granite column; corner entrance with paneled doors/sidelights/transom. Semicircular-arch second-story windows: two large keystone arches east, three north, tall slender double-hung between. Flat-headed first-story windows with transoms, recessed central east entrance with display windows. Dentil cornice second story, bracketed tower cornice, three narrow belt courses.

## Match decision

Score 36.2 at 3.8 m, margin 13.6; footprint 25.3×15.1 m (notched NE) fits two 25×125 ft lots combined. Larger candidates north/south rejected by distance/size.
Chosen GERS `9407ead1-9e94-4a4f-b1b4-e11a7d88891a` v1, score 36.2, dist 3.8 m,
area 365 m², sources OpenStreetMap, Overture height None.
Anchor = footprint ring vertex-mean (-108.07108703333334, 38.74284148333333), never the NRHP point [-108.07108587699997, 38.74293009300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.3×15.1 m block (u at 0.9°, front E), two-story flat-roof block + 3-story NE corner tower with pyramid roof.
2. Openings/features: arched upper windows east/north, storefront + corner door.
3. Refinement: belt courses, dentil band, granite corner column.

Heights eave 8.0 m / total 13.0 m — Eave 8.0m two stories, total 13.0m tower pyramid, from photo proportion; no Overture height.
Gaps/inference: Rear (west, stuccoed) fenestration simplified. Mapillary not used.

## Judge reviews

# Independent judge — delta/93000577

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Corner tower/granite column and dentil/belt detail coarse; rear fenestration simplified.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
