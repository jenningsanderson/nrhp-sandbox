---
nrhp_ref: 86000183
name: US Post Office--Montrose Main
state: colorado
county: montrose
city: Montrose
address: 321 S. First St.
gers_id: 649bf7ac-de27-48b8-8517-c1a648b517d7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87707724444445
lat: 38.478702444444444
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000183.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000183.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000183
sculpt: sculpt.py
anchor:
  lon: -107.87707724444445
  lat: 38.478702444444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000A000000CDC8C5BD1EF85AC0415B73EC453D43404D501E7123F85AC0CCDD9D6B4E3D4340996B2CBC26F85AC02D54A3FC493D43405F8A613D24F85AC00615B078453D43405A468F8422F85AC00E260F55423D43408A71A36D21F85AC0AEE98BCE433D43409C69673D21F85AC00DC4B299433D434037D5A42520F85AC0D706DD14453D43401F20A9CF1FF85AC0B3D4D578443D4340CDC8C5BD1EF85AC0415B73EC453D4340
  bbox:
  - -107.8773642
  - 38.4785868
  - -107.8768763
  - 38.4789557
publishable: false
footprint_problem: oversize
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

# 86000183 — US Post Office--Montrose Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Renaissance Revival one-story full basement terra cotta post office rigid symmetry massive, five arched windows three entrance oversized keystones, belt course wave pattern parapet balustrade molding quoins lanterns, loading dock rear.

## Match decision

score38 dist2m margin4 over 311m2; chosen 831m2 oversize incl dock/grounds flagged.
Chosen GERS `649bf7ac-de27-48b8-8517-c1a648b517d7` v1, score 37.8, dist 2.2 m,
area 831 m², margin 3.7, sources OpenStreetMap, Overture height None, name None, evidence ['dist 2.2m'].
Anchor = footprint ring vertex-mean (-107.87707724444445, 38.478702444444444), never the NRHP point [-107.87733284799998, 38.47886768700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.3×23.1 m block (u at -48.9°, front +v), hip roof, 1 story.
2. Openings/features: 5 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.0 m / total 8.4 m — one-story monumental form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 86000183 US Post Office--Montrose Main (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2.5/3.5/2.5 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: five arched windows/entrances with oversized keystones token under dominant hip roof; balustrade parapet, quoins and lanterns absent
footprintProblem: oversize
