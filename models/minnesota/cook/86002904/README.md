---
nrhp_ref: '86002904'
name: Scott, Jim, Fishhouse
state: minnesota
county: cook
city: Grand Marais
address: US 61 at Fifth Ave.
gers_id: bb3de18b-b98a-4e2c-a03f-558f7c7ec17d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.34033055
lat: 47.74878135
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002904.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002904.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002904
sculpt: sculpt.py
anchor:
  lon: -90.34033055
  lat: 47.74878135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f89fa124c99556c00844e3e4d9df4740cf20f422c99556c09e57e13bd6df47403b6af1cec69556c0c8d68e3dd6df474065e99ed0c69556c031c390e6d9df4740f89fa124c99556c00844e3e4d9df4740
  bbox:
  - -90.3404018
  - 47.7487254
  - -90.3402593
  - 47.7488373
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002904 — Scott, Jim, Fishhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Scott Fish House, rectangular wood-frame gable roof about 25x30ft, single-leaf door centred south facade, north shed-roof structure 25x10ft, wood-shingled walls tar-paper roof, shed tar-paper walls metal roof. Photo 1950 facing north viewed: shingled gable front, chimney, nets/dock foreground.

## Match decision

Chosen GERS `bb3de18b-b98a-4e2c-a03f-558f7c7ec17d` v1, score 27.2, dist 12.8 m,
area 132.4 m², sources OpenStreetMap. REJECT nearest 400m2 too large vs documented ~93m2 incl shed; chosen 132m2 10.7x12.4 at 12.8m size-convergent, identity_held.
Anchor = footprint ring vertex-mean (-90.34033055, 47.74878135), never the NRHP point [-90.34057035299998, 47.74870888700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.7×12.4 m frame (u at 0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 86002904 (mn20j, independent judge, not sculptor)

Scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: 132m2 footprint vs documented ~93m2 incl. shed; shingled walls/tar-paper roof and centred south door do not read
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Gable fish house, north shed structure and chimney are attempted; single-leaf door, wood-shingle wall texture, tar-paper/metal roof distinction and opening placement are weak/absent. Size-convergent chosen candidate, identity_held.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
