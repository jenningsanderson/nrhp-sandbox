---
nrhp_ref: '80001325'
name: First Baptist Church of Emmett
state: idaho
county: gem
city: Emmett
address: 1st St. at Hayes Ave.
gers_id: fb3544f5-4712-45bc-b493-e86789a93364
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.4984523
lat: 43.874910337
eave_height_m: 7.2
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001325
sculpt: sculpt.py
anchor:
  lon: -116.4984523
  lat: 43.874910337
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003621ad31e81f5dc0298aa1e6f5ef4540deb3098be51f5dc064181ccaf5ef45406d29d65fe51f5dc0d1f7640ffeef4540f6ca619ce41f5dc0017c0107feef45406d156987e41f5dc08e3ee60302f04540e2676d64e81f5dc03469ae2e02f04540a1bdfa78e81f5dc007dd1445feef4540fa360e06e81f5dc08a5f0c40feef45403621ad31e81f5dc0298aa1e6f5ef4540
  bbox:
  - -116.498564
  - 43.8746884
  - -116.4983233
  - 43.8750666
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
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

# 80001325 — First Baptist Church of Emmett

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1909-15 imposing red-brick church, stone/light-brick trim, faces south, rectangular body, flared hip-and-ridge roof front-to-back, broad hip-roofed half-hexagonal side bays, tall battlemented bell tower with main entry outset at left front corner (round-arched stained/louvered ranges, stone-coped merlins, corbeled courses), tall gabled pavilion with large round-arched stained-glass window outset at right front flanked by parapets, very tall basement with light-brick quoins and outset stone sill course, large round-arched stained windows in side bays under barrel caps. Photo 1 from southeast viewed.

## Match decision

Chosen named 'Emmett First Baptist Church' fb3544f5 point-in-footprint (true dist 0.0m recomputed), area 616.9m2; parish building 471b565b 28m east rejected (separate), Sacred Heart a40fd006 24m south is 80001323. Original score/distM not trusted (offset bug).
Chosen GERS `fb3544f5-4712-45bc-b493-e86789a93364` v1, true dist 0.0 m, area 616.9 m², Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-116.4984523, 43.874910337), never the NRHP point.
Note: idaho-matches.json score/distM have a known systematic offset bug and were
not trusted; distances above are recomputed from candidate outline vs NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.3×41.8 m u/v bounds (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/crosses only as documented; lettering not modelled.

Heights eave 7.2 m / total 11.5 m from nomination form, stated dimensions and
photo proportion. Palette wall [0.55, 0.26, 0.19, 1], roof [0.32, 0.29, 0.27, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Gaps: unseen elevations follow documented rhythm; merged/assumptive portions flagged
in held_reason and match decision. Mapillary not used — NPS text/photos sufficient
(or, where photos not digitized, text dimensions used and flagged).

Stage-5 fix (2026-12-30): body shortened from 41.8 m bounds to ~17x24 m historic block, north remainder demoted; square battlemented tower with merlons all sides + corbel bands, half-hexagonal hip-capped side bays, regular sash (no star mullions). `rounds/stage-5.gltf` = candidate; sculpt.py verified run. Awaiting re-judge; no scores claimed.

Stage-6 fix (2026-12-30): eave raised for imposing proportion, hip roof steeper with thin eave (no oversized slab); true half-hexagonal side bays full-height with arch sash on cheeks; north remainder demoted to low single-plane shed; plain sash. Footprint fit adequate-not-exact as judged. `rounds/stage-6.gltf` = candidate; sculpt.py verified run; render-checked for window regularity/silhouette/orientation. Awaiting re-judge; no scores claimed.

## Judge reviews

# Judge — 80001325 First Baptist Church of Emmett (gem, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-4 (Ririe 100003924 photos not digitized, text only), plus corrected-candidates.json true distances. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color. Window regularity and silhouette details checked explicitly.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: Body is over-elongated (41.8 m bounds, 616.9 m2 point-in named footprint) and battlemented tower/half-hexagonal side bays are weak; windows irregular/star-mullioned
footprintProblem: none

Photo: imposing brick church, tall battlemented left tower, right gabled pavilion with large round-arch window, tall basement. Model has tower, pavilion, arch and basement band, but proportions and regularity fall short. Fix: regularize sash, strengthen merlins/corbeling and side bays.

## Independent re-judge (stage-5, 2026-12-30)

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: body shortened vs stage-3 and battlemented tower/pavilion arch read, but model is squat vs imposing photo, hip roof is an oversized slab, half-hexagonal side bays read as wedges and sash carry X mullions
footprintProblem: none — point-in named 616.9 m2 outline; north remainder demoted within it, so fit is adequate not exact

## Independent re-judge (stage-6, 2026-12-30)

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: battlemented tower, gabled pavilion with large arch window and full-height half-hexagonal side bays present, plain sash, no regression; but body remains squat/long vs imposing photo, pavilion arch head is stepped/messy and north remainder sprawls
footprintProblem: none — point-in named 616.9 m2 outline; north remainder demoted within it, so fit is adequate not exact
