---
nrhp_ref: '80004262'
name: Walters Jail
state: minnesota
county: faribault
city: Walters
address: 3rd and Main Sts.
gers_id: fd8be0bd-b51c-4ca8-be6b-591525563b38
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.67278965
lat: 43.6052665
eave_height_m: 3.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004262
sculpt: sculpt.py
anchor:
  lon: -93.67278965
  lat: 43.6052665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f73361a0106b57c052a456f377cd4540edf0d7640d6b57c08d32d1d677cd454035b742580d6b57c0f73878cb7acd45403ffacb93106b57c0bbaafde77acd4540f73361a0106b57c052a456f377cd4540
  bbox:
  - -93.6728898
  - 43.6052197
  - -93.6726895
  - 43.6053133
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004262 — Walters Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1906 one-storey false-front brick jail, gable asphalt-shingle roof, segmentally arched openings, barred grills front+side windows, office front/detention rear. Photo SE perspective viewed: door right of centre, small barred window left, sign band on parapet.

## Match decision

Chosen GERS `fd8be0bd-b51c-4ca8-be6b-591525563b38` v4, score 20.5, dist 19.5 m,
area 159.6 m², sources Microsoft ML Buildings. nearest 19.5m score20.5 area160m2 10.1x16.0, assumptive identity_held (larger than photo suggests, may include later park structure).
Anchor = footprint ring vertex-mean (-93.67278965, 43.60526650), never the NRHP point [-93.67245006399997, 43.60523049100004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.1×16.0 m frame (u at 89°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.9 m / total 5.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004262 (mn20j, independent judge, not sculptor)

Scores: 2/2/2/3/1 = 2.00
Verdict: HELD
Largest discrepancy: 10.1x16.0m/160m2 footprint makes the small false-front jail a long gable shed; barred door/window and sign band not legible
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: False-front parapet, segmental arches and brick palette are present in script, but photo shows a compact brick box with door right, small barred window left and WALTERS JAIL sign; model proportions/openings contradict that. Assumptive match may include later park structure.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
