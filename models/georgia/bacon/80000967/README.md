---
nrhp_ref: '80000967'
name: Bacon County Courthouse
state: georgia
county: bacon
city: Alma
address: Main St.
gers_id: bebc61e3-7970-4d35-9afd-0ed16312c29c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; reassigned footprint 650m from NRHP point, verify
lon: -82.4693475
lat: 31.54231917
eave_height_m: 8.5
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000967.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000967.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000967
sculpt: sculpt.py
anchor:
  lon: -82.4693475
  lat: 31.54231917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004f22c2bf089e54c0fc5069c4cc8a3f4073124a5f089e54c081b4ff01d68a3f40c652245f099e54c0e6797077d68a3f4013f06b24099e54c042b28009dc8a3f4012a27c410b9e54c0ad342905dd8a3f40b8567bd80b9e54c06d904946ce8a3f404f22c2bf089e54c0fc5069c4cc8a3f40
  bbox:
  - -82.469473
  - 31.542187
  - -82.469261
  - 31.542435
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; reassigned footprint 650m from NRHP point, verify
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000967 — Bacon County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919-20 Neoclassical brick courthouse, entrance faces corner of block, Corinthian tetrastyle full entablature/pediment, brick quoins, second-floor round-arched windows emphasized keystone, tiny panes in rectangular transoms, clock tower three stages small dome urn finial. Photos PDF not-digitized placeholder; text-only plus corner-entrance form. Bay count inferred.

## Match decision

Chosen GERS `bebc61e3-7970-4d35-9afd-0ed16312c29c` v2, score 0.0, dist 63.9 m,
area 401.2 m², sources OpenStreetMap, Microsoft ML Buildings. identity_held REASSIGNED: NRHP point (-82.46263,31.54127) is ~650m east of courthouse (county/GNIS coords ~31.5418,-82.4694, 502 W 12th St); all candidates around NRHP point rejected (nearest 141.8m2 too small). Chosen bebc61e3 area401.2m2 south of Alma Depot, 20x27m plan with NE corner notch consistent with corner entrance; taken from depot candidate list in matches file. Identity must be judge/coordinator verified.
Anchor = footprint ring vertex-mean (-82.46934750, 31.54231917), never the NRHP point
(-82.46262562299995, 31.54127311800005). Identity confidence: HELD - see match decision.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 10°,
   u -13.8..8.3 m, v -15.4..14.1 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage-5, judge largest discrepancy): clock tower rebuilt in three stages (square stage, clock stage with four clock discs, drum) under a small dome with urn finial, total 18.5 m; footprint/GERS unchanged (identity_held reassignment still flagged, leaveOffMap stands).
   Regression check vs stage-3: changes are evidence-documented features only,
   window rhythm kept regular, no added complexity without evidence.

Heights eave 8.5 m / total 17.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.3, 0.22, 1], ROOF [0.34, 0.36, 0.38, 1],
ACCENT [0.9, 0.87, 0.78, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 80000967 Bacon County Courthouse

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (text-only — Photos PDF is a not-digitized placeholder; identity_held reassigned footprint); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-80000967.png /
judge-render180-80000967.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint identity is unproven (reassigned from another building's candidate list, NRHP point ~650 m east, score 0.0); model-wise the three-stage clock tower with small dome and urn finial reads as a boxy cap with a token dome
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint ~650 m from the NRHP point (score 0.0) — verify identity against county/GNIS location before publishing

Massing/roof: two-story Neoclassical brick block with hipped roof and corner-facing entrance is plausible for the description, and the footprint's NE corner notch is consistent with a corner entrance — but consistency is not verification. Openings/bays: regular inferred rhythm, second-floor round-arched windows with keystones attempted; tiny-pane transoms absent. Features: Corinthian tetrastyle portico columns/pediment and brick quoins present in simplified form; clock-tower stages/urn finial weak. Materials/color: brick + stone trim palette correct. Footprint fit: below bar — chosen 401.2 m2 footprint south of Alma Depot must be coordinator-verified against the courthouse location (502 W 12th St / GNIS coords in README) before this ships as that building.
Regression/detail check: windows regular; silhouette detail — dome with urn finial (not a spire/statue) needs three readable tower stages; no signage documented. Text-only label must stay.

## Re-judge rj-ga7 (independent, separate from sculptor/fixer)
Evidence: Section 7 text + photos in cache-ga7 (text-only where Photos PDF is a not-digitized placeholder: wheeler/80001263, bacon/80000967); candidate.gltf rendered with pipeline/render_gltf_png.py both isometric sides and compared with evidence and rounds/stage-3.gltf. Candidate hash verified equal to rounds/stage-5.gltf. Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Renderer ignores wall baseColorTexture (walls tan); materials scored from palette/texture.

Final scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint identity remains unproven (identity_held reassignment from another building's candidate list, NRHP point ~650 m east, score 0.0); corner tetrastyle portico/pediment is only partly legible
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint ~650 m from the NRHP point (score 0.0) — verify identity against county/GNIS location before publishing

Stage-5 rebuilds the clock tower in three stages (square stage, clock stage with four clock discs, drum) under a small dome with urn finial — a clear silhouette gain over stage-3's boxy cap/token dome. Quoins, round-arched second-floor windows with keystones and brick palette read; text-only evidence (Photos PDF not digitized), bay count inferred. Regression: documented tower detail only, windows regular, urn finial correct (not a spire/statue), no signage. Held on identity: footprint/GERS unchanged and unverified, leaveOffMap stands.
