---
nrhp_ref: 99001407
name: Methodist Episcopal Church of Montrose
state: colorado
county: montrose
city: Montrose
address: 19 S. Park Ave.
gers_id: 67e30feb-2f86-4adf-b29a-57378fc5a9ca
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87361147837838
lat: 38.48063904864865
eave_height_m: 8.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001407
sculpt: sculpt.py
anchor:
  lon: -107.87361147837838
  lat: 38.48063904864865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000026000000F5C42929E6F75AC0C5ED2B6A8B3D434095719D90E7F75AC01D2DBDEC8D3D4340C5DB943CE8F75AC0BEE204018D3D4340187B2FBEE8F75AC0C92E62E98D3D434011E335AFEAF75AC071C1BE428B3D4340E2676D64E8F75AC0CD8EF925873D434083D261CFE8F75AC0A3570394863D43406BD84A43E8F75AC0A4158497853D4340B2E03433E9F75AC07BF83251843D4340F9CE79D7EAF75AC0E4FED945873D4340F9FC8BFBEAF75AC02C973215873D4340D5207134ECF75AC09CBC6D4B893D43409E184806EFF75AC0DFA3FE7A853D43407A4501ECEDF75AC03A234A7B833D4340B06FCC57EEF75AC010EC53E9823D4340AAC99DE3EDF75AC08E55EF15823D4340873B72FFECF75AC081BBA24A833D43401184752DEBF75AC0776110FD7F3D4340A5B67988EBF75AC0951E97827F3D434046F6F708EBF75AC0B351E79B7E3D4340FF1B203DEAF75AC065C80CAF7F3D434071D701C6E9F75AC0B3EF8AE07F3D4340C4341D4BE9F75AC071146A97803D434000C3972EE9F75AC0BEF33059813D434012D26410E9F75AC065F0E65F813D4340A766C526E8F75AC0DBD8918F823D4340EECD6F98E8F75AC0B16D5166833D43402A17CF45E8F75AC0A563737A833D4340BF3566C8E7F75AC07BCA202D843D4340CB3F44B4E7F75AC098C926AF843D43400156A247E7F75AC0E0A936EE833D43400D94CACAE5F75AC0D32357FB853D43406C263A26E6F75AC03212EB9E863D43404AB2B38DE4F75AC04F39CBD1883D434031B2648EE5F75AC02A15F99A8A3D4340C0E2152DE5F75AC09B125A208B3D434067800BB2E5F75AC024DCBF0D8C3D4340F5C42929E6F75AC0C5ED2B6A8B3D4340
  bbox:
  - -107.8739639
  - 38.4804263
  - -107.8733248
  - 38.4808937
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001407 — Methodist Episcopal Church of Montrose

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Romanesque Revival Akron Plan two-story church rusticated sandstone basement/water table trim coping parapeted gables crenellated towers, main gable roof tall arched windows, later addition connector.

## Match decision

score51 dist2m name United Methodist margin34; footprint 1214m2/55x32m merged church+addition flagged.
Chosen GERS `67e30feb-2f86-4adf-b29a-57378fc5a9ca` v3, score 51.4, dist 1.7 m,
area 1214 m², margin 34.8, sources OpenStreetMap, Microsoft ML Buildings, Overture height 8.060901641845703, name 'United Methodist Church', evidence ['dist 1.7m', "name-sim 0.52 'United Methodist Church'"].
Anchor = footprint ring vertex-mean (-107.87361147837838, 38.48063904864865), never the NRHP point [-107.87382287799994, 38.48053058900007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.0×32.5 m block (u at 40.6°, front +v), gable_v roof, 2 stories.
2. Openings/features: 3 front/back bays, 6 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 8.6 m / total 12.6 m — Overture 8.06m ~eave; gable/tower total.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 99001407 Methodist Episcopal Church of Montrose (montrose County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2/2/2/3.5/2 = 2.30
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: crenellated towers token at roof corners, parapeted gables and tall arched windows tiny/absent in oversize gable block
footprintProblem: oversize-merged — later addition merged into footprint
