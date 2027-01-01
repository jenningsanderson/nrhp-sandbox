---
nrhp_ref: 04000259
name: Montrose Masonic Temple, Lodge No. 63
state: colorado
county: montrose
city: Montrose
address: 509-513 E. Main St.
gers_id: e5d042db-13d4-4b4a-92a5-a55c506f5c0b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87516766000002
lat: 38.480940340000004
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000259
sculpt: sculpt.py
anchor:
  lon: -107.87516766000002
  lat: 38.480940340000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000FF27DAB001F85AC059DE550F983D4340A9424D3E07F85AC0F2176998903D4340EC3AAF0C05F85AC0001A4A928C3D434094FB1D8A02F85AC0BAC1AB40883D43403D242136FDF75AC0573F36C98F3D4340FF27DAB001F85AC059DE550F983D4340
  bbox:
  - -107.8754421
  - 38.4807206
  - -107.8748298
  - 38.481203
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000259 — Montrose Masonic Temple, Lodge No. 63

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: three-story flat-roof brick/stone Masonic temple retail storefronts recessed central door stone pilasters balcony balustrade, five-bay recessed windows four Tuscan stone columns, stone cornice sloped parapet plaque corner piers medallions.

## Match decision

score37 dist3m margin16; footprint 1443m2/38.8x37.6m merged commercial block flagged.
Chosen GERS `e5d042db-13d4-4b4a-92a5-a55c506f5c0b` v2, score 37.4, dist 2.6 m,
area 1443 m², margin 16.0, sources OpenStreetMap, Overture height None, name None, evidence ['dist 2.6m'].
Anchor = footprint ring vertex-mean (-107.87516766000002, 38.480940340000004), never the NRHP point [-107.87546856199998, 38.48098571300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.8×37.6 m block (u at 40.5°, front +v), flat roof, 3 stories.
2. Openings/features: 5 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 11.2 m / total 12.4 m — three-story form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 04000259 Montrose Masonic Temple, Lodge No. 63 (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2/2.5/2/3.5/2 = 2.40
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: five-bay recessed windows with four Tuscan columns, balcony balustrade and stone cornice absent; vast flat slab with tiny windows
footprintProblem: oversize-merged — merged block footprint
