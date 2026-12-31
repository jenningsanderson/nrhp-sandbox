---
nrhp_ref: '93001095'
name: Poteau Work Center Residence No. 2
state: arkansas
county: scott
city: Waldron
address: Poteau Work Center Access Rd., off AR 80
gers_id: 3eef6317-ab2d-4326-922a-1128ef6535eb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.06909
lat: 34.8947535
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001095.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001095.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001095
sculpt: sculpt.py
anchor:
  lon: -94.06909
  lat: 34.8947535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a45181936d8457c04fc939b18772414016f9f5436c8457c06f4a79ad84724140e1eb6b5d6a8457c0f7b182df867241407044f7ac6b8457c0d73043e389724140a45181936d8457c04fc939b187724140
  bbox:
  - -94.069188
  - 34.894674
  - -94.068992
  - 34.894833
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001095 — Poteau Work Center Residence No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

c.1939 CCC single-story frame residence, rectangular plan, gable roof, continuous stone foundation, novelty siding, asphalt shingles. North elevation: two sets of 6/6 double-hung windows with metal awnings, one-bay central front porch with stone steps, three columns at front corners, classical pediment with returns under gabled porch roof intersecting main roof. West: covered garage addition with utility shed at north end. South: screened porch on rear L under shed roof, door and 6/6 window. East: gabled side projection with pair of 6/6 windows, rear L window with awning. Interior brick chimney east of center on south roof slope. Section 7 text read; Photos PDF placeholder.

## Match decision

Chosen score 34.0, dist 6.0 m, area 162 m2, margin 33.5. Near-square 12.9x12.5 m footprint merges house, garage and rear L; main house modelled within it, complex flagged.
Chosen GERS `3eef6317-ab2d-4326-922a-1128ef6535eb` v4, score 34.0, dist 6.0 m,
area 162 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.0690900, 34.8947535), never the NRHP point
(-94.06923956199995, 34.89479999500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.9×12.5 m frame (u at 35.0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 3.4 m / total 5.8 m. Eave 3.4 m/ridge 5.8 m from single-story form and porch pediment description.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/93001095

Scores: 3/3/4/3/3 = 3.2
Verdict: HELD
Largest discrepancy: near-square merged footprint forces house, garage and rear L into one block; east gabled side projection with paired 6/6 windows and window awnings are missing, roof junctions read messy in render
footprintProblem: complex

Massing/roof: single-storey gabled house with lower garage block and rear shed L approximated inside the merged polygon. Openings: north porch door flanked by two window sets, garage door, rear door/window present; east pair and awnings absent. Features: one-bay porch with three columns, pediment gable, stone steps and interior brick chimney on south slope are good. Materials: novelty siding/asphalt shingle plausible, colour inferred. Footprint: score 34, 6 m, but polygon merges house/garage/rear L (complex). Regression/detail: no over-complication beyond documented parts; chimney present, no invented dormers.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
