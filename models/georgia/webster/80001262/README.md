---
nrhp_ref: '80001262'
name: Webster County Courthouse
state: georgia
county: webster
city: Preston
address: Courthouse Sq.
gers_id: 7bfac1ab-79fb-4961-83d5-86c60b48c493
overture_version: 2
status: finished
held_reason: null
lon: -84.53707604
lat: 32.06635371
eave_height_m: 8.5
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001262
sculpt: sculpt.py
anchor:
  lon: -84.53707604
  lat: 32.06635371
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003c061a225d2255c00bd3f71a82084040b65a71bb612255c0accabe2b8208404092f7bbc1612255c037363b527d0840404c93ad89602255c04f78094e7d084040abb2ef8a602255c0a334e5547c084040e8a562635e2255c0d2b8814c7c084040888620625e2255c09c71755b7d0840404d43f9275d2255c01ff46c567d0840403c061a225d2255c00bd3f71a82084040
  bbox:
  - -84.5372166
  - 32.0662933
  - -84.5369344
  - 32.0664725
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001262 — Webster County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1915 Neoclassical brick courthouse, stone trim, projecting tetrastyle entrance with full entablature/pediment, hipped roof with belvedere, interior molded chimneys, first-floor rectangular windows striped flat stone/brick lintels, second-story round-arched windows emphasized keystones/voussoirs, denticulated cornice. Photos PDF is 1-page not-digitized placeholder; text-only evidence, bay count inferred from footprint width.

## Match decision

Chosen GERS `7bfac1ab-79fb-4961-83d5-86c60b48c493` v2, score 130.0, dist 0.0 m,
area 472.0 m², sources OpenStreetMap, Microsoft ML Buildings. score130 point-in-footprint name-sim1.00, margin111.7, area472m2; footprint shows projecting entrance bay.
Anchor = footprint ring vertex-mean (-84.53707604, 32.06635371), never the NRHP point
(-84.53705096599998, 32.066362550000065). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 180°,
   u -13.4..13.3 m, v -13.1..6.7 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 8.5 m / total 13.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.52, 0.3, 0.22, 1], ROOF [0.3, 0.3, 0.32, 1],
ACCENT [0.88, 0.85, 0.78, 1], texture brick. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 80001262 Webster County Courthouse

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (text-only — Photos PDF is a not-digitized placeholder; judged against the thematic nomination description, bay count inferred); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-80001262.png /
judge-render180-80001262.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: belvedere on the hipped roof is undersized/low and bay rhythm is inferred (text-only evidence), so entrance/belvedere proportions cannot be photo-verified
footprintProblem: none

Massing/roof: two-story Neoclassical block, hipped roof and projecting tetrastyle entrance match the description; belvedere present but small. Openings/bays: regular two-story rhythm with round-arched second-story windows and rectangular first-floor windows as described (striped stone/brick lintels and keystones/voussoirs only token). Features: entrance columns/entablature/pediment and interior molded chimney present; denticulated cornice weak. Materials/color: brick with stone trim palette correct. Footprint fit: score 130, point-in-footprint, name-sim 1.00, footprint shows the projecting entrance bay.
Regression/detail check: windows regular, no complexity without evidence; silhouette — belvedere (not a spire/statue) and chimneys are the documented roof details; no signage documented. Text-only label must stay with this model.
