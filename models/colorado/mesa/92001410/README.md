---
nrhp_ref: 92001410
name: Hotel St. Regis
state: colorado
county: mesa
city: Grand Junction
address: 359 Colorado Ave.
gers_id: adebadb9-d311-4815-b174-997aa9ca9622
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.56639121111111
lat: 39.06604904444444
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001410
sculpt: sculpt.py
anchor:
  lon: -108.56639121111111
  lat: 39.06604904444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000A0000008018D7AE3F245BC015353DCD6E884340EC0214D93D245BC015353DCD6E8843408DE3D1D73D245BC0562D44E279884340E02648113E245BC08C40063C7A8843405B5029C041245BC02100DD3C7A88434085CFD6C141245BC0C70DBF9B6E88434003C6449440245BC0C70DBF9B6E884340A3A6029340245BC0C97ECCBD76884340EB5800AE3F245BC034BFF5BC768843408018D7AE3F245BC015353DCD6E884340
  bbox:
  - -108.5665135
  - 39.0658755
  - -108.5662746
  - 39.0662304
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001410 — Hotel St. Regis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Hotel St Regis three-story brick U plan phases 1892-1924 Commercial/Italianate, wood/sheet-metal cornice parapet flat roof, cupola NE corner, angled corner main entrance, evenly spaced windows.

## Match decision

score39 dist1m name Saint Regis margin21; 677m2.
Chosen GERS `adebadb9-d311-4815-b174-997aa9ca9622` v2, score 38.9, dist 1.1 m,
area 677 m², margin 21.3, sources OpenStreetMap, Microsoft ML Buildings, Overture height 8.331354141235352, name 'Saint Regis Building', evidence ['dist 1.1m'].
Anchor = footprint ring vertex-mean (-108.56639121111111, 39.06604904444444), never the NRHP point [-108.56626216499996, 39.066131151000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.2×20.6 m block (u at 89.9°, front +v), flat roof, 3 stories.
2. Openings/features: 9 front/back bays, 5 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 11.0 m / total 12.0 m — Overture 8.33m below 3-story eave; form/photo.
Gaps/inference: U/angled corner simplified rectangle, cupola corner. Mapillary not used.

## Judge reviews

# Independent judge — 92001410 Hotel St. Regis (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3.5/3/3.5/3.5 = 3.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: cupola present but flat roof modelled hip-like and U-plan/angled corner entrance filled to rectangle; evenly spaced windows match
footprintProblem: none — U-plan/angled corner filled
