---
nrhp_ref: '98001127'
name: Forrester, C.E., House
state: arkansas
county: scott
city: Waldron
address: 140 Danville Rd.
gers_id: 43ab9525-a1bd-4666-9286-79288417b292
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -94.0844787
lat: 34.8989048
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001127
sculpt: sculpt.py
anchor:
  lon: -94.0844787
  lat: 34.8989048
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000001704793668557c0c9e946b30d734140962f1e94668557c0451960d50f7341400c18c9c3678557c01c9ab2d30f734140a1d79fc4678557c0090fe4ea11734140bea5f7e8688557c0744f0dea11734140bea5f7e8688557c0f7bd970c117341404d463aa8698557c062fec00b11734140596721a6698557c0d6f95c120c73414012efa595678557c09538e1140c734140dd4e1196678557c0352a70b20d73414001704793668557c0c9e946b30d734140
  bbox:
  - -94.0845738
  - 34.8988059
  - -94.0843857
  - 34.8989843
publishable: false
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001127 — Forrester, C.E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1896 two-story weatherboard I-house with one-story vernacular east wing (T-plan), brick/stone piers, composition shingle gable roofs, wide frieze under boxed eaves, 2/2 double-hung windows with drip molds. Southern/front elevation faces Danville Road: pair of 2/2 windows, Craftsman porch abutting I-house and east wing, full-length one-story dropped-roof porch on battered posts over east wing, four concrete steps. Western elevation five-ranked with full-height gable-roofed porch on four square posts, central one-light door flanked by windows, three windows second level under porch roof, square one-light window in pediment. East wing gable end two windows; north rear four windows and gable stoop. Brick chimney in north view photo. Photos: west, east, north elevations viewed; Photos PDF placeholder.

## Match decision

Identity_held, wrong nearest rejected: nearest f42d9c4b rectangle 160 m2 score 30.8 dist 9.2 m does not match T-plan; chosen 43ab9525 score 19.7 dist 20.3 m area 248 m2 has T-shaped outline (west main block, east wing, north projection) matching nomination plan - shape convergence. Margin/identity flagged for judge/coordinator.
Chosen GERS `43ab9525-a1bd-4666-9286-79288417b292` v4, score 19.7, dist 20.3 m,
area 248 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.0844787, 34.8989048), never the NRHP point
(-94.08422975499997, 34.89872498100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×19.7 m frame (u at 0.0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 6.4 m / total 8.8 m. Eave 6.4 m/ridge 8.8 m main I-house, east wing eave 3.3 m, from two-story/one-story forms and photos.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/98001127

Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: identity_held T-shape reassignment over the nearer rectangle (chosen score 19.7, 20.3 m); south/front upper windows modelled as three where text documents the pair below and porch, and Craftsman porch detailing is simplified
footprintProblem: complex

Massing/roof: two-storey I-house, one-storey east wing (T-plan), dropped porch roofs - recognisable against photos. Openings: west five-ranked elevation with central door, three above, east wing two windows, north four windows present; some counts inferred. Features: full-height west gable porch on four posts, east-wing porch on battered-post substitutes, steps and brick chimney present. Materials: weatherboard, composition shingles, trim bands correct. Footprint: T outline (main block, east wing, north projection) converges with nomination plan, justifying rejection of wrong nearest rectangle, but identity remains held. Regression/detail: windows regular, chimney not spire, no invented signage/dormers.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
