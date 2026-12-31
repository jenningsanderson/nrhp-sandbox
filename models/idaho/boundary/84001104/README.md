---
nrhp_ref: '84001104'
name: Fry's Trading Post
state: idaho
county: boundary
city: Bonners Ferry
address: Off US 95
gers_id: 2b5390e7-8762-41d4-9228-96d754b1f3c9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.317434973
lat: 48.699928009
eave_height_m: 3.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001104.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001104.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001104
sculpt: sculpt.py
anchor:
  lon: -116.317434973
  lat: 48.699928009
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000048b42e7f4f145dc0e18d16b199594840c58abf9250145dc05ef1796a9a5948409b7ba3b151145dc0ca3d1350975948400674154152145dc0a64d8bb097594840e1f31ec253145dc0b3710ee8965948400b7668fd52145dc0d2f24de4935948407172bf4351145dc031e1e18794594840301004c850145dc04e98309a95594840c60325604f145dc03d47e4bb94594840c6095dd34d145dc0b2f50ce1985948404ea214634f145dc0f3261aff9959484048b42e7f4f145dc0e18d16b199594840
  bbox:
  - -116.3176122
  - 48.6998258
  - -116.3172501
  - 48.7000249
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 84001104 — Fry's Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; merged/oversize irregular footprint, modelled portion placement inferred. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1.5-story horizontal-timber/log building composition siding, rectangular main block hall-parlor plan, 45-degree gable roof asphalt, rear ell hipped roof, front 3 bays central door flanked 1/1 sash, two brick chimneys one offset west in peak, 1-story hipped porch full front+east plain square posts exposed rafters, small rear shed. Photo 1 viewed from southeast.

## Match decision

Corrected rematch score90 point-in-footprint area303.7m2 irregular merged footprint far larger than log house in photo; modelled main block+rear ell+porch within footprint, remainder flagged merged/oversize. Original candidates ~380m away (matcher bug) rejected.
Chosen GERS `2b5390e7-8762-41d4-9228-96d754b1f3c9` v2, corrected score 90.0, dist 0.0 m,
area 303.7 m², sources OpenStreetMap, Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.317434973, 48.699928009), never the NRHP point
(-116.31731386999996, 48.69990454900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.7×20.9 m frame at 63.6°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 7.0 m from nomination form, stories and
photo proportion (Overture height 7.340853214263916). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
Historic-scale 9x7 m log block + smaller attached rear ell inset in merged 303.7 m2 footprint (placement inferred, flagged); horizontal log-course geometry and coarse stone texture replace clapboard read; 3-bay front, square porch posts, brick-course chimney.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
Rear ell demoted to 4.2x3.8 m / 2.8 m eave (was near main-block scale) with end sash; brick chimneys with thin dark coursing. Cap: merged/oversize 303.7 m2 footprint, placement inside it inferred. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 84001104 Fry's Trading Post

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: Merged/oversize irregular footprint (303.7 m2); rear ell reads detached/oversize and modelled portion placement is inferred
footprintProblem: merged

Point-in-footprint dist 0.0 m but footprint far larger than the 1.5-story log block. Steep gable, wrap hipped porch on posts, central door flanked by sash and two chimneys match photo from southeast; horizontal log/timber walls use clapboard texture, front openings partly obscured/regularized.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Log-course walls, 3-bay front, wrap porch posts and chimneys match southeast photo; no over-complication.
Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Merged/oversize irregular footprint (303.7 m2); historic log block+rear ell placement inside it is inferred and rear ell remains large
footprintProblem: merged

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Rear ell demoted and brick chimneys/log coursing read, but merged oversize footprint placement inferred and main roof steeper/front openings sparser than photo
footprintProblem: merged
