---
nrhp_ref: '80004264'
name: District No. 40 School
state: minnesota
county: faribault
city: Wells
address: MN 109
gers_id: a6039901-bef2-4d1a-a98a-3b6978fe79f1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.82729877
lat: 43.74594672
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004264
sculpt: sculpt.py
anchor:
  lon: -93.82729877
  lat: 43.74594672
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000054b99a86f27457c0f660527c7cdf4540186d9f9ff37457c0de1e84807cdf4540bf6955a6f37457c0e62fe35c79df4540797eac3bf17457c05775fb5179df4540fc00a436f17457c06dc5feb27bdf45407e384888f27457c07f02deb87bdf454054b99a86f27457c0f660527c7cdf4540
  bbox:
  - -93.8273712
  - 43.7458899
  - -93.8272225
  - 43.745987
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004264 — District No. 40 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1896 1.5-storey rectangular clapboard school, always painted pink white trim/4-panel door, simple gable asphalt roof, 1-storey shed-roof vestibule, sunburst pediments, tall 1/1 windows N+S with stained-glass transoms (boarded), bell tower+chimney removed, moved 1976. Photo NE perspective viewed.

## Match decision

Chosen GERS `a6039901-bef2-4d1a-a98a-3b6978fe79f1` v4, score 28.9, dist 11.1 m,
area 109.7 m², sources Microsoft ML Buildings. nearest 11.1m score28.9 area110m2, assumptive identity_held.
Anchor = footprint ring vertex-mean (-93.82729877, 43.74594672), never the NRHP point [-93.82717735399996, 43.746057173000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.9×10.6 m frame (u at 179°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80004264 (mn20j, independent judge, not sculptor)

Scores: 3/2/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: windows float beyond the gable end and tall N/S window rhythm with stained-glass transoms is missing
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Pink clapboard/white trim, simple gable and shed vestibule are right; sunburst pediments are token, boarded tall 1/1 windows and 1.5-storey proportions are weak, removed bell tower/chimney correctly absent. Assumptive nearest 11.1m/110m2.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
