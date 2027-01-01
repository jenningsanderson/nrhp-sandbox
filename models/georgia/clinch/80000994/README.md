---
nrhp_ref: '80000994'
name: Clinch County Jail
state: georgia
county: clinch
city: Homerville
address: Court Sq.
gers_id: 95773eb6-0fd9-470c-b4df-d87f293b84af
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.74875601
lat: 31.03721183
eave_height_m: 7.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000994
sculpt: sculpt.py
anchor:
  lon: -82.74875601
  lat: 31.03721183
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000fe5767c6ecaf54c026ace86a86093f40cf499462ecaf54c08dc5803683093f4058a3682fecaf54c08d21a57e83093f4052706715ecaf54c0340aeeac82093f40287e8cb9ebaf54c0e7c8ca2f83093f403ad274d1ebaf54c0c86768f283093f4046521c51ebaf54c0878c47a984093f406a9ec838ebaf54c051ef4ee383093f405e526b50eaaf54c08c497f2f85093f40944e2498eaaf54c08524b37a87093f40be9fbf75eaaf54c0670b08ad87093f40b8c8e2a3eaaf54c0314e322889093f40db70b3d3eaaf54c01e0b1baf8a093f401da55c2bebaf54c0e9c946318a093f403a313553ebaf54c0d0251c7a8b093f40b794980cecaf54c04229b5728a093f40bd827ef0ebaf54c0f51bdc8c89093f405dd3cd0fedaf54c03de87ef387093f401ccd36dcecaf54c00f3c084b86093f40fe5767c6ecaf54c026ace86a86093f40
  bbox:
  - -82.7488441
  - 31.0371502
  - -82.7486764
  - 31.0372845
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000994 — Clinch County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1893-94 Manly Jail Works / Thomas F. Lockwood; two-story brick 35x32ft rectangle, hipped roof asbestos shingles, single outside brick chimney centre of southwest/back wall, first-floor segmented arches radiating voussoirs, second-floor Italianate arches except two tower windows flat lintels, fireproof construction. Photos viewed: white-painted brick, central front tower with steep pyramidal roof and large arched window, corbelled cornice, dark shingle hip roof; captions NE facade front / SE / SW back / NW. Footprint tower projection on NNW side vs caption NE - discrepancy flagged, front modelled at +v tower face.

## Match decision

Chosen GERS `95773eb6-0fd9-470c-b4df-d87f293b84af` v1, score 90.0, dist 0.0 m,
area 135.6 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 69.3 over courthouse merged footprint (distinct GERS, no duplicate); 135.6m2 vs nominal 35x32ft=104m2 + tower/rear projections.
Anchor = footprint ring vertex-mean (-82.74875601, 31.03721183), never the NRHP point (-82.74874362099996, 31.03719071300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): tower second-floor windows changed to paired narrow flat-lintel windows per Section 7 (large arched upper tower window kept per photos); front bay hidden behind tower removed. Tower mass/position kept on footprint projection (off-centre vs main block, NNW vs NE caption) - not moved off-footprint, so unsure-match/compass discrepancy remains honestly held for re-judge. Chimney/window regularity unchanged.

Heights eave 7.0 m / total 12.6 m. Eave 7.0m, main ridge 9.4m, tower total 12.6m from two-story form + photo proportion; no Overture height.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 80000994 Clinch County Jail

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: front tower sits off-centre and its compass side contradicts photo captions (NE front vs footprint NNW projection); tower windows are arched though text says flat lintels
footprintProblem: unsure-match

Section 7 + photos 1-4 viewed. White-painted brick, two-story 35x32ft mass, dark hipped roof, steep pyramidal tower roof, corbelled cornice band, arched openings and single outside rear chimney are well captured; materials score highest here. Tower placement/orientation is the unresolved identity question, rear wing projections are crude blocks, and segmental-vs-Italianate arch distinction is not legible. Regression/detail: windows regular, tower roof is a pyramid not spire/statue, chimney count correct.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: tower/front compass side still contradicts photo captions (NE front vs footprint NNW projection) and tower sits off-centre, unresolved by the stage-5 window fix
footprintProblem: unsure-match

Stage-5 verified: tower second-floor windows now paired narrow flat-lintel per Section 7, large arched upper tower window kept per photos, hidden front bay removed. Two-story white-painted brick block, hipped dark roof, steep pyramidal tower cap, single SW/back chimney, segmented/Italianate arches all read correctly; materials strongest of tranche. Identity itself is certain (score 90.0 point-in-footprint, margin 69.3) so no leaveOffMap; footprint fit capped at 3 for the unresolved front-orientation/compass discrepancy, which the fixer correctly did not cure by moving the tower off-footprint. Regression vs stage-3: window regularity preserved, chimney count one, no signage/dormers invented.
