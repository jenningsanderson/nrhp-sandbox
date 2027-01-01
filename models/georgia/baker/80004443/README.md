---
nrhp_ref: '80004443'
name: Baker County Courthouse
state: georgia
county: baker
city: Newton
address: Courthouse Sq.
gers_id: 4e14b9c0-f4a2-4d9c-a8d9-b7239697c186
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; match score 33.7 dist 6.3m just below threshold, unsure-match
  (final judge explicitly no leaveOffMap)
lon: -84.33531495
lat: 31.31434949
eave_height_m: 8.6
total_height_m: 19.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004443
sculpt: sculpt.py
anchor:
  lon: -84.33531495
  lat: 31.31434949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006bc71eeb731555c06ef9484a7a503f40957142d7741555c07a0327367a503f40c40ce8e0741555c01e786b4f7f503f40642c89a2761555c0600bd5287f503f40fff04e99761555c0508479347a503f405dae34df771555c0b691a1197a503f40f25602ce771555c04399fc0571503f40cbcf57da731555c0ba6d3a5d71503f406bc71eeb731555c06ef9484a7a503f40
  bbox:
  - -84.3354414
  - 31.3142246
  - -84.3351961
  - 31.3144426
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; match score 33.7 dist 6.3m just below threshold, unsure-match
    (final judge explicitly no leaveOffMap)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004443 — Baker County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 2.5/3/3/3.5/3 = 3.0 HELD (JUDGE.md, footprintProblem: unsure-match); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Thematic nomination text: 1900 Romanesque Golucke courthouse, cross plan, hipped roof with intersecting gables, tall capped clock tower over large round-arch entry, two-story pedimented pavilions framing tower with triple blind arcades and pilasters, corner turrets, American-bond brick, stone foundation. NPS Photos PDF is not digitized (labelled); front elevation/colours checked against a Wikimedia Commons photograph cached locally.

## Match decision

Chosen GERS 4e14b9c0-f4a2-4d9c-a8d9-b7239697c186 v4, score 33.7, dist 6.3 m, area 435.2 m², Microsoft ML Buildings, margin 33.7 over next candidate. Just below the 34 threshold, so identity_held is flagged; centroid converges with published old-courthouse coordinates and the main-block + rear-cross-wing footprint matches the cross plan. No duplicate GERS.
Anchor = footprint ring vertex-mean (-84.33531495, 31.31434949), never the NRHP point
(-84.33518854799996, 31.314422206000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.96×23.68 m frame (u at 1.4°), blocks/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, vents/signs as documented; lettering not modelled.
5. Fix (judge largest): clock tower narrowed 5.2→3.6 m and raised (walls to 16.0 m, steep white pyramid cap to 19.4 m), corner turrets slimmed (r 0.85→0.42, cones 1.05→0.56), pavilions widened to meet tower with taller pediment gables (11.2 m), triple upper arcades now blind brick (wall mat), clock disc enlarged.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: No NPS photos digitized; side/rear fenestration follows documented round-arch rhythm and is inferred. Tower/pavilion heights from front-photo proportion; clock hands/lettering not modelled.
Mapillary not used — NPS text/photos were sufficient (Baker courthouse: NPS photos
not digitized, front checked against cached Wikimedia Commons photo).

## Judge reviews

Judge: j-ga8a (separate agent 4d8c10e9-246d-4a11-9f6c-244977e9944b, not sculptor). Evidence: nomination Section 7 text + cached Photos/montage in cache-ga8a (80004443: NPS photos not digitized, cached Wikimedia front photo) vs candidate.gltf render (pipeline/render_gltf_png.py) and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/3/3/3.5/3 = 3.0
Verdict: HELD
Largest discrepancy: clock tower is too wide and squat with a shallow pyramid cap, versus the tall narrow tower and steep white cap in the front photo; oversized cone turrets at all four main corners further distort the silhouette.
footprintProblem: unsure-match

Critique: Cross plan, hipped main roof with intersecting/pavilion gables, pedimented pavilions, triple upper arcades, pilasters, round-arch entry and clock disc are all attempted, and red American-bond brick/light roof palette is correct. But pavilion gables are shallow strips on an over-dominant hip, triple blind arcades read as dark glazed windows, lower pavilion fenestration is simplified, and rear cross-wing gable is overscale. NPS photos not digitized (labelled); side/rear rhythm is inferred from text, so cannot score higher. Match score 33.7/dist 6.3m, just below threshold, identity_held: footprint fit 3 with unsure-match (no leaveOffMap).
Regression/detail check: arched openings regular; silhouette errors are tower cap proportions and corner turrets/finials (too large, too many prominent cones), clock face present but small. No signage/chimney invention.

Final re-judge (stage-5): rj-ga8a (separate agent 41118e78-4e9e-4b76-a476-790d8516de42, not sculptor, not stage-3 judge). Evidence: nomination Section 7 text + Photos PDF viewed (cache-ga8a not found on disk; NPS Text/Photos PDFs re-fetched sequentially cache-first to /tmp/rj-ga8a/cache; 80004443 NPS photos not digitized, text-only, front per README's cached-Wikimedia description not re-viewed) vs candidate.gltf (=rounds/stage-5.gltf, byte-identical) render via pipeline/render_gltf_png.py, stage-3 render for regression, and sculpt.py palette/features. Pass bar mean>=3.5, none<3, footprint>=3. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3/3/3.5/3.5/3 = 3.2
Verdict: HELD
Largest discrepancy: tower fix lands (narrowed/raised, steep white cap, slimmed corner turrets, blind brick arcades, larger clock), but pavilion pediment gables remain shallow strips on an over-dominant hip and the rear cross-wing gable is overscale; side/rear fenestration is inferred (NPS photos not digitized).
footprintProblem: unsure-match

Critique: Cross plan, hipped roof with intersecting gables, pedimented pavilions framing tower, triple blind arcades with pilasters, round-arch entry and clock now read per thematic-nomination text. Red American-bond brick/light roof palette correct. Lower pavilion fenestration still simplified. Match unchanged score 33.7/dist 6.3m, identity_held: footprint fit 3 with unsure-match (no leaveOffMap).
Regression/detail check: arched openings regular, turret/clock silhouette improved stage-3->5, no signage/chimney invention; remaining silhouette error is hip/pavilion-gable proportion.
