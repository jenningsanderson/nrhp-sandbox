---
nrhp_ref: '100007072'
name: Sherburn Community Building
state: minnesota
county: martin
city: Sherburn
address: 116 North Main St.
gers_id: 4f031d43-ecf0-492a-b2d1-f0008f2aa5ab
overture_version: 1
status: finished
held_reason: null
lon: -94.72722653
lat: 43.65406038
eave_height_m: 8.4
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007072
  shpo_form: https://mn.gov/admin/assets/MN_Martin%20Co__Sherburn%20Community%20Building_Form_tcm36-531723.pdf
sculpt: sculpt.py
anchor:
  lon: -94.72722653
  lat: 43.65406038
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000072ad516a8aae57c0eee0719bbad34540dbadc0eb8eae57c006b3ae76b9d345400a911d658eae57c0af1d311fb5d345405fe003858bae57c0c1406bd9b5d34540a9a10dc086ae57c04966f50eb7d3454079beb04687ae57c035bb4967bbd3454072ad516a8aae57c0eee0719bbad34540
  bbox:
  - -94.7274732
  - 43.6539649
  - -94.7269745
  - 43.6541566
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007072 — Sherburn Community Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1940 WPA Sherburn Community Building: two-story flat-roofed poured-concrete Art Deco theatre/meeting hall, 140x50 ft, primary facade west to Main Street; four first-story doors around central ticket window, small awning/sign band, second-floor glass-block windows (central rectangular opening flanked by pairs), 'COMMUNITY BUILDING' stamped in concrete above, recessed pilaster-like end panels with poster boxes; blank concrete north/south sides, rear east elevation with small window, corner doors and central firebrick chimney. NPS Text/Photos PDFs not digitized (placeholder); evidence from Minnesota SHPO registration form (mn.gov) Section 7 read via web, labelled substitute.

## Match decision

Chosen GERS `4f031d43-ecf0-492a-b2d1-f0008f2aa5ab` v1, score 90.0, dist 0.0 m,
area 571.3 m², sources OpenStreetMap, margin 56.2 over next candidate.
Score 90.0 point-in-footprint, area 571.3 m2, Overture name 'Sherburn Theatre'; footprint 38.8x16.8 m on axes vs documented 140x50 ft (42.7x15.2 m), attached neighbours north/south explain outline jogs.
Anchor = footprint ring vertex-mean (-94.72722653, 43.65406038), never the NRHP point
(-94.72723527599999, 43.654070843000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×38.8 m frame (u at 102.8°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 8.4 m / total 9.1 m. Eave 8.4 m / parapet total 9.1 m from two-story theatre form; no Overture height.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 100007072 Sherburn Community Building

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: west front articulation is flat and the teal accent on sign/awning bands is unsupported by the substitute SHPO evidence; 'COMMUNITY BUILDING' lettering not modelled
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

NPS PDFs not digitized; judged against the labelled Minnesota SHPO substitute Section 7. Two-story flat-roofed concrete theatre block, blank sides, four front doors around central ticket window, glass-block second floor, awning/sign band, end pilaster panels with poster boxes and rear chimney are all present; point-in-footprint 'Sherburn Theatre' match, though model length is short of documented 140 ft. Regression/detail: stage-3 = candidate; front openings regular/symmetric, no invented ornament.
