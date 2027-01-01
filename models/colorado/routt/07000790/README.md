---
nrhp_ref: 07000790
name: Steamboat Laundry Building
state: colorado
county: routt
city: Steamboat Springs
address: 127 and 131 11th St.
gers_id: 1bd49897-0974-452b-a011-364af7b2151f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.83583456000001
lat: 40.4863764
eave_height_m: 7.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000790
sculpt: sculpt.py
anchor:
  lon: -106.83583456000001
  lat: 40.4863764
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000317903CC7CB55AC0FE8D8708493E444082EFECE181B55AC0458DF8043F3E4440BF9D44847FB55AC0AC30C73C3C3E444036470CF17EB55AC040602F5E3D3E4440A4C7EF6D7AB55AC065315640463E4440317903CC7CB55AC0FE8D8708493E4440
  bbox:
  - -106.8360524
  - 40.4862133
  - -106.8355975
  - 40.4866038
publishable: false
footprint_problem: oversize-merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000790 — Steamboat Laundry Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: 1910 two-story flat-roof Twentieth Century Commercial, pressed red brick/blond sandstone, overall 57x106ft with 1-story river-rock rear + brick side additions, double storefront to 11th St, oblique/blunted corner entry, decorative brickwork, historic rear signage (not modelled).

## Match decision

score90 point-in-footprint margin63.1; footprint 664m2/42.9x15.4m longer than 106ft documented — merged row/additions flagged.
Chosen GERS `1bd49897-0974-452b-a011-364af7b2151f` v1, score 90.0, dist 0.0 m,
area 664 m², margin 63.1, sources OpenStreetMap, Overture height None, name 'Off The Beaten Path Coffee & Books', evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-106.83583456000001, 40.4863764), never the NRHP point [-106.83576996499994, 40.486541155000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.9×15.4 m block (u at 52.1°, front +v), flat roof, 2 stories.
2. Openings/features: 4 front/back bays, 7 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 7.4 m / total 7.9 m — two-story commercial/photo.
Gaps/inference: blunted corner and additions simplified; signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 07000790 Steamboat Laundry Building (routt County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2.5/2/3.5/2.5 = 2.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: 2-story block runs full merged length instead of stepping to 1-story river-rock/brick additions; oblique corner entry and double storefront not legible
footprintProblem: oversize-merged — footprint longer than documented 57x106ft, additions at full height
